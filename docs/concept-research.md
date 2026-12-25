# Vak: concept research

Notes for the concept review (owner's asks, 2026-12-22). Numbers are first estimates to steer choices, not final. Requirements: R-48, R-48a, R-77 in `requirements.md`.

## 0. Concept review plan (started 2026-12-25)

Studio PROCESS.md stage 2: 2–4 alternate wireframes built around stand and rock (R-48a), each with option pricing, then the owner picks a direction.

**Choices for the owner** (checked against `decisions.md`; one card at a time):
1. What the hidden glow is: one dot, a few dots or a small 8x8 matrix (R-36 left the form to concept). Asked 2026-12-25, studio #79. Recommended: a few dots.
2. The direction itself, at the review: which wireframe. Review page (2026-12-25): https://claude.ai/artifact/8NVjohW3xwf2dapaCUAa1K
   - **A. Block** (recommended): 105 x 87 x 70 mm, crisp edges, about 580 g; rests about 1.5 / 1.3 mm of lift.
   - **B. Slim**: 105 x 87 x 52 mm, rear radius 38 mm, base 32 mm, about 450 g (estimate); rests about 1.3 / 0.9 mm.
   - **C. Soft block**: as A with about 6 mm edges and an 8 mm base fillet; gentler, but the rocker says less about where to push.
   - Unit cost, printed case: about CAD 150–250 for all three (target 130–200).

**Settled already** (not re-asked): stand and rock with one rounded rear edge; screen always faces the user; landscape face about 105 x 87 mm from the screen; USB-C only; touch through the case plus the accelerometer; no visible buttons; hidden power button.

**Engineering calls** (Claude's recommendations, shown in the wireframes; the owner can overrule at the review):
- **Face size**: 105 x 87 mm fits both prototype panels (4.2 in e-paper 91.0 x 77.0 mm, 4.4 in memory LCD 94.8 x 75.2 mm) with about a 5 mm border, so one shared case works.
- **Depth**: 70 mm gives rests that hold (R-48a); the wireframes also show a slimmer 52 mm option to weigh against stability.
- **Battery**: two standard 18650 cells in a holder, laid low along the back above the rocker, so they double as ballast and the steel bar can shrink (R-71).
- **Speaker exit**: hidden slots in the flat base; the table reflects the sound. Check 80 dB at 1 m on the breadboard (R-25).
- **Touch zones**: top face (e.g. tap to snooze) and both side faces (e.g. slide for volume), thinned wall over each pad. Mapping stays software (R-41).
- **Ports and vents**: USB-C and the hidden power button on the back face above the rocker; temperature and humidity vent on the back near the top, away from the board and LEDs.

## 1. Case materials: wood or recycled plastic

The case must let the hidden glow through a thin skin (R-36) and sense touch through it (R-44). That rules out metal, and favours light, non-conductive materials. Case size assumed: about 110 x 95 x 45 mm, 3 mm walls, about 120 cm³ of material.

A screening life cycle look (cradle to grave, mainly climate impact). It is not a full ISO LCA, and the numbers come from the sources below or are marked as estimates.

| Material | kg CO2e per kg (material) | Case (about) | Cost per case, CAD | Buy near Vernon | End of life | Glow and touch | Notes |
|---|---|---|---|---|---|---|---|
| Virgin PLA (print) | 5.8 (Prusament LCA) | 150 g, 0.9 kg CO2e | 4 material, 30–60 with a print service | Yes, any Canadian filament shop | Industrial compost only; usually landfill | Good in light colours | Prototype baseline |
| Recycled PETG (print) | 2.6 (Prusament LCA, 56 % less than virgin) | 160 g, 0.4 kg CO2e | 4–6 material (about 25 per kg, e.g. Spectrum r-PETG Porcelain White, 3D Printing Canada) | Yes, ships from Canadian shops | Recyclable in theory (PET family), rarely in practice | Good in white or natural | **Best printed option**: same price as PLA, tougher, a light colour exists |
| Recycled PLA (print) | 2.5 (Prusament LCA) | 150 g, 0.4 kg CO2e | about 5 | Limited colours | As PLA | Good if light colour found | Equal to rPETG on carbon, weaker in a warm car or by a sunny window |
| Recycled HDPE sheet (machined) | about 1–2 (estimate, recycled polyolefin) | 115 g, plus offcuts | 15–40 sheet, plus CNC time | Sheet from plastics suppliers; check BC stock at PDR | Recyclable (code 2), offcuts can go back to a recycler | Glows well (HDPE is translucent when thin); touch fine | Marbled "Precious Plastic" look; can't be glued, needs CNC, softer surface |
| Local hardwood, maple or birch (machined) | about 0.3–0.9 fossil (estimate, kiln-dried hardwood); stores carbon while in use | 85 g in the part, but a 470 cm³ billet, so most becomes chips | 10–20 wood, 50–150 CNC (or a friend's shop) | Yes, BC-grown maple and birch from local hardwood dealers | Biodegradable or burnable; chips to compost or fuel | Light species glow through 0.5–1 mm (R-36); touch fine | **Lowest impact if the chips are used**, warmest feel; machining is the cost |

**Lean for the concept review:** recycled PETG in a light colour for every printed prototype (same cost as PLA, about half the carbon). Then a local maple or birch case as the long-term version, with recycled HDPE as the plastic alternative if wood doesn't hold up. In every option the electronics and battery outweigh the case on impact, so a long-lasting, repairable clock (R-70, R-71) matters more than the case material.

## 2. Controlling the tip

**Correction (2026-12-23).** "Upright down to flat" was drawn as a tip backwards until the screen faces up (B). The owner meant a turn in the screen's own plane, with the screen always facing them. Diagrams of all three: https://claude.ai/artifact/3E2m3DhQaSYqpqAtUZKTTh

**Lead direction: C, stand and rock** (owner's lean, 2026-12-23, not final): "the added function makes idea A feel gimmicky now". The 45° rest may be the everyday angle for a desk unit. Push back, pull forward and rocking are inputs that software maps to anything (example: rock to bring up the next meeting).

Starting side profile for C (coordinator's rough numbers, a starting point to verify on the dummy): 105 wide x 87 high x 70 mm deep, 41 mm flat base, 50 mm rear radius, a 95 x 20 x 12 mm steel bar (about 180 g) as ballast centred 23 mm back and 11 mm up, about 580 g in total (the 400 g for everything except the steel is a guess). The crisp edge between the base and the curve can soften to about an 8 mm radius and still give both rests.

Open questions for the concept review:
- **Charging**: USB-C only (owner, 2026-12-23, no Qi). The port sits above the rear curve so the cable works upright and at 45°, is never pinched, and doesn't stop the clock moving between rests; a right-angle or slim plug may help.
- **Rest depth**: the humps between rests are small; how far the ballast can move before a bump flips it.
- **Rock as an input**: tell a deliberate rock from a knock with the accelerometer.

Candidates compared (no screen-up rest in either):
- **A. Quarter turn in the screen's plane** (owner's original meaning): portrait to landscape, rolling over the one rounded corner, seen from the front. The layout redraws. Ballast near the rounded corner keeps both faces stable; a magnet sliding in a copper tube slows the quarter turn, one way only. The face is near square (about 110 x 95 mm), so the footprint barely changes. 
- **C. Two rests 45° apart** (owner's idea, 2026-12-23): 1. firm upright, screen facing you; 2. leaning back 45° on a rear rocker, where it can rock gently. Push back to rock, pull forward to set firm; either move can be an input. The 45° rest is low and hard to knock over. Check of a sample profile (87 mm high, 70 mm deep, centre of weight 30 mm back and 35 mm up, crisp base edge 40.7 mm back, then an arc of radius 50.3 mm centred at 19.4, 45.6): rests at 0° and 45°, hump near 17°, no rest at 90° because the centre of weight is below the arc centre. Humps are small (about 1.6 mm of lift going back, 1.3 mm returning), so it is sensitive to ballast position: move the ballast lower or further back to deepen them. Reading from bed at 45° is fine for a reflective screen. Needs little damping.
- **B. Tip back to screen-up**: our misreading, dropped.

Cheapest way to choose: a printed dummy of each, with weights.

The owner's idea is a heavy ballast in one corner with something that slows the tip, such as a damped ball bearing. A ball bearing on its own makes things turn more freely, not more slowly: what slows a tip is a damper, which turns motion into heat. With no base or pivot (R-48), the damping has to come from inside the block.

| Option | How it works | Slows the tip? | Cost | Noise, risk |
|---|---|---|---|---|
| A. Rocker edge plus fixed low ballast | A large rounded tipping edge (R-48a) makes the block roll like a rocking chair; a low ballast near that edge stops it slapping over | Somewhat: a smooth roll, but it can bounce | Under 5 (steel or tungsten slug) | Silent, nothing moves |
| B. Rocker plus a sliding magnet in a copper or aluminium tube | A strong magnet slug slides inside a non-magnetic metal tube; eddy currents brake it (a magnet takes seconds to fall through a short copper tube). Tip the block past balance and the slug slides slowly, so the centre of weight moves slowly and the block rolls over gently | **Yes, tunable** by tube wall and length; works the same at any temperature; no fluid | About 10–20 (magnet plus tube) | Soft stops needed at the tube ends to avoid a click; keep the magnet away from the speaker and accelerometer |
| C. Steel ball or slug in an oil-filled tube | The same sliding ballast, slowed by silicone oil | Yes, tunable by oil thickness | About 10–20 | Can leak; slower when cold |
| D. Rotary damper (like a soft-close toilet seat) | A sealed viscous damper on a pivot | Yes, very well | 5–15 | Needs a pivot, so a base: against the one-block ideal |
| E. Soft landing faces | Cork, felt or silicone pads on the two resting faces | Only softens the landing | Under 5 | Silent; can go with any option |

**Lean:** A plus B plus E. The rounded edge gives the roll, the magnet in a tube makes it slow and controlled, and soft faces quiet the landing. Prove it with a printed dummy block before anything else (R-48), trying A alone first, then adding B.

## 3. One rounded tipping edge

Owner's preferred direction (2026-12-22): only the edge the clock moves over is generously rounded; the others are tighter. In A it is the corner seen from the front; in C it is the rear rocker seen from the side.
- It shows how to use the clock without a word: the shape is the instruction (form follows function).
- The rocker radius sets how the tip feels. Start near 15–25 mm and tune it on the printed dummy.
- Other edges: small but not sharp, about 1.5–3 mm. Wood chips and printed parts snag at a true point, and a small radius still reads as crisp.
- The ballast sits near the rounded edge, so the centre of weight is low in both resting positions.
- One obvious motion either way: A turns one way and is turned back by hand; C is pushed back and pulled forward.

## 4. Sleep-phase wake from a wearable (lookup, 2026-12-23)

Sleep-phase wake stays out of v1 (decided 2026-12-18); this note only records what was checked.
- Consumer sports watches generally don't give a live sleep-stage feed; stages appear only after the watch syncs to its app.
- Many can broadcast heart rate over Bluetooth, which the ESP32-S3 could receive, but usually only in a manually started mode, and all-night use and battery drain are unconfirmed (e.g. https://support.coros.com/hc/en-us/articles/360040256991-Broadcast-heart-rate).
- Heart rate alone separates sleep stages poorly; adding motion helps (https://pmc.ncbi.nlm.nih.gov/articles/PMC6930135).

Lean: keep it a later software option with no extra hardware in v1. The under-mattress sensor idea (studio #10) is the better source, with wearable data as a rough comparison.

## 5. Smaller case and tapered rocker (owner's ideas, 2026-12-25, not decided)

Page: https://claude.ai/artifact/X8YNi7Y9tN7uvEKgGfS4Lj . Earlier wireframe cards (studio #79, #80) withdrawn while this is weighed.

**Smallest case around the screen pocket: 101 x 86 x 60 mm** (was 105 x 87 x 70). Width = 4.4 in memory LCD 94.8 mm + 3 mm border each side; height = 4.2 in e-paper 77 mm + ribbon bend + border; depth set by the rocker (60 mm gives about 1.7 mm of lift for both rests; about 56 mm is the floor). Profile: flat base 30 mm deep, then one 60 mm radius arc centred on the front face 52 mm up, meeting the back face at 52 mm; centre of weight about 19 mm back, 33 mm up. Two 18650 cells stand upright at the ends behind the screen (z 17–83 mm, in printed cradles); steel bar on the floor under them; speaker between the cells above the steel; boards above it; tapered back mostly air (possible speaker box).

**Correction (2026-12-25):** the first reading kept the top as a rectangle plus a trapezoid and said a pure trapezoid top must shorten the rocker's front edge. That is only true with straight ends. The owner asked why the top can't be a simple trapezoid; it can. Redrawn with a true trapezoid top (full width at the screen, narrowing straight to the back) two ways:

- **A. Folded ends:** one fold line per end, from the top front corner down to the end of the base edge. In front of it the end stays flat and square; behind it one flat face slopes in. Front face stays a full rectangle; base and the rocker's front edge stay full length. The back face widens slightly towards the bottom: the rocker's back edge is shortened about 0.8 times as much as the top's.
- **B. Straight ends:** ends run straight from front to back. Base and rocker front edge shorten by half the taper at each end.

Sizes run from the rocker's back edge losing at least 10 mm each end (size 1) to a top back edge of a quarter of the length (size 4). Rests are unchanged (about 1.7 / 1.7 mm) because the steel puts the centre of weight in the same place.

| Size | Top back edge | A: rocker front / back | A: contact at 45° | A fits | B: rocker front / back | B: contact at 45° | B fits |
|---|---|---|---|---|---|---|---|
| 1 | 76 mm | 101 / 81 | 94 mm, sideways past 55° | yes | 88 / 76 | 83 mm, past 52° | yes |
| 2 | 59 mm | 101 / 67 | 90 mm, past 54° | yes | 80 / 59 | 71 mm, past 48° | yes |
| 3 | 42 mm | 101 / 54 | 86 mm, past 53° | yes | 72 / 42 | 59 mm, past 42° | no: steel bar needs ~73 mm of floor, 66 left |
| 4 | 25 mm | 101 / 40 | 81 mm, past 51° | no: 21 mm left between the cells for boards (needs ~25) | 63 / 25 | 47 mm, past 36° | no: 20 mm for boards; steel needs ~71 mm, 58 left |

Weight about 450–480 g (steel about 160–170 g, 18 x 16 mm section). The earlier 396–421 g let parts overlap in the quick model. Calculated from estimated part weights; CAD settles the layout.

**Owner's lean (2026-12-25, not final): 2A with a 1 in rounded top back edge**, plus very subtle fillets on every other edge (R-63). Renders: https://claude.ai/artifact/FYsD4RweLXo73Z6WHjL7gy (1A vs 2A vs plain block) and https://claude.ai/artifact/Hu646VQJtgUru74nxwDa7W (½ in and 1 in rounding). All four rounded versions work: parts and rests unchanged, steel about 2 g lighter. The 1 in rounding leaves about 9 mm of flat back (34 mm when sharp), which is tight for USB-C; see the port note in the next update. The rocker (60 mm radius) stays the dominant curve, so R-48a's single edge that shows how to move it still reads.

**Touch and glow checks:** ESP32-S3 has 14 touch pins (GPIO 1–14), so 3–5 zones are free (avoid strapping GPIO 3). Zones need not be in a line: a row of three or a triangle (two front, one mid-depth back) both fit every size of the trapezoid top; on the stronger tapers the outer pads move in slightly (row spacing about 28 mm on size 4). Espressif guide: 8–15 mm pads, 12 typical, at least 5 mm apart, overlay up to 3 mm (written for the older ESP32; a sound start for the S3); larger pads (a third of the top) to be tested on the dummy. Swipe works along a row (slider needs at least two neighbouring zones). Weaker on battery (no earth ground): test early. Tap vs push or rock: touch plus movement within about 0.2 s counts as a push or rock. One LED per zone works as virtual buttons with ring pads (copper blocks light). Whole-case even glow: not in wood; uneven and power-hungry even in a printed translucent case.

## Sources
- Prusament PETG and PLA recycled LCA: https://blog.prusa3d.com/introducing-prusament-petg-recycled-with-calculated-life-cycle-assessment_65806/
- Kimya recycled PETG LCA (35 % less CO2): https://3dprintingindustry.com/news/recycled-petg-3d-filament-can-cut-co2-emissions-by-35-according-to-kimya-life-cycle-analysis-221047/
- Recycled PETG in Canada: https://3dprintingcanada.com/a/p/products/porcelain-white-1-75mm-spectrum-r-petg-filament-1-kg , https://filaments.ca/products/recycled-petg-filament-black-1-75mm-1kg
- Recycled HDPE sheet: https://www.mcmaster.com/products/recycled-hdpe/ , Precious Plastic: https://bazar.preciousplastic.com/
- Wood and HDPE figures are estimates in the range of the ICE embodied-carbon database; check before PDR.
