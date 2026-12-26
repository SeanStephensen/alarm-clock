# Printed parts (proposed split)

`python3 parts.py` splits the approved case into printable parts, checks that they clear each other and the packaged electronics, and prints sizes and weights. It writes STL files to `out/` (not tracked). These are for sizing and pricing, not release files: details such as contacts, clips and tolerances come at CDR.

| Part | Qty | Size (mm) | Each (g, PETG) |
|---|---|---|---|
| Front | 1 | 101 x 86 x 32 | 33 |
| Back | 1 | 99.2 x 85.8 x 27.6 | 27 |
| Screen frame (either panel) | 1 | 94.8 x 79.7 x 3.4 | 8 |
| Battery cradle (left and right are mirrored) | 2 | 71.6 x 20.8 x 20.1 | 10 |
| Speaker box | 1 | 48 x 45.6 x 19.1 | 11 |
| Board tray | 1 | 45.2 x 33.2 x 20.2 | 5 |
| Light bar | 1 | 34 x 12 x 5.1 | 1 |
| **One clock** | **8 pieces** | | **about 105** |
| Test sample (touch and glow, printed first) | 1 | 80 x 40 x 12 | 13 |

Allow about 25% more for supports and waste. The light guide is laser-cut acrylic and the weights are metal, so neither is printed.

**How it opens:** the case splits 32 mm back, where the flat base and flat top already end. Two M2.5 screws go in low on the back, and two tabs hook under the top.

**Screen height (found while splitting, 2026-12-26):** the packaging check allowed 71 mm for the screen, but the panels are 77.0 mm (e-paper) and 75.2 mm (memory LCD). The frame here holds the e-paper at 7.4 to 85.0 mm up and the memory LCD at 5.6 to 81.4 mm up, which leaves a 1 mm wall above the e-paper. The floor weight is stepped to pass under the screen: 88 x 21.6 x 6 mm behind it and 88 x 5.4 x 3 mm under it. The metal (copper or steel) and the balance are settled in PR 108. Still to check: the window position against each panel's own borders.
