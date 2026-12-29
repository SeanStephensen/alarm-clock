# 3D design review: Vak clock 1, rev A

**Status: waiting for the owner's approval.** No parts are ordered before it (studio PROCESS.md, "3D design review").

Page: https://claude.ai/artifact/95EVhjpntJmhZocyxY6DKY (source `site/review/`, model `mech/review/`). Review model 3, 2026-12-29.

## Findings and proposed solutions (review model 3, 2026-12-29)
Problem 1's case split is approved (2026-12-29). The rest are proposals, not yet approved. The original detail of each problem is on the page.

| # | Problem | State | Solution | Backup or still open |
|---|---|---|---|---|
| 1 | The screen can't go into the case as it was split | **Approved 2026-12-29** | I moved the split to just behind the screen. Now every part slides in from the front, and I checked each path. The cost is a fine line around the case 7.6 mm behind the face, where the old split followed an existing crease. | None needed |
| 2 | The USB-C board and the speaker need the same space | Solved in the model | Use a socket that points straight out: GCT USB4750-GF-C, 6.84 mm deep, CAD 2.42 at DigiKey.ca, 172 in stock. It goes on a strip of prototype board held in the new sound collar, clear of the speaker. The opening gets smaller to suit, and the recess goes from 2 mm to 0.5 mm. | If the pins don't match the prototype board's holes, wire them directly. The maker's drawing couldn't be opened to check. |
| 3 | The boards are bigger than the earlier model assumed | Fixed on this page | I rearranged the inside with real sizes. Everything now fits the approved outside shape. The charger's round jack must come off, and its size needs measuring. | None needed |
| 4 | The temperature board touches the left glow light | Solved in the model | Both glow lights move up 11 mm, and the board sits further in, behind a short duct to the vent holes. Same Adafruit 5665 board, no new part. The lights still clear the speaker and grille. One of the four holes ends up behind the collar, so three do the work. | Swap to a smaller sensor board if the readings run warm. |
| 5 | No battery protection circuit | Part chosen, size to confirm | One protection board for both cells: ABRA BAT-C-18650-S1-L, 3 A, from Montreal. The most Vak should draw is about 2.2 A. It sits behind the left cell, in a space 36.7 x 7 x 3 mm. | Tenergy 32190 (6 A, 36.7 x 4.2 x 2.2 mm, USD 8.49, US shop) fits the same space. ABRA's price and exact size couldn't be confirmed. |
| 6 | Nothing behind the hidden power button's hole | Solved in the model | A small push button, C&K PTS645SL43-2 LFS, 6 x 6 x 4.3 mm, CAD 0.43 at DigiKey.ca, 29,185 in stock. It sits on the same strip as the USB-C socket. The hole is now a 2 mm hexagon, and a 1 mm paperclip goes straight to the button in the model. | None needed |
| 7 | The top lights show as separate dots | Accepted, hexagon shape to test | Seven 5.5 mm hexagon pockets in the top, 0.8 mm skin, black mask underneath. Same seven lights at 13 mm, no dividers. | The printed test decides the size and skin thickness, and checks that nothing shows with the lights off. If the hexagons don’t read well, leave the mask out for plain soft dots. |
| 8 | The speaker sits lower than its grille | Solution to test | Leave the speaker low for balance and add a printed collar with foam that joins it to the grille. A quick calculation says the grille lets sound through freely up to about 4 kHz. No bought part except foam tape. | If it measures under 80 dB, enlarge the grille downwards on both sides of the USB-C socket. |
| 9 | Board mounts and screen clips aren't drawn | Solved in the model | Every board now has a place to sit. Main board: four pegs and two pairs of hooks on the slope. Charger, screen adapter and wiring board: grooves in the rack. Amplifier, motion sensor and booster: grooves on the battery cradles. Clock board, gauge and power switch: slots on the speaker box. Temperature board: posts and two M2.5 screws. Screen: pressed forward by four foam pads, no screws. | Screws into threaded inserts where a groove turns out loose. |
| 10 | Parts missing from the order list | Mostly chosen | Battery contacts: Keystone 209 and 228, two of each, CAD 1.48 in all. Screen lights: Adafruit 6141 warm and 6139 cool, three of each, USD 15. Clear front: 3 mm acrylic, laser cut. Wiring board and USB-C strip: Adafruit 4785 prototype board. Screws: Keystone 29301, M2.5 x 6 mm. | Still to pick: the threaded inserts, foam tape and grille cloth. The warm lights are out of stock until about 25 January. |
| 11 | The base no longer rocks | Under test | The base curve is being redesigned with small test prints before anything else depends on it. The base, the steel weights and the base sticker shown here are the old version. | Taking the flat away isn’t enough: by calculation the clock would settle near 59°, not 45°. The curve or the weights have to move too. |

None of these holds up the first test order (`bom/README.md`, sorted by test on 2026-12-29).

## Checked in model 3
- `check.py`: no part overlaps another except a 3.5 mm³ sliver where face and body meet; every part can slide in, in build order. The USB-C socket passes through its opening on purpose.
- `export.py`: about 578 g, centre 20.2 mm back and 31.4 mm up; both rests hold.
- Hexagon lights (`mech/review/hexglow.py`, a simple ray simulation): with 5.5 mm hexagons and a 0.8 mm skin, corners are 0.42 as bright as the middle and light 0.7 mm outside is 0.01. The mask clears the copper touch pads by 0.2 mm and the lights by 0.7 mm, and it isn't metal, so it shouldn't disturb touch.
- The thicker top moved the weight up slightly, so the steel side bars grew from 20 to 21.5 mm and the middle stack moved 0.6 mm forward. Both rests hold as before.
- Not confirmed: the USB-C socket's pin spacing, the size and price of the ABRA protection board, the thickness of the light filaments, the size of the battery contacts and the inserts.

## Proposed changes in the review model, not yet approved
- (Approved 2026-12-29) Case split moved from 32 mm to 7.6 mm behind the face, so the screen fits in. It replaces the front and back in `mech/print/parts.py`, which get redrawn once the base shape is settled.
- USB-C opening closed up around the slim socket, recess 0.5 mm instead of 2 mm. Power button hole: a 2 mm hexagon to match the vent (`mech/concept/vak.py`).
- Top: 2 mm thick with seven hexagon pockets thinned to 0.8 mm, and a flat black mask under it.
- Main board under the 45 degree slope; charger, screen adapter and wiring board in a rack between the cells; the other boards on the cradles and the speaker box.
- Battery cradles turned to open forwards; speaker box 2.7 mm larger; new sound collar behind the grille; steel front strip 80 mm long instead of 88 mm.

## Approval
- 2026-12-29, case split only: "For Vak seam, yes."
- Whole design: still open, and it waits for the base shape.
