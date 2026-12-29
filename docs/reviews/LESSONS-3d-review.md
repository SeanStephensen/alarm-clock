# Lessons learned: the 3D design review

Product: Vak · Extra review, asked for by the owner · Date: 2026-12-28
Status: **agreed by the owner, 2026-12-28**. The 10 problems are on the [3D design review page](https://claude.ai/artifact/95EVhjpntJmhZocyxY6DKY).

## Where Vak was
Vak hasn't reached the CDR (target April 2027). It passed the PDR on 2026-12-26 and is in stage 3. No parts have been ordered. The PDR is still where most of the real mistakes should have been caught, because that is where the shape was approved.

## The 10 problems
| # | Problem | Got in | Should have been caught | Effect |
|---|---|---|---|---|
| 2 | USB-C board and speaker need the same space | 2026-12-25, case slimmed from 60 to 53.6 mm | PDR | **Part:** needs a socket at most 7 mm deep |
| 3 | Boards bigger than the model | 2026-12-25, packaging check | PDR | **Form, near miss:** inside rearranged, outside shape survived. The charger's round jack comes off |
| 6 | No button behind the power button's hole | 2026-12-22, button decided; board picked later without checking it could sit there | PDR | **Part:** add a small push button |
| 7 | Top lights too close to the surface to blend | 2026-12-25, packaging check | PDR | **Look, possibly:** seven soft dots instead of one sweep. Closed 2026-12-29: the owner is fine with dots |
| 8 | Speaker 13 mm lower than its grille | 2026-12-26, partly corrected that day | PDR | **Sound, possibly:** measured in the first printed case |
| 1 | Screen can't pass through the case split | 2026-12-26, proposed split | When the split was drawn | **Form:** a fine line 7.6 mm behind the face, waiting for the owner's OK |
| 4 | Temperature board touches a glow light | 2026-12-26, sensor pocket | When the pocket was drawn | **Part or form:** smaller board, or both glow lights move up about 11 mm |
| 5 | No battery protection circuit | Known, on the risk list since 2026-12-26 | On time | **Part:** still to pick |
| 9 | Board mounts and clips not drawn | Not started | On time | None: detailed design work |
| 10 | Parts missing from the order list | Not started | On time | **Cost:** not priced yet |

So five got past the PDR, two came in just after it, and three are normal open work.

**Cost so far:** no money lost, because nothing was ordered. The added parts (slim socket, push button, protection board and the rest of problem 10) aren't priced.

## Why it happened
1. **Guesses were labelled as real sizes.** The PDR check said "real parts, datasheet sizes". The main board was drawn 39 mm long and is 52.3 mm, a size its maker publishes. The USB-C board was drawn 6 mm deep and is 14.2 mm. The owner approved the shape on that claim.
2. **Changes weren't checked against earlier decisions.** The lights were approved 13 mm apart with a 6 to 13 mm gap to the surface, then drawn in a 32 mm strip with less room. The charger was swapped on 2026-12-26 and its box stayed the same.
3. **Nobody tried to put it together.** The check looked for overlaps with every part already in place, never at how each one gets there.

The lesson "real part sizes before a shape is approved" was adopted on 2026-12-26. Less than two hours later the sensor pocket was merged at 13 x 7 mm for a 25.5 x 17.7 mm board. The rule was written down, but nothing checked it.

## Why parts were about to be ordered before the CDR
The owner asked this the same day. Ordering for tests is allowed in stage 3: the breadboard answers questions the CDR depends on (charger heat, touch through the case, loudness, an even screen light). But the list had grown past that. It includes parts for a second clock (second screen, USB-C board, power switch and steel), and the test for risk 1, the charger's heat, sits in the third order instead of the first.

## What worked
- The owner's rule, a 3D review before ordering, caught all of this before any money was spent.
- The outside shape survived, but that was luck. If the real boards hadn't fitted, the approved 53.6 mm depth would have been reopened.

## What to change
| # | Cause | Change | Where it goes | Agreed |
|---|---|---|---|---|
| 1 | Guesses labelled as real | Every size has a source. Guesses are named to the owner before he approves a shape | Studio process, "Fit check" | Yes, owner 2026-12-28 |
| 2 | Changes not checked | The check re-runs with every part, shape or hardware decision change, and compares against logged decisions | Studio process, "Fit check" | Yes, owner 2026-12-28 |
| 3 | Assembly never tried | The check tests that each part can get to its place, at the concept review and the PDR | Studio process, "Fit check" | Yes, owner 2026-12-28 |
| 4 | Order list grew past testing | Before the CDR, every order line names the test it is for. Everything else waits for the CDR | Studio process, "Rules" | Yes, owner 2026-12-28 |

The full 3D page stays where it is, before ordering. Boxes are enough for the early check.

## Where it helps next
Lim (the keyboard) has no 3D model yet, so it can use this from the start. The check goes on its list before its case shape is approved in January.

## Owner's notes
- 2026-12-28: "How did we get to CDR with design mistakes? Can we avoid that in future products? For example, bigger deal if that impacted component choice, overall form, cost, etc"
- 2026-12-28: "Why are we ordering before Cdr??"
- 2026-12-28: chose "Adopt both" on the card: the fit check, and only test parts before the CDR.
