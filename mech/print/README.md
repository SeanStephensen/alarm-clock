# Printed parts (old split, don't print the case yet)

**2026-12-29:** the approved split is 7.6 mm behind the face (`mech/review/model.py`), not the 32 mm one below, and the base shape is under test. The case parts here get redrawn once the base is settled. The two test samples are still good to print.

`python3 parts.py` splits the approved case into printable parts, checks that they clear each other and the packaged electronics, and prints sizes and weights. It writes STL files to `out/` (not tracked). These are for sizing and pricing, not release files: details such as contacts, clips and tolerances come at CDR.

| Part | Qty | Size (mm) | Each (g, PETG) |
|---|---|---|---|
| Front | 1 | 101 x 86 x 32 | 32 |
| Back | 1 | 99.2 x 85.8 x 27.6 | 27 |
| Screen frame (either panel) | 1 | 94.8 x 79.7 x 3.4 | 8 |
| Battery cradle (left and right are mirrored) | 2 | 71.6 x 20.8 x 20.1 | 10 |
| Speaker box | 1 | 42 x 40 x 13 | 6 |
| Board tray | 1 | 45.4 x 33.2 x 20.2 | 4 |
| Light bar | 1 | 34 x 12 x 5.1 | 1 |
| **One clock** | **8 pieces** | | **about 97** |
| Test sample (touch and glow, printed first) | 1 | 80 x 40 x 12 | 13 |
| Hexagon light test: plate, black mask, light bar | 1 | 46 x 56 x 5 | 8 in all |

**Hexagon light test (test 5):** hexagons 4.5, 5.5 and 6.5 mm across, each with a 0.6, 0.8 and 1.0 mm skin, plus a plain 0.8 mm strip for soft dots. Print it top face down in the case colour, and the mask in black. Three lights from the pack of ten sit on the bar and move from row to row; the other seven stay free for the clock. Judge in the dark and in daylight: do the hexagons read clearly, does light leak between them, and is the top plain with the lights off?

Allow about 25% more for supports and waste. The light guide is laser-cut acrylic and the weights are steel, so neither is printed.

**How it opens:** the case splits 32 mm back, where the flat base and flat top already end. Two M2.5 screws go in low on the back, and two tabs hook under the top.

**Screen height (found while splitting, 2026-12-26):** the packaging check allowed 71 mm for the screen, but the panels are 77.0 mm (e-paper) and 75.2 mm (memory LCD). The frame here holds the e-paper at 7.4 to 85.0 mm up and the memory LCD at 5.6 to 81.4 mm up, which leaves a 1 mm wall above the e-paper. The steel follows `mech/pdr/package.py`: a plate behind the screen, a thinner strip under it and two side bars, on a 1.65 mm printed floor. Still to check: the window position against each panel's own borders.
