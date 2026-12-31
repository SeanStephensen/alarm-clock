# Concept review: approved

Date: 2026-12-25. Result: **approved by the owner, 2026-12-25** ("Yes to everything in Vak, except why is usb on right side instead of back", then "Yea go 2a jack on back"). Nothing is locked until a built clock has been held; changes go through the PDR. The owner is happy with the shape and wants no separate weighted test (2026-12-25): the first clock is built with its real electronics, and the steel goes in last, trimmed or slid until both rests feel right.

## Direction
| Area | Choice | Status |
|---|---|---|
| Motion | Stand and rock: firm upright rest plus a 45° rear rocker rest; push back, pull forward and rock are inputs (R-42, R-48, R-48a) | Owner's lean, 2026-12-23 |
| Size | 101 x 86 x 60 mm, set by the 4-inch-class screens and the rocker | Engineering, 2026-12-25 |
| Shape | **2A**: folded ends (one fold per end from the top front corner to the end of the base edge), top a true trapezoid with a 59 mm back edge; rocker curve (updated 2026-12-25 after the packaging check: 41.4 mm radius with a 20 mm flat at 45° for a firm catch, see decisions.md); **1 in (25.4 mm) rounded top back edge** | Owner's lean, 2026-12-25 |
| Feel | Very subtle fillets (start 1.5 mm) on every other edge, to soften how it feels in the hand (R-63) | Owner, 2026-12-25 |
| Touch | **Three large pads in a row on the flat top** (10 to 28 mm back; centre 24 mm wide). One big button, a swipe across, or two or three buttons: what each does is set in software (R-41, R-44) | Owner, 2026-12-25 |
| Glow | **7 hidden lights** on a line 19 mm back, 13 mm apart, under the pads; **no dividers**. Visible dots are fine (owner, 2026-12-29); they no longer have to blend into one sweep. A wall separates them from the screen. Wood version: one long thinned strip with a clear backing (R-36) | Owner, 2026-12-25 |
| USB-C | **Back, centred**, on the flat between the rocker and the rounding (about 56 mm up), in a pocket about 2 mm deep so the plug's overmold seats and the case takes side loads; through-hole socket on a board screwed to the case; reset pinhole 12 mm to the right. Charge upright with any cable; a right-angle cable also works at 45°. [Comparison](https://claude.ai/artifact/Xaborh58AiWJaGhqvUqDcN) (R-50) | Owner, 2026-12-25 |
| Charging | **2 A** (about 4 hours for two cells in parallel, about 1 A per cell, well inside the cells' standard charge rate) through a switching charger, from a 10 W or larger USB-C charger. 4 A not worth it: more heat and battery wear for no gain overnight. The 7 lights get a power switch so they draw nothing when dark (R-50, R-51) | Owner, 2026-12-25 |
| Screen | 4.2 in e-paper and 4.4 in memory LCD prototypes in one shared case (R-31) | Decided 2026-12-22 |
| Material | Recycled PETG for prototypes; local maple or birch later (R-77) | Lean |

Pages: [study](https://claude.ai/artifact/X8YNi7Y9tN7uvEKgGfS4Lj), [1A vs 2A](https://claude.ai/artifact/FYsD4RweLXo73Z6WHjL7gy), [rounding](https://claude.ai/artifact/Hu646VQJtgUru74nxwDa7W), [soft-edged 2A, port and dummy](https://claude.ai/artifact/8451x6uuKVCvZiEV54YMQ4), [pads and lights](https://claude.ai/artifact/4qJcNi3wK3gHMxH6CNDQtz). CAD: `mech/concept/`.

## Alternatives weighed
Block, slim and soft wireframes (105 x 87 x 70/52 mm); the smaller 101 x 86 x 60 mm case with four taper sizes, straight or folded ends (1A–3A, 1B–3B) and a plain block; ½ in or 1 in rounding; small pads in a row, large pads, or a triangle; 5 or 7 lights; crisp dots or blended.

## Option pricing (estimates, per clock, printed case)
- Base build (ESP32-S3 board, screen, cells, charger, speaker, sensors, printed case): about CAD 150–250 (benchmark.md), against the 130–200 target.
- 7 addressable LEDs plus a power switch: about CAD 3–6.
- Steel ballast (about 165 g of flat bar): about CAD 5–10.
- No separate dummy or weighted test (owner, 2026-12-25). The dummy files stay in `mech/` as a fallback.

## What the first built clock must prove
1. Both rests hold firmly (designed about 1.6 mm of lift each way) and the move between them feels controlled.
2. A tap on the top at the 45° rest nods it only a little, and it settles quickly.
3. A swipe across the top doesn't slide it (with rubber feet), and a knock doesn't tip it sideways.
4. The weight (about 460 g) and the soft edges feel right in the hand (R-63).
5. The pads are easy to find and reach in both rests, including half asleep.
6. A USB-C cable works upright, the pocket fits common cables (tune its size and depth with the owner's own cables), and the case, not the socket, takes the load if the clock is rocked back with a cable in.
7. The size and the 1 in rounding look right on a bedside table and a desk.

**Steel fitted last:** the electronics' weight changes the balance, so the steel goes in after them, as flat-bar pieces in a pocket with a little room to slide (about ±5 mm) and add or remove pieces. If that isn't enough, a reprinted case or a different bar is a small change.

## Lights, also tested in the first clock
1. ~~The gap from the lights to the skin that gives a smooth sweep.~~ Closed 2026-12-29: visible dots are fine.
2. Enough brightness through the skin in the chosen material and colour, without hot spots.
3. No light leaks towards the screen.
4. Touch still works over pads that have holes for the lights.
5. The lights draw nothing measurable when switched off.

## Two-way check
- The rocker shows how to move it, and its radius sets the feel of the rock (form teaches use).
- The flat top carries the touch pads; the 1 in rounding behind it marks where the touch area ends and where to push to rock.
- The lights sit under the pads, so the glow shows where to touch and which way to swipe.
- The folded ends taper the top and back while keeping the base and rocker full width for stability.

## Design checks
- Environmental: recycled PETG for prototypes; local hardwood later; standard 18650 cells, USB-C and screws keep it repairable.
- Procurability: steel flat bar and filament from local stores; LEDs and boards ship to BC.
- Obsolescence: addressable LEDs are multi-source; the memory LCD is single-vendor (weighed at the screen choice).
- IP: unchanged from the SRR (Mui Lab display-through-wood patent to check before any product; Vak needs a trademark search before sale).

## Next
Work towards the PDR (rest of stage 2): see [docs/PDR-plan.md](../PDR-plan.md). The first built clock runs the checks above.
