#!/usr/bin/env python3
"""MATRIX.FACE - Concept B as a real OpenInstinct face (128x128, 1-bit).

Dark by design: the whole canvas is filled with ink and everything is
drawn in background (ink=0), so on the watch's LIGHT face setting this
is a dark face with light dots - the same setting PODMENU wants for its
light ground, so swapping needs no settings change. On the dark face
setting both faces invert.

Real sources only: HOUR/MINUTE (watch 12/24h setting), WEEKDAY/DAY/
MONTH, HR, STEPS, STEP_PCT, BATTERY, SUNRISE/SUNSET. No weather, no
HR history (none exists). Missing HR shows "--" and empty cells.

Binary row: 5 bits of the displayed hour + 6 bits of minute, built
from `when` interval tests (bit b is lit on [b,2b), [3b,4b), ...).
Cell rows: 10 cells, cell i lights at the rounding threshold, so the
row reads as value/max rounded to the nearest tenth
(HR max 180, steps = STEP_PCT, battery %).
"""
from common import WEEKDAYS, MONTHS, save_face
from facekit import (Face, HOUR, MINUTE, WEEKDAY, DAY, MONTH, HR, STEPS,
                     STEP_PCT, BATTERY, SUNRISE, SUNSET, S_WEEKDAY, S_MONTH,
                     F_INT, F_ZPAD, F_NAME, F_CLOCK, C_GE, C_LT,
                     LEFT, CENTRE, RIGHT)
from pixfonts import font5x7, font3x5

FG = 0   # drawn in background colour over the ink-filled canvas
BG = 1


def bit_dots(f, src, bits, x, y, maxv):
    """One row of hollow 4x4 squares; a square fills when its bit is set."""
    for i, b in enumerate(bits):
        cx = x + i * 6
        f.rect(cx, y, 4, 4, ink=FG)          # hollow square...
        f.rect(cx + 1, y + 1, 2, 2, ink=BG)  # ...punched back out
        lo = b
        while lo <= maxv:
            with f.when(src, C_GE, lo):
                with f.when(src, C_LT, lo + b):
                    f.rect(cx, y, 4, 4, ink=FG)
            lo += 2 * b


def cell_row(f, tiny, label, src, thresholds, y, value_src, suffix=None):
    f.text(18, y, tiny, lit=label, ink=FG)
    for i, t in enumerate(thresholds):
        cx = 34 + i * 5
        f.rect(cx, y, 4, 5, ink=FG)
        f.rect(cx + 1, y + 1, 2, 3, ink=BG)
        with f.when(src, C_GE, t):
            f.rect(cx, y, 4, 5, ink=FG)
    if suffix:
        f.text(102, y, tiny, value_src, F_INT, align=RIGHT, ink=FG)
        f.text(103, y, tiny, lit=suffix, ink=FG)
    else:
        f.text(106, y, tiny, value_src, F_INT, align=RIGHT, ink=FG)


def matrix():
    f = Face("MATRIX")
    f.strings(S_WEEKDAY, WEEKDAYS)
    f.strings(S_MONTH, MONTHS)
    big = font5x7(cell=3, dot=2, spacing=1)   # 2px dots on a 3px grid
    tiny = font3x5()

    f.rect(0, 0, 128, 128, ink=BG)            # dark ground (light setting)
    # sparse dot field, margins only so it never fights the digits
    f.rect(0, 0, 128, 20, ink=FG, pat=9)
    f.rect(0, 120, 128, 8, ink=FG, pat=9)
    f.rect(0, 20, 10, 100, ink=FG, pat=9)
    f.rect(114, 56, 14, 64, ink=FG, pat=9)

    # date, top-left, clear of the porthole (inset centre 105,22 r27)
    f.text(14, 27, tiny, WEEKDAY, F_NAME, ink=FG)
    f.text(26, 27, tiny, lit=".", ink=FG)
    f.text(29, 27, tiny, DAY, F_ZPAD, pad=2, ink=FG)
    f.text(37, 27, tiny, lit=".", ink=FG)
    f.text(40, 27, tiny, MONTH, F_ZPAD, pad=2, ink=FG)

    # dot-matrix time, hour right-aligned to a fixed colon so 1- and
    # 2-digit hours sit in the same place; right edge x=80, top y=41
    # keeps the last digit clear of the porthole ring
    dw, cw, sp = big.width("00"), big.width(":"), big.spacing
    xc = 11 + dw + sp                          # colon x
    f.text(xc - sp, 41, big, HOUR, F_INT, align=RIGHT, ink=FG)
    f.text(xc, 41, big, lit=":", ink=FG)
    f.text(xc + cw + sp, 41, big, MINUTE, F_ZPAD, pad=2, ink=FG)

    # binary time: hour bits, gap, minute bits (21:47 -> 10101 101111)
    bit_dots(f, HOUR, [16, 8, 4, 2, 1], 30, 66, maxv=23)
    bit_dots(f, MINUTE, [32, 16, 8, 4, 2, 1], 66, 66, maxv=59)

    # HR / steps / battery as 10-cell matrix bars + numeric readouts
    cell_row(f, tiny, "HR", HR, [9 + 18 * i for i in range(10)], 78, HR)
    cell_row(f, tiny, "ST", STEP_PCT, [5 + 10 * i for i in range(10)], 88, STEPS)
    cell_row(f, tiny, "BAT", BATTERY, [5 + 10 * i for i in range(10)], 98,
             BATTERY, suffix="%")

    # sunrise-sunset footer, real on-watch sources
    f.text(61, 110, tiny, SUNRISE, F_CLOCK, align=RIGHT, ink=FG)
    f.text(64, 110, tiny, lit="-", align=CENTRE, ink=FG)
    f.text(67, 110, tiny, SUNSET, F_CLOCK, align=LEFT, ink=FG)
    return f


if __name__ == "__main__":
    save_face(matrix())
