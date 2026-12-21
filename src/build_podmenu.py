#!/usr/bin/env python3
"""PODMENU.FACE - Concept D2 as a real OpenInstinct face (128x128, 1-bit).

Menu homage, original layout, no copied assets/names: battery top,
dotted rule, big plain time, square-bullet rows on dot-dithered bars
(date / weather / steps / heart), dotted rule, NO ERROR footer.
Light ground = ink on background, so it wants the watch's LIGHT face
setting (the same setting MATRIX wants; dark setting inverts both).

Real sources only: BATTERY, HOUR/MINUTE (watch 12/24h setting),
WEEKDAY/DAY/MONTH, STEPS, HR. Weather row reads WX_TEMP, which shows
"--" until Gadgetbridge feeds it - labelled placeholder, never faked.
"""
from common import WEEKDAYS, MONTHS, save_face
from facekit import (Face, HOUR, MINUTE, WEEKDAY, DAY, MONTH, HR, STEPS,
                     BATTERY, WX_TEMP, S_WEEKDAY, S_MONTH,
                     F_INT, F_ZPAD, F_NAME, LEFT, CENTRE, RIGHT, D_RIGHT)
from pixfonts import font5x7, font3x5


def dotted_rule(f, x0, x1, y):
    """2px dash, 2px gap."""
    x = x0
    while x + 1 <= x1:
        f.rect(x, y, 2, 1)
        x += 4


def menu_row(f, tiny, small, y, label=None, value_src=None, label_w=38, bar_w=80):
    # dot-dither "grey" bar; clear bands behind label/value so the
    # dither never eats the text (it stays visible between/around them)
    f.rect(24, y, bar_w, 11, pat=2)  # date row shorter: porthole
    f.rect(34, y + 2, label_w, 7, ink=0)
    if value_src is not None:
        f.rect(76, y + 1, 27, 9, ink=0)
    f.rect(27, y + 3, 5, 5)                    # square bullet
    if label:
        f.text(35, y + 3, tiny, lit=label)
    if value_src is not None:
        f.text(101, y + 2, small, value_src, F_INT, align=RIGHT)


def podmenu():
    f = Face("PODMENU")
    f.strings(S_WEEKDAY, WEEKDAYS)
    f.strings(S_MONTH, MONTHS)
    big = font5x7(cell=2, dot=2, spacing=1)    # plain block digits
    small = font5x7()
    tiny = font3x5()

    # battery icon + % top, left of the porthole
    f.rect(34, 11, 14, 7)                      # outline...
    f.rect(35, 12, 12, 5, ink=0)               # ...hollowed
    f.bar(35, 12, 12, 5, BATTERY, 0, 100, direction=D_RIGHT)
    f.rect(48, 13, 2, 3)                       # nub
    f.text(62, 12, tiny, BATTERY, F_INT, align=RIGHT)
    f.text(63, 12, tiny, lit="%")

    dotted_rule(f, 26, 72, 22)

    # big time, hour right-aligned to a fixed colon, clear of porthole
    dw, cw, sp = big.width("00"), big.width(":"), big.spacing
    xc = 16 + dw + sp
    f.text(xc - sp, 27, big, HOUR, F_INT, align=RIGHT)
    f.text(xc, 27, big, lit=":")
    f.text(xc + cw + sp, 27, big, MINUTE, F_ZPAD, pad=2)

    # menu rows: date / weather placeholder / steps / heart
    y = 47
    menu_row(f, tiny, small, y, label_w=40, bar_w=68)  # date row, clear of porthole
    f.text(35, y + 3, tiny, WEEKDAY, F_NAME)
    f.text(56, y + 3, tiny, DAY, F_INT, align=RIGHT)
    f.text(59, y + 3, tiny, MONTH, F_NAME)
    menu_row(f, tiny, small, y + 13, "WEATHER", WX_TEMP)   # "--" until fed
    menu_row(f, tiny, small, y + 26, "STEPS", STEPS)
    menu_row(f, tiny, small, y + 39, "HEART", HR)

    dotted_rule(f, 26, 102, 104)
    f.text(64, 108, tiny, lit="NO ERROR", align=CENTRE)
    return f


if __name__ == "__main__":
    save_face(podmenu())
