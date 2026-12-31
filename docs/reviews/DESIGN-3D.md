# 3D design review: Vak clock 1, rev A

**Status: open. Review model 4 (2026-12-31) is ready for the owner's approval.** The first test order also waits for the rocker print test and the owner's go-ahead to order.

Page: https://claude.ai/artifact/95EVhjpntJmhZocyxY6DKY (source `site/review/`, model `mech/review/`).

## What the approval covers
- The inside layout, the parts and the assembly steps shown here.
- The outside, which is the shape you approved with three small changes: a slimmer USB-C opening, a hexagon power button hole, and hexagon top lights.
- Charging with a right-angle USB-C cable, because a straight plug hits the table when the clock leans back.
- A smaller base label for Vak, 84 % of the standard size, so it doesn’t cross the case split.
- three.js for this 3D page. It’s free under the MIT licence and isn’t part of the clock.

Decided later, by a test:
- The 35° base, by your rocker print.
- Hexagon size and skin thickness for the top lights, by the printed light test.
- Loudness, by the speaker test.

## Findings and solutions
| # | Problem | State | Solution | Backup or still open |
|---|---|---|---|---|
| 1 | The screen can't go into the case as it was split | Approved 29 December | I moved the split to just behind the screen. Now every part slides in from the front, and I checked each path. The cost is a fine line around the case 7.6 mm behind the face, where the old split followed an existing crease. You approved this split on 29 December. |  |
| 2 | The USB-C board and the speaker need the same space | Solved in the model | A socket that points straight out: GCT USB4750-GF-C, 6.84 mm deep, CAD 2.42 at DigiKey.ca, 172 in stock on 31 December. It sits on a strip of prototype board in the sound collar, clear of the speaker. The opening gets smaller to suit, and the recess goes from 2 mm to 0.5 mm. | The six pins may not line up with the prototype board. If they don’t, they get short wires instead. The size and depth don’t change. |
| 3 | The boards are bigger than the earlier model assumed | Fixed on this page | I rearranged the inside with real sizes. Everything now fits the approved outside shape. The charger's round jack must come off, and its size needs measuring. |  |
| 4 | The temperature board touches the left glow light | Solved in the model | Both glow lights move up 11 mm, and the board sits further in, behind a short duct to the vent holes. Same Adafruit 5665 board, no new part. The lights still clear the speaker and grille. One of the four holes ends up behind the collar, so three do the work. | One of the four vent holes sits behind the collar. If readings run warm, a smaller sensor board fits the same spot. |
| 5 | No battery protection circuit | Part chosen, one price open | One protection board for both cells: ABRA BAT-C-18650-S1-L, 3 A, from Montreal. Vak should draw about 2.2 A at most. The space behind the left cell is 36.7 x 7 x 3 mm, and boards of this common type measure about 33 x 7 x 3 mm. | ABRA’s page wouldn’t load, so its price is still open. It’s in the second order, not the first. Backup: Tenergy 32190. |
| 6 | Nothing behind the hidden power button's hole | Solved in the model | A small push button, C&K PTS645SL43-2 LFS, 6 x 6 x 4.3 mm, CAD 0.43 at DigiKey.ca, 29,185 in stock. It sits on the same strip as the USB-C socket. The hole is now a 2 mm hexagon, and a 1 mm paperclip goes straight to the button in the model. |  |
| 7 | The top lights show as separate dots | Accepted, hexagon shape to test | The top is thinned to 0.8 mm only in seven hexagon pockets, 5.5 mm across, with a black mask underneath. In a light simulation the edges stay sharp: 0.7 mm outside a hexagon there’s almost no light. The middle is brightest and the corners are a bit under half as bright. Press Lights to see it. | The printed test decides the size and skin thickness, and checks that nothing shows with the lights off. If the hexagons don’t read well, leave the mask out for plain soft dots. |
| 8 | The speaker sits lower than its grille | Solution to test | The speaker stays low for balance and moves 1.2 mm further in, against a new ledge. With the cone pushed out 1.5 mm, 0.5 mm of space is left. The speaker box now reaches down to the base, so it keeps about the same air inside. A printed collar and foam lead the sound to the grille. | The 1.5 mm of cone travel is my guess, because the maker gives no figure. The speaker test comes first. If it’s under 80 dB, the grille grows downwards beside the USB-C socket. |
| 9 | Board mounts and screen clips aren't drawn | Solved in the model | Every board now has a place to sit. Main board: four pegs and two pairs of hooks on the slope. Charger, screen adapter and wiring board: grooves in the rack. Amplifier, motion sensor and booster: grooves on the battery cradles. Clock board, gauge and power switch: slots on the speaker box. Temperature board: posts and two M2.5 screws. Screen: pressed forward by four foam pads, no screws. | Screws into threaded inserts where a groove turns out loose. |
| 10 | Parts missing from the order list | Parts chosen | Threaded inserts: 3DLabTech M2.5 x 3.5 x 4, pack of 50, about CAD 7, Canadian shop. Foam: Frost King open-cell tape, 3/8 in x 17 ft, Canadian Tire 064-0961. Grille cloth: Parts Express 260-335, USD 9.98, or any thin black voile you can blow through. Battery contacts: Keystone 209 and 228. Screen lights: Adafruit 6141 and 6139. Clear front: 3 mm acrylic, laser cut. Screws: Keystone 29301. | The warm screen lights were out of stock until about 25 January. None of these is in the first order. All but the screen lights and clear front wait for the final design. |
| 11 | The base has to rock | Working shape, waiting for your test print | The model now has the same 35° curve as your test print. With the real parts it settles at 35.6°, weighs 577 g, and doesn’t fall back until about 69°. The steel, floor, label and sound collar are refitted to it. | Your print decides the angle. Changing it a few degrees means changing one number and rerunning the checks. Nothing in the first order depends on it. |
| 12 | A straight USB-C plug hits the table | Needs your OK | Charge with a right-angle USB-C cable, with the cable leaving sideways or up. A plug that sticks out 14 mm leaves about 6 mm at the 35° rest. | With a straight cable it can still charge standing upright. Raising the socket enough to clear the table while rocking would mean moving the speaker grille. |
| 13 | The base label crosses the case split | Needs your OK | The same hexagon label at 84 %, 22.6 mm point to point, turned a quarter turn. It sits fully on the body. | The other choice is full size across the split, cut along the line. Every other product keeps the standard size. |
| 14 | The steel needed filing to size | Solved in the model | All the steel is now standard flat bar that only needs cutting to length: 1/4 x 3/4 in for the floor plate and middle pieces, 1/4 x 1/2 in for the side bars, 1/8 x 1/4 in for the front strip. Metal Supermarkets lists all three and cuts them for you. | Price not quoted yet. It waits for the final design. |

