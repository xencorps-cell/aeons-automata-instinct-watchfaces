#!/usr/bin/env python3
"""GRAPH / STATUS + true inverted DARK variants. Real data only, LIGHT setting.

Light faces: ink (1) on background (0). Dark faces: canvas filled with ink,
everything drawn in background (0) — same layout, inverted, so the watch
stays on its LIGHT face setting for the whole pack. No fake HR history;
WX_TEMP shows -- until Gadgetbridge feeds it.
"""
from common import WEEKDAYS, MONTHS, save_face
from facekit import (Face, HOUR, MINUTE, WEEKDAY, DAY, MONTH, HR, STEPS,
                     STEP_PCT, BATTERY, SUNRISE, SUNSET, WX_TEMP, SUN_PROGRESS,
                     DAYLIGHT, MOON_AGE, S_WEEKDAY, S_MONTH,
                     F_INT, F_ZPAD, F_NAME, F_CLOCK, C_GE, C_EQ,
                     CENTRE, RIGHT, D_RIGHT)
from pixfonts import font5x7, font3x5


def dotted(f, x0, x1, y, ink):
    x = x0
    while x + 1 <= x1:
        f.rect(x, y, 2, 1, ink=ink); x += 4


def cells(f, src, thresholds, x, y, ink, bg, n=10, w=4, gap=1, h=5):
    for i, t in enumerate(thresholds[:n]):
        cx = x + i * (w + gap)
        f.rect(cx, y, w, h, ink=ink); f.rect(cx + 1, y + 1, w - 2, h - 2, ink=bg)
        with f.when(src, C_GE, t):
            f.rect(cx, y, w, h, ink=ink)


def graph(dark=False):
    fg, bg = (0, 1) if dark else (1, 0)
    f = Face("GRAPH-DARK" if dark else "GRAPH")
    f.strings(S_WEEKDAY, WEEKDAYS); f.strings(S_MONTH, MONTHS)
    big = font5x7(cell=2, dot=2, spacing=1); tiny = font3x5()
    if dark:
        f.rect(0, 0, 128, 128, ink=bg)          # dark ground (LIGHT setting)
    # graph-paper dot field + heavier axes
    f.rect(6, 6, 116, 116, ink=fg, pat=9)
    for x in range(24, 105, 20):
        f.rect(x, 12, 1, 100, ink=fg, pat=9)
    f.text(18, 14, tiny, WEEKDAY, F_NAME, ink=fg)
    f.text(32, 14, tiny, DAY, F_ZPAD, pad=2, ink=fg)
    f.text(18, 22, tiny, lit="DAY PLOT", ink=fg)
    dw, cw, sp = big.width("00"), big.width(":"), big.spacing; xc = 18 + dw + sp
    f.text(xc - sp, 32, big, HOUR, F_INT, align=RIGHT, ink=fg)
    f.text(xc, 32, big, lit=":", ink=fg)
    f.text(xc + cw + sp, 32, big, MINUTE, F_ZPAD, pad=2, ink=fg)
    with f.when(DAYLIGHT, C_EQ, 1):
        f.text(82, 56, tiny, lit="DAY", align=CENTRE, ink=fg)
    with f.when(DAYLIGHT, C_EQ, 0):
        f.text(82, 56, tiny, lit="NIGHT", align=CENTRE, ink=fg)
    f.text(20, 56, tiny, lit="MOON", ink=fg)
    f.text(38, 56, tiny, MOON_AGE, F_INT, ink=fg)
    # daylight step plot; marker cells carry the real progress (tenths)
    f.rect(20, 84, 88, 1, ink=fg)                 # axis
    f.rect(20, 78, 14, 1, ink=fg); f.rect(34, 70, 60, 1, ink=fg)
    f.rect(94, 78, 14, 1, ink=fg)                 # step
    f.rect(34, 70, 1, 15, ink=fg); f.rect(94, 70, 1, 15, ink=fg)  # risers
    f.rect(34, 71, 60, 13, ink=fg, pat=2)         # dithered daylight area
    f.text(20, 63, tiny, SUNRISE, F_CLOCK, ink=fg)
    f.text(108, 63, tiny, SUNSET, F_CLOCK, align=RIGHT, ink=fg)
    with f.when(DAYLIGHT, C_EQ, 1):
        cells(f, SUN_PROGRESS, [50 + 100 * i for i in range(10)], 39, 88, fg, bg)
    with f.when(DAYLIGHT, C_EQ, 0):
        cells(f, SUN_PROGRESS, [1050 + 100 * i for i in range(10)], 39, 88, fg, bg)
    rows = [("HR", HR, 0, 180, HR, None), ("ST", STEP_PCT, 0, 100, STEPS, None),
            ("BAT", BATTERY, 0, 100, BATTERY, "%")]
    for i, (lab, src, lo, hi, val, suf) in enumerate(rows):
        y = 96 + i * 8
        f.text(20, y, tiny, lit=lab, ink=fg)
        f.rect(34, y, 44, 5, ink=fg); f.rect(35, y + 1, 42, 3, ink=bg)
        f.bar(35, y + 1, 42, 3, src, lo, hi, direction=D_RIGHT, ink=fg)
        for gx in range(40, 78, 10):
            f.rect(gx, y, 1, 5, ink=bg)           # grid notches
        f.text(102, y, tiny, val, F_INT, align=RIGHT, ink=fg)
        if suf:
            f.text(103, y, tiny, lit=suf, ink=fg)
    return f


