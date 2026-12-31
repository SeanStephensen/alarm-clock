# Printed parts

The case is drawn in `mech/review/model.py`. After `mech/review/check.py`, run `python3 case.py` here to write its STL files to `out/` (not tracked) and print the sizes. `python3 parts.py` does the same for the test samples. These are for sizing, pricing and tests; release files come at the CDR.

**Don't print the case yet:** the 35° base waits for the printed rocker test. The speaker box and the test samples can be printed now.

| Part | Qty | Size (mm) | Each (g, PETG) |
|---|---|---|---|
| Face | 1 | 101.0 x 7.6 x 86.0 | 10.0 |
| Body | 1 | 101.0 x 51.4 x 86.0 | 48.5 |
| Screen frame | 1 | 94.8 x 9.9 x 79.7 | 7.8 |
| Battery cradle, left | 1 | 23.1 x 21.3 x 71.6 | 10.3 |
| Battery cradle, right | 1 | 24.4 x 21.8 x 71.6 | 10.4 |
| Speaker box | 1 | 84.2 x 12.7 x 64.9 | 12.9 |
| Sound collar | 1 | 42.8 x 6.8 x 43.2 | 2.2 |
| Board rack | 1 | 33.2 x 22.6 x 44.1 | 3.1 |
| Top light bar | 1 | 82.0 x 7.6 x 0.9 | 0.7 |
| Hexagon mask (black) | 1 | 83.2 x 8.8 x 0.4 | 0.3 |
| **One clock** | **10 pieces** | | **about 106** |
| Test sample (touch and glow, printed first) | 1 | 80 x 40 x 12 | 13 |
| Hexagon light test: plate, black mask, light bar | 1 | 46 x 56 x 5 | 8 in all |

**Hexagon light test (test 5):** hexagons 4.5, 5.5 and 6.5 mm across, each with a 0.6, 0.8 and 1.0 mm skin, plus a plain 0.8 mm strip for soft dots. Print it top face down in the case colour, and the mask in black. Three lights from the pack of ten sit on the bar and move from row to row; the other seven stay free for the clock. Judge in the dark and in daylight: do the hexagons read clearly, does light leak between them, and is the top plain with the lights off?

Allow about 25% more for supports and waste. The light guide is laser-cut acrylic and the weights are steel, so neither is printed.

**How it opens:** the case splits 7.6 mm behind the face (approved 2026-12-29). Two tongues on the screen frame hook under the top, and two M2.5 screws go up through the base into threaded inserts.
