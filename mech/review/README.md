# 3D design review model

Every part of one clock at its real size, plus the data for the review page in `site/review/`.

| File | What it holds |
|---|---|
| `model.py` | The parts and where they sit (reuses `mech/concept`, `mech/pdr` and `mech/print`) |
| `parts.json` | What the page says about each part, the problems found, the wiring list |
| `steps.json` | Assembly steps in order, with the direction each part goes in |
| `check.py` | Overlaps, wall check, and whether each part can slide in, in build order (about a minute) |
| `export.py` | Balance check, then writes `site/review/model.json` |

Update the page: edit the files above, then `python3 check.py && python3 export.py` (needs build123d).
Look at it locally: `python3 -m http.server -d site/review`, then open the address it prints.

`check.py` is expected to report two open clashes: USB-C board with speaker, and temperature board with the left glow light.
The page loads three.js 0.186.1 (MIT licence) from cdn.jsdelivr.net.