def status(dark=False):
    fg, bg = (0, 1) if dark else (1, 0)
    f = Face("STATUS-DARK" if dark else "STATUS")
    f.strings(S_WEEKDAY, WEEKDAYS); f.strings(S_MONTH, MONTHS)
    big = font5x7(cell=2, dot=2, spacing=1); small = font5x7(); tiny = font3x5()
    if dark:
        f.rect(0, 0, 128, 128, ink=bg)            # dark ground (LIGHT setting)
    # faint diagonal dither field outside panel
    f.rect(0, 0, 128, 128, ink=fg, pat=9)
    # panel, clear of porthole (105,22 r27): header ends x=96
    f.rect(16, 12, 80, 108, ink=bg); f.rect(16, 12, 80, 108, ink=fg)
    f.rect(17, 13, 78, 106, ink=bg)
    f.rect(16, 12, 80, 14, ink=fg)                # header bar
    f.text(20, 15, small, lit="STATUS", ink=bg)
    f.text(20, 30, tiny, lit="POD UNIT", ink=fg)
    f.text(58, 30, tiny, WEEKDAY, F_NAME, ink=fg)
    dotted(f, 20, 92, 38, fg)
    # inverted selected TIME row
    f.rect(19, 42, 74, 19, ink=fg)
    dw, cw, sp = big.width("00"), big.width(":"), big.spacing; xc = 33 + dw + sp
    f.text(22, 48, tiny, lit=">", ink=bg)
    f.text(xc - sp, 45, big, HOUR, F_INT, align=RIGHT, ink=bg)
    f.text(xc, 45, big, lit=":", ink=bg)
    f.text(xc + cw + sp, 45, big, MINUTE, F_ZPAD, pad=2, ink=bg)
    # battery segmented bar + %
    f.text(20, 63, tiny, lit="BATTERY", ink=fg)
    cells(f, BATTERY, [5 + 10 * i for i in range(10)], 20, 70, fg, bg, w=4, gap=1, h=6)
    f.text(88, 70, small, BATTERY, F_INT, align=RIGHT, ink=fg)
    f.text(89, 71, tiny, lit="%", ink=fg)
    rows = [("HEART", HR, None), ("STEPS", STEPS, None), ("SUNSET", SUNSET, F_CLOCK),
            ("CONDITION", WX_TEMP, None)]
    y = 79
    for lab, src, fmt in rows:
        f.rect(20, y + 2, 4, 4, ink=fg)           # square bullet
        f.text(28, y, tiny, lit=lab, ink=fg)
        f.text(92, y, small, src, fmt or F_INT, align=RIGHT, ink=fg)
        y += 8
    dotted(f, 20, 92, 111, fg)
    f.text(56, 113, tiny, lit="NO ERROR", align=CENTRE, ink=fg)
    # right rail below porthole: daylight indicator box
    with f.when(DAYLIGHT, C_EQ, 1):
        f.rect(104, 56, 7, 7, ink=fg)
    with f.when(DAYLIGHT, C_EQ, 0):
        f.rect(104, 56, 7, 7, ink=fg); f.rect(105, 57, 5, 5, ink=bg)
    f.text(107, 66, tiny, lit="DAY", align=CENTRE, ink=fg)
    return f


if __name__ == "__main__":
    for fn in (lambda: graph(False), lambda: graph(True),
               lambda: status(False), lambda: status(True)):
        save_face(fn())
