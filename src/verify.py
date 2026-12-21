#!/usr/bin/env python3
"""Verify MATRIX.FACE / PODMENU.FACE without touching a watch.

- size <= 32 KB, sha256
- bezel audit (source faces/bezel_audit.py audit()) at layout radius 68
  and the stricter bundled-face radius 62, over sample + extreme values
- binary dots and cell bars checked pixel-by-pixel across values
- missing HR / weather render as placeholder, not invented numbers
Made-up data only.
"""
import hashlib
import os
import sys

from common import ROOT, SAMPLE, SOURCE
sys.path.insert(0, os.path.join(SOURCE, "faces"))
sys.path.insert(0, os.path.join(SOURCE, "payload", "host"))
import bezel_audit  # noqa: E402
from facekit import (render, HOUR24, MINUTE, DAY, MONTH, WEEKDAY, HR,  # noqa: E402
                     STEPS, STEP_GOAL, BATTERY, WX_TEMP, IS24H)

EXTREME = {**SAMPLE, HOUR24: 23, MINUTE: 59, DAY: 31, MONTH: 12,
           WEEKDAY: 6, HR: 199, STEPS: 54321, BATTERY: 100}
MISSING = {k: v for k, v in SAMPLE.items() if k != HR}  # no HR, no WX
SETS = [("sample", SAMPLE), ("extreme", EXTREME), ("missing-hr/wx", MISSING)]


def bits_lit(cv, x, y, n):
    """MATRIX ground is ink=1, foreground ink=0: filled centre reads 0."""
    return "".join("1" if cv.px[y + 1][x + i * 6 + 1] == 0 else "0"
                   for i in range(n))


def cells_lit(cv, y):
    return sum(1 for i in range(10) if cv.px[y + 2][34 + i * 5 + 1] == 0)


def main():
    ok = True
    blobs = {}
    for name in ("MATRIX", "PODMENU"):
        blob = open(os.path.join(ROOT, "faces", name + ".FACE"), "rb").read()
        blobs[name] = blob
        print("%s.FACE %d bytes (limit 32768) sha256 %s"
              % (name, len(blob), hashlib.sha256(blob).hexdigest()))
        ok &= len(blob) <= 32768 and blob[:4] == b"IFC1"
        for r in (68, 62):
            worst = {}
            for _, vals in SETS:
                for k, n in bezel_audit.audit(blob, vals, r).items():
                    worst[k] = max(worst.get(k, 0), n)
            print("  bezel audit r=%d: %s" % (r, worst or "clear"))
            if r == 68:
                ok &= not worst

    # binary time: displayed hour (5 bits) + minute (6 bits)
    for hh, mm, is24 in [(21, 47, 1), (0, 0, 1), (23, 59, 1), (9, 5, 1),
                         (21, 47, 0), (0, 30, 0), (12, 0, 0)]:
        vals = {**SAMPLE, HOUR24: hh, MINUTE: mm, IS24H: is24}
        cv, _ = render(blobs["MATRIX"], vals)
        shown = hh if is24 else (hh % 12 or 12)
        want = format(shown, "05b") + format(mm, "06b")
        got = bits_lit(cv, 30, 66, 5) + bits_lit(cv, 66, 66, 6)
        print("  binary %02d:%02d is24=%d -> %s %s (want %s)"
              % (hh, mm, is24, got[:5], got[5:], want))
        ok &= got == want

    # cell rows round to nearest tenth: HR/180, step %, battery %
    for label, vals, y, want in [
            ("HR 72", SAMPLE, 78, 4), ("ST 84%", SAMPLE, 88, 8),
            ("BAT 68%", SAMPLE, 98, 7),
            ("HR missing", MISSING, 78, 0),
            ("BAT 0%", {**SAMPLE, BATTERY: 0}, 98, 0),
            ("BAT 100%", {**SAMPLE, BATTERY: 100}, 98, 10),
            ("ST 0", {**SAMPLE, STEPS: 0}, 88, 0)]:
        cv, _ = render(blobs["MATRIX"], vals)
        got = cells_lit(cv, y)
        print("  cells %-10s -> %d/10 (want %d)" % (label, got, want))
        ok &= got == want

    # weather row: "--" when WX_TEMP absent, changes when a real value arrives
    a, _ = render(blobs["PODMENU"], MISSING)
    b, _ = render(blobs["PODMENU"], {**SAMPLE, WX_TEMP: 14})
    diff = sum(1 for y in range(58, 71) for x in range(76, 104)
               if a.px[y][x] != b.px[y][x])
    print("  PODMENU weather placeholder vs WX_TEMP=14: %d px differ" % diff)
    ok &= diff > 0

    print("VERIFY", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
