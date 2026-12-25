# Concept review (draft, not approved)

Date: 2026-12-25. Result: **direction chosen by the owner, still changeable; review not approved yet.** The owner is happy with the shape and doesn't need a separate printed dummy (2026-12-25). The balance is only calculated, so the first printed case tests it, with adjustable ballast, before any electronics go in.

## Direction
| Area | Choice | Status |
|---|---|---|
| Motion | Stand and rock: firm upright rest plus a 45° rear rocker rest; push back, pull forward and rock are inputs (R-42, R-48, R-48a) | Owner's lean, 2026-12-23 |
| Size | 101 x 86 x 60 mm, set by the 4-inch-class screens and the rocker | Engineering, 2026-12-25 |
| Shape | **2A**: folded ends (one fold per end from the top front corner to the end of the base edge), top a true trapezoid with a 59 mm back edge; rocker one 60 mm radius curve; **1 in (25.4 mm) rounded top back edge** | Owner's lean, 2026-12-25 |
| Feel | Very subtle fillets (start 1.5 mm) on every other edge, to soften how it feels in the hand (R-63) | Owner, 2026-12-25 |
| Touch | **Three large pads in a row on the flat top** (10 to 28 mm back; centre 24 mm wide). One big button, a swipe across, or two or three buttons: what each does is set in software (R-41, R-44) | Owner, 2026-12-25 |
| Glow | **7 hidden lights** on a line 19 mm back, 13 mm apart, under the pads; **no dividers**, so they blend into one sweep. A wall separates them from the screen. Wood version: one long thinned strip with a clear backing (R-36) | Owner, 2026-12-25 |
| USB-C | Provisional: right end, high behind the fold. Owner asked why not the back; the options are being checked (back with charging upright, back with a right-angle cable, or the rounded edge): https://claude.ai/artifact/Xaborh58AiWJaGhqvUqDcN | **Open** |
| Screen | 4.2 in e-paper and 4.4 in memory LCD prototypes in one shared case (R-31) | Decided 2026-12-22 |
| Material | Recycled PETG for prototypes; local maple or birch later (R-77) | Lean |

Pages: [study](https://claude.ai/artifact/X8YNi7Y9tN7uvEKgGfS4Lj), [1A vs 2A](https://claude.ai/artifact/FYsD4RweLXo73Z6WHjL7gy), [rounding](https://claude.ai/artifact/Hu646VQJtgUru74nxwDa7W), [soft-edged 2A, port and dummy](https://claude.ai/artifact/8451x6uuKVCvZiEV54YMQ4), [pads and lights](https://claude.ai/artifact/4qJcNi3wK3gHMxH6CNDQtz). CAD: `mech/concept/`.

## Alternatives weighed
Block, slim and soft wireframes (105 x 87 x 70/52 mm); the smaller 101 x 86 x 60 mm case with four taper sizes, straight or folded ends (1A–3A, 1B–3B) and a plain block; ½ in or 1 in rounding; small pads in a row, large pads, or a triangle; 5 or 7 lights; crisp dots or blended.

## Option pricing (estimates, per clock, printed case)
- Base build (ESP32-S3 board, screen, cells, charger, speaker, sensors, printed case): about CAD 150–250 (benchmark.md), against the 130–200 target.
- 7 addressable LEDs plus a power switch: about CAD 3–6.
- Steel ballast (about 165 g of flat bar): about CAD 5–10.
- No separate hand dummy (owner, 2026-12-25). The dummy files stay in `mech/` as a fallback.

## What the first printed case must prove (before any electronics go in)
1. Both rests hold firmly (designed about 1.6 mm of lift each way) and the move between them feels controlled.
2. A tap on the top at the 45° rest nods it only a little, and it settles quickly.
3. A swipe across the top doesn't slide it (with rubber feet), and a knock doesn't tip it sideways.
4. The weight (about 460 g, with ballast standing in for the parts) and the soft edges feel right in the hand (R-63).
5. The pads are easy to find and reach in both rests, including half asleep.
6. The USB-C cable works in its final position (being settled with the owner), and the case, not the socket, takes any load if the clock is rocked with a cable in.
7. The size and the 1 in rounding look right on a bedside table and a desk.

**Adjustable ballast:** the first case holds the steel as stacked flat-bar pieces in a slotted pocket, so pieces can be added or removed and the stack can be slid about ±5 mm forward or back. A small balance error then means moving steel, not reprinting.

## Lights, also tested in the first case (or on a small strip cut from it)
1. The gap from the lights to the skin that gives a smooth sweep (estimate 6 to 13 mm).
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
The owner approves the concept, together with the USB-C position (asked 2026-12-25). Then PDR. The first printed case comes after that, and runs the checks above.
