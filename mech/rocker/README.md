# Rocker study (2026-12-29)
Three curves for the second position, and a printable kit to test them. Nothing is chosen yet, and the case CAD is unchanged.
- `rock.py`: first sweep and the swing radius from the parts model. `motion.py`: the three shapes, static numbers and a flick test. `push.py`: a finger moving the top at a steady speed.
- `kit.py`: print files in `out/` (needs build123d and shapely). Core 67 g, sleeves 25 g each, solid PETG. Steel: four 44 mm pieces of 1/4 x 1 in flat bar in slots 1, 2, 3 and 8 from the bottom.
- Page with the simulation: `site/rocker/index.html`.

Model: 2D rigid body, hard table, no slip, 578 g, balance point 20.2 mm back and 31.4 mm up. Rolling loss is assumed (0.15 to 0.5 mm arm), not measured.

| Shape | Base ends | Curve radius, centre (back, up) | Heel starts | Rest |
|---|---|---|---|---|
| Small | 26 | 71.7, (6.5, 69.0) | none | 20° |
| Middle | 29 | 56.8, (5.9, 51.9) | 45° | 35° |
| Large | 30 | 56.2, (2.5, 49.1) | 55° | 45° |
