# 3D design review: Vak clock 1, rev A

**Status: waiting for the owner's approval.** No parts are ordered before it (studio PROCESS.md, "3D design review").

Page: https://claude.ai/artifact/95EVhjpntJmhZocyxY6DKY (source `site/review/`, model `mech/review/`). Review model 1, 2026-12-28.

## Findings
| # | Problem | State | Detail | Next |
|---|---|---|---|---|
| 1 | The screen can't go into the case as it was split | Fixed on this page | The proposed split was 32 mm back. The case narrows towards the back, so that opening is only 76 mm wide at the top, and the screen is 91 mm. | I moved the split to just behind the screen. Now every part slides in from the front, and I checked each path. The cost is a fine line around the case 7.6 mm behind the face, where the old split followed an existing crease. |
| 2 | The USB-C board and the speaker need the same space | Open | The board is 14.2 mm deep. There's only 7.6 mm between the speaker and the back wall. | Find a socket that is at most 7 mm deep. The charger has its own USB-C port, so the first tests don't need one. |
| 3 | The boards are bigger than the earlier model assumed | Fixed on this page | The main board is 52.3 mm long and had 39 mm. The charger is 41 x 33 mm and had 30 x 23. The screen adapter, booster, power switch and wiring board had no space at all. | I rearranged the inside with real sizes. Everything fits the approved outside shape except problems 2 and 4. The charger's round jack must come off, and its size needs measuring. |
| 4 | The temperature board touches the left glow light | Open | The board is 25.5 x 17.7 mm. The pocket drawn for it was 13 x 7 mm, the size of the sensor alone. | Move the left glow light up about 11 mm, and the right one to match, or put the sensor on a smaller board. To settle before the case is printed. |
| 5 | No battery protection circuit | Open | The cells are bare, and the charger only guards charging. The fuses trip on a short but don't stop a deep discharge. This was already on the risk list. | Choose and place a protection board before cells go into a closed case. Nothing suitable is on the order list yet. |
| 6 | Nothing behind the hidden power button's hole | Open | The hole is 12 mm right of the USB-C port, seen from the front. The switch board is too big to sit there. | Add a small push button on two wires. It isn't on the order list. |
| 7 | The top lights are too close to the surface to blend | Test first | They have 2.3 mm to the thin skin. The plan was 6 to 13 mm for one smooth sweep. The packaging model had also squeezed them into 32 mm; this page uses the approved 13 mm spacing. | Print the small light test piece first. A diffusing film may be enough; if not, expect seven soft dots. |
| 8 | The speaker sits lower than its grille | Test first | The middle of the speaker is 40.6 mm up and the middle of the grille is 53.9 mm up. Raising the speaker 10 mm would spoil the balance. | Measure loudness in the first printed case. The grille can move down only if the USB-C port moves too. |
| 9 | Board mounts and screen clips aren't drawn | Open | The loose boards sit in the right place with nothing holding them. The frame has no fixing to the face. | Detailed design work, once the breadboard has proved the parts. |
| 10 | Parts missing from the order list | Open | Battery contacts, protection board, push button, bare wiring board, screen light LEDs and guide, black grille cloth, speaker sealant. | Not needed for the first test order. The light guide, side lights, protection board and button come in the second one, once exact parts are chosen. |

None of these holds up the first test order (`bom/README.md`, sorted by test on 2026-12-29).

## Proposed changes in the review model, not yet approved
- Case split moved from 32 mm to 7.6 mm behind the face, so the screen fits in. This replaces the front and back in `mech/print/parts.py`.
- Main board under the 45 degree slope; charger, screen adapter and wiring board in a rack between the cells; the other boards beside the cells and the speaker.
- Battery cradles turned to open forwards; speaker box 2.4 mm larger; steel front strip 80 mm long instead of 88 mm.
- Balance with these changes: about 563 g, centre 19.9 mm back and 31.1 mm up; both rests hold (`python3 export.py`).

## Approval
Date and the owner's words go here.
