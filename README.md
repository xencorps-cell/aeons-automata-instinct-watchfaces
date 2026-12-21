<p align="center">
  <img src="banner.png" alt="ÆONS Instinct Faces — six 1-bit watchfaces" width="100%">
</p>

<p align="center">
  <img alt="faces: 6" src="https://img.shields.io/badge/faces-6-4a463c?style=flat-square">
  <img alt="screen: 128x128 1-bit" src="https://img.shields.io/badge/screen-128%C3%97128_1--bit-4a463c?style=flat-square">
  <img alt="model: 006-B3126" src="https://img.shields.io/badge/model-006--B3126-4a463c?style=flat-square">
  <img alt="firmware: OpenInstinct" src="https://img.shields.io/badge/firmware-OpenInstinct-4a463c?style=flat-square">
  <img alt="license: MIT" src="https://img.shields.io/badge/license-MIT-4a463c?style=flat-square">
  <img alt="status: NO ERROR" src="https://img.shields.io/badge/status-NO_ERROR-4a463c?style=flat-square">
</p>

# ◆ ÆONS INSTINCT FACES

Six watchfaces for the **original Garmin Instinct** (model `006-B3126`,
firmware 19.10) running [OpenInstinct](https://github.com/mil-orb/OpenInstinct).

The screen is 128×128, 1-bit: every pixel black or white, nothing
between. These faces lean into that instead of fighting it — dot
matrix, graph paper, status panels, and a menu face built out of
love for a certain game's interface design. Original layouts
throughout; no copied assets, fonts or logos. Grey is a dot dither
your eye blends. Every value shown is a real on-watch source; where
the watch exposes nothing (heart-rate history, weather without
Gadgetbridge), nothing is faked — you get `--`, honestly.

**Status: working on hardware. MATRIX was photo-proven on a
first-gen Instinct (006-B3126, fw 19.10) on 2026-12-21, and the
pack was reported working on the wrist the same day.**

> ◆ **Vibe coded, stated plainly:** these faces were built by
> directing AI tools, not by hand-writing every line. A human picked
> the designs, rejected the illegible ones, flashed the firmware,
> and wrist-tested the results. The code is here, readable and
> rebuildable, so judge it by whether it works.

## ◆ THE FACES

| MATRIX | POD MENU | GRAPH |
|:---:|:---:|:---:|
| ![MATRIX preview](previews/matrix.png) | ![POD MENU preview](previews/podmenu.png) | ![GRAPH preview](previews/graph.png) |
| **GRAPH-DARK** | **STATUS** | **STATUS-DARK** |
| ![GRAPH-DARK preview](previews/graph-dark.png) | ![STATUS preview](previews/status.png) | ![STATUS-DARK preview](previews/status-dark.png) |

Previews use made-up sample data (21:47, HR 72, steps 8432, battery
68%). The red ring marks the watch's top-right porthole. Nothing in
a preview is baked into the face file.

**MATRIX** (`faces/MATRIX.FACE`, 7,512 B) — dot-matrix time over a
sparse dot field, with a binary time row underneath (5 bits of the
displayed hour + 6 bits of minute, flipping every minute). Heart
rate, steps and battery as 10-cell matrix bars with numeric readouts,
sunrise–sunset footer. Every value is a real on-watch source; missing
heart rate shows `--` with empty cells. No weather, no heart-rate
history (the watch exposes none, so none is faked).

**POD MENU** (`faces/PODMENU.FACE`, 4,400 B) — a light menu-style
face: battery up top, big plain time, square-bullet rows on
dot-dithered grey bars (date / weather / steps / heart), `NO ERROR`
footer. Original layout, no copied assets. The weather row shows
`--` until Gadgetbridge feeds it a real temperature.

**GRAPH** (`faces/GRAPH.FACE`, 4,416 B) — graph-paper dot field, big
dot time, a daylight step plot with dithered day area and
sunrise/sunset labels, real sun-progress cells in tenths (day or
night), moon age, DAY/NIGHT label, and heart rate / steps / battery
as grid-notched bars. No fake heart-rate waveform.

**GRAPH-DARK** (`faces/GRAPH-DARK.FACE`, 4,428 B) — GRAPH as a true
inverted variant: dark ground, light ink, same layout and data.

**STATUS** (`faces/STATUS.FACE`, 4,984 B) — a POD UNIT status panel:
dark STATUS header, inverted selected TIME row with cursor,
segmented battery bar + %, square-bullet HEART / STEPS / SUNSET /
CONDITION rows, `NO ERROR` footer, daylight indicator box. CONDITION
is weather and shows `--` until Gadgetbridge feeds it.

**STATUS-DARK** (`faces/STATUS-DARK.FACE`, 4,996 B) — STATUS as a
true inverted variant: dark ground, light ink, same layout and data.

All six are well under the 32 KB face limit, and all keep clear of
the bezel and the top-right porthole (audited at layout radius 68;
at the stricter bundled-face radius 62 only minor text pixels appear
at extreme values).

**Watch setting: keep the LIGHT face setting for all six.** MATRIX
and the DARK variants fill the canvas with ink and draw in
background, so the light setting gives their dark ground; POD MENU,
GRAPH and STATUS are ink on background, so the light setting gives
their light ground. The dark setting inverts everything. One
setting, swap freely.

## ◆ INSTALL

These are just files copied over USB. Nothing here flashes firmware;
that part is OpenInstinct's job, and its install guide is the one to
follow first. Prove the firmware with OpenInstinct's HELLO face
before trying these.

1. Confirm the model is `006-B3126` (in `GARMIN/GarminDevice.xml`,
   search `006`). Stop if it is any other model (Solar, Tactical,
   Instinct 2/3, ...).
2. Plug the watch in over USB. Copy all six files from `faces/` into
   `GARMIN/FACES/` — they can sit there as a stored pack. Nothing on
   the watch lists or picks them; the loader only ever opens
   `ACTIVE.FACE`.
3. To wear one, copy it over `GARMIN/FACES/ACTIVE.FACE`
   (overwrite). Eject/unplug and wait for the next minute tick —
   faces repaint once a minute, so the new face appears within
   about 60 seconds.
4. Swap any time by copying another file over `ACTIVE.FACE` again.

## ◆ OFF / ROLLBACK

- **Disable custom faces:** put any file named `OFF` in
  `GARMIN/FACES/` (empty is fine). Remove it to re-enable.
- **Back to the stock face:** delete `GARMIN/FACES/ACTIVE.FACE`
  (or add `OFF`). No firmware change needed.
- **Crash guard:** OpenInstinct marks a new face in
  `GARMIN/FACES/STATE.BIN` before its first draw and marks it good
  after. If the watch restarts mid-draw, that exact file is never
  drawn again — you get the stock face, not a boot loop. Copying a
  different or changed file over `ACTIVE.FACE`, or deleting
  `STATE.BIN`, makes it retry.

## ◆ REBUILD / VERIFY

The builders use facekit/pixfonts from OpenInstinct (MIT). Clone it
next to this repo, or point `OPENINSTINCT_DIR` at a checkout:

```bash
git clone https://github.com/mil-orb/OpenInstinct ../OpenInstinct
python3 src/build_matrix.py
python3 src/build_podmenu.py
python3 src/build_graph_status.py
python3 src/verify.py
python3 src/make_banner.py   # optional: regenerate banner.png
```

`verify.py` checks sizes and hashes, runs the bezel audit over
sample/extreme/missing values, and checks the binary dots, cell bars
and weather placeholder pixel by pixel. Rebuilding reproduces the
shipped `.FACE` files byte for byte:

| File | Size | SHA-256 |
|---|---|---|
| `faces/MATRIX.FACE` | 7,512 B | `f0e9e2bfb98ab94aea4174e955daaead696d97b757fabfa04de5b5db285e3c5b` |
| `faces/PODMENU.FACE` | 4,400 B | `03762b35b98421a463ce81af8065f8b7af5dccac257aae3cb792751a5831603f` |
| `faces/GRAPH.FACE` | 4,416 B | `e18af03eadb95176d2abb8ca7e2c320d74ea1a2f6522d08cf0bbac0a340a15e9` |
| `faces/GRAPH-DARK.FACE` | 4,428 B | `729d42d9f90a5b74e5a7b75a4a6c315bf6100bb06af7954c70c185115f1a3e20` |
| `faces/STATUS.FACE` | 4,984 B | `838c8dc4e1a1dc12f957f27cf08f5217b0dd1d942ef8134482f9909a7264ba25` |
| `faces/STATUS-DARK.FACE` | 4,996 B | `8b03fae8297c7b15fa1ce615001c60fec686210c195b16794bc210df3a05febe` |

## ◆ SWAP TABLE

One slot, `GARMIN/FACES/ACTIVE.FACE`. The rest of the pack can live
in the folder; the watch only ever opens the active one.

| To wear | Copy over `ACTIVE.FACE` | Ground |
|---|---|---|
| MATRIX | `faces/MATRIX.FACE` | dark |
| POD MENU | `faces/PODMENU.FACE` | light |
| GRAPH | `faces/GRAPH.FACE` | light |
| GRAPH-DARK | `faces/GRAPH-DARK.FACE` | dark |
| STATUS | `faces/STATUS.FACE` | light |
| STATUS-DARK | `faces/STATUS-DARK.FACE` | dark |

Eject, unplug, wait for the next minute tick. ◆

## ◆ KNOWN QUIRK

Occasionally a stock UI element draws over the custom face: a number
appearing at the right edge then disappearing, or a popup covering
part of the face. It clears on the next minute repaint. Cosmetic
only, nothing is broken. NO ERROR, except that one.

## ◆ CREDITS

- [OpenInstinct](https://github.com/mil-orb/OpenInstinct) — the
  modified firmware, facekit and pixfonts that make custom faces on
  this watch possible at all. Firmware install and rollback live
  there; follow its guide first.
- Gadgetbridge — optional, feeds the weather rows real temperatures.
- A menu interface we love — inspiration only, homage in spirit.

## ◆ LICENSE

MIT — see [LICENSE](LICENSE).

---

<p align="center">◆ ÆONS — hand-made, math-moved ◆</p>
