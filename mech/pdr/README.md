# PDR packaging check

**Note (2026-12-31):** these are the checks for the PDR shape. The base curve changed after it; the current fit and balance checks are in `mech/review/`.

**Correction, 2026-12-28:** "real parts" and "datasheet sizes" below were wrong for several boxes. The main board, charger, USB-C board and light strip were drawn too small, and some boards were missing. Don't rely on "everything fits" here. See `docs/reviews/LESSONS-3d-review.md`.

`python3 package.py` places the real parts (as boxes, datasheet sizes and weights) inside the approved 2A case, checks a 2 mm wall and no overlaps, and reports the weight and centre of weight.

Result 2026-12-25: everything fits (cells stand upright towards the front, inboard of the folds; boards between them; speaker in a sealed box behind; about 120 g of steel on the floor between the cells; the 94.8 mm memory LCD leaves about 1 mm of side wall at its top back corners). Total about 445 g. The centre of weight comes out about 21.6 mm back and 37 mm up, higher and further back than the dummy estimate, so on the pure rocker curve the back rest would sit at about 55°. Options are with the owner: https://claude.ai/artifact/F5yg1iMicF1v9eWDjSzrgQ

Update 2026-12-25 (owner): the rocker is reshaped to balance at 45° with this weight (41.4 mm radius centred 18.6 mm back, 40 mm up; flat base 29.3 mm; flat back from 40 mm up) and has a 20 mm flat at 45° for a firm catch. Page: https://claude.ai/artifact/FGuFpAetDVPUQqVT4u1icW

Update 2026-12-25 (owner): slimmed to about 54 mm. 6 mm steel floor plate plus steel between the cells (about 218 g of steel, about 540 g in all); centre of weight about 19.5 mm back, 31 mm up. Speaker faces back in a shallow box behind the cells; USB-C on a mid-mount board behind it, low on the back. The steel plate is enclosed: it sits on the 2 mm printed floor, so no steel shows. All parts fit with the approved fold planes (`python3 package.py`).