## Checked in model 4
- `check.py`: every part against every other part, case shells included, and the straight path each part takes in, in build order. No clashes. The only overlap is on purpose: the two sensor board screws cut their thread in the plastic. The USB-C socket passes through its opening on purpose.
- `travel.py`: the speaker cone pushed out 1.5 mm (a guess) keeps 0.5 mm to the USB-C strip; a USB-C plug has 0.5 mm around it; a 1 mm paperclip reaches the button; nothing but the case touches the table from 0 to 60°. A straight 30 mm plug touches the table at 34°, a right-angle one (14 mm, cable sideways or up) at 46°. The clock needs about 40 mm behind it to rock.
- `export.py`: 577 g, centre 20.2 mm back and 31.9 mm up. It settles at 35.6° (target 35°) and falls back past about 69°. About 0.64 N at the top tips it from upright, 0.36 N pulls it back, 1.41 N pushes it over. All calculated.
- Hexagon lights (`hexglow.py`, a simple ray simulation): corners are 0.42 as bright as the middle, and light 0.7 mm outside is 0.01. The mask clears the touch pads by 0.2 mm.
- Ten printed pieces, about 106 g (`mech/print/case.py`).
- Not checked: wire routes, printed fit, print supports, the USB-C socket's pin spacing, ABRA's price, the thickness of the light filaments and foam, the size of the battery contacts.

## Approval
- 2026-12-29, case split only: "For Vak seam, yes."
- 2026-12-31, whole design: **not approved.** The owner tapped "Approve the review" on the decision card, then said it was a mistake: "I still need to approve both reviews my mistake". Everything under "What the approval covers" is still a proposal.
