# Rocker study (2026-12-29)
Three curves for the second position, and a printable kit to test them. The owner leans to 35° (2026-12-29), not final until the print is tried, and the case CAD is unchanged.
- `rock.py`: first sweep and the swing radius from the parts model. `motion.py`: the three shapes, static numbers and a flick test. `push.py`: a finger moving the top at a steady speed.
- `kit.py`: print files in `out/` (needs build123d and shapely). Core 46 g, two spacers 1.6 g each, sleeves 25 g each, solid PETG. Weight: 40 Canadian quarters (2000 or later), 27 in the lower bore and 13 between the spacers in the upper one. 250 g in all. The earlier core for cut steel bar is in git at the commit before this one (PR 130).
- `slice_motion.py`: the coin-weighted slice against the clock (rest 34.8° against 35.0°, swing 0.51 s against 0.53 s, falls at 0.49 m/s against 0.48).
- `check_print.py`: closed mesh, thinnest wall, overhangs, clearance. `print.ini`, `print-core.ini`: PrusaSlicer settings. `check_gcode.py`: how closely the sliced path follows the curve, and where the seam lands.
- Pages: simulation `site/rocker/`, print files in 3D `site/rocker-print/`.

Model: 2D rigid body, hard table, no slip, 578 g, balance point 20.2 mm back and 31.4 mm up. Rolling loss is assumed (0.15 to 0.5 mm arm), not measured.

| Shape | Base ends | Curve radius, centre (back, up) | Heel starts | Rest |
|---|---|---|---|---|
| Small | 26 | 71.7, (6.5, 69.0) | none | 20° |
| Middle | 29 | 56.8, (5.9, 51.9) | 45° | 35° |
| Large | 30 | 56.2, (2.5, 49.1) | 55° | 45° |
