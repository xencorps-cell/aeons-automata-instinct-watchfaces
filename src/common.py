"""Shared helpers for the ÆONS Instinct face builders.

The builders use facekit/pixfonts from OpenInstinct
(https://github.com/mil-orb/OpenInstinct, MIT). Clone it next to this
repo or point OPENINSTINCT_DIR at an existing checkout:

    git clone https://github.com/mil-orb/OpenInstinct ../OpenInstinct

Sample data below is made up, for previews only: 21:47, Mon 21 Dec,
HR 72, steps 8432/10000, battery 68%, sunrise 06:58, sunset 18:04.
Weather is deliberately absent so the WX_TEMP readout renders its
missing-value placeholder "--".
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def _find_openinstinct():
    candidates = [
        os.environ.get("OPENINSTINCT_DIR"),
        os.path.join(ROOT, "OpenInstinct"),
        os.path.join(os.path.dirname(ROOT), "OpenInstinct"),
    ]
    for cand in candidates:
        if cand and os.path.isfile(os.path.join(cand, "faces", "facekit.py")):
            return os.path.abspath(cand)
    raise SystemExit(
        "OpenInstinct not found. Clone https://github.com/mil-orb/OpenInstinct "
        "next to this repo, or set OPENINSTINCT_DIR to its checkout."
    )


SOURCE = _find_openinstinct()
sys.path.insert(0, os.path.join(SOURCE, "faces"))
sys.path.insert(0, os.path.join(SOURCE, "faces", "src"))

from facekit import (  # noqa: E402
    HOUR24, MINUTE, DAY, MONTH, YEAR, WEEKDAY, HR, STEPS, STEP_GOAL,
    BATTERY, SUNRISE, SUNSET, IS24H, render, preview,
)

WEEKDAYS = ["SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"]
MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN",
          "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]

# Made-up preview values only; nothing here is baked into a .FACE file.
SAMPLE = {
    HOUR24: 21, MINUTE: 47, DAY: 21, MONTH: 12, YEAR: 2026, WEEKDAY: 1,
    HR: 72, STEPS: 8432, STEP_GOAL: 10000, BATTERY: 68,
    SUNRISE: 6 * 60 + 58, SUNSET: 18 * 60 + 4, IS24H: 1,
    # WX_TEMP intentionally missing -> renders "--"
}


def save_face(face, sample=SAMPLE):
    """Write faces/<NAME>.FACE plus a x4 preview PNG in previews/."""
    blob = face.build()
    assert len(blob) <= 32 * 1024, "%s is %d bytes, over the 32 KB limit" % (face.name, len(blob))
    faces_dir = os.path.join(ROOT, "faces")
    previews_dir = os.path.join(ROOT, "previews")
    os.makedirs(faces_dir, exist_ok=True)
    os.makedirs(previews_dir, exist_ok=True)
    path = os.path.join(faces_dir, face.name + ".FACE")
    with open(path, "wb") as fh:
        fh.write(blob)
    cv, inset = render(blob, sample)
    preview(cv, os.path.join(previews_dir, face.name.lower() + ".png"), inset, scale=4)
    print("%s  %d bytes  sha256 %s" % (path, len(blob), hashlib.sha256(blob).hexdigest()))
    return blob
