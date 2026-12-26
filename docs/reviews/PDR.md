# Preliminary design review: approved

Date: 2026-12-26. Result: **approved by the owner, 2026-12-26**, option "Approve, e-paper first": buy the breadboard parts now and build one e-paper clock first. Owner, same day: "Yea 1 e paper to start. If build goes well we'll do a 2nd unit"; which screen the second unit gets is still open (R-31). Deck: [Vak PDR](https://docs.google.com/presentation/d/1zjAwlRGjW3gOyZ-mUwT4Vl4gFHpw2ckOF3-VfRcoZ9Q).

## Approved
| Area | Result | Where |
|---|---|---|
| Shape | 101 x 86 x 53.6 mm; 45° top back slope; 20 mm flat at 45°; soft 1.5 mm edges; about 545 g with the steel enclosed | `mech/concept/vak.py`, `mech/pdr/` |
| Balance | Upright lift 2.26 mm; 45° catch 1.81 mm; 1.8 mm margin before toppling back; pad presses can't tip it upright | `mech/pdr/balance_check.py` |
| Architecture | Off-the-shelf boards: FeatherS3 (ESP32-S3), BQ25895 2 A charger, 2 x 18650, gauge, LIS3DH, touch pins, 7 top lights and 2 back glow LEDs (RGB/RGBW), white-only tunable front light, MAX98357A and 40 mm speaker | `elec/ARCHITECTURE.md` |
| Power | About 9 weeks a charge, about 7 with a daily sunrise glow | `docs/power-budget.md` |
| Trade studies | Built-in touch pins; LIS3DH; recycled PETG then hardwood; back-firing sealed speaker; screen light white only | `docs/trade-studies.md` |
| Software | One alarm system, ICS calendars, settings page served by each clock, updates over Wi-Fi | `docs/firmware-outline.md` |
| Cost | E-paper clock about CAD 196 (generic boards, no separate RTC); memory LCD clock about CAD 273 | `bom/` |
| Risks | Charger board, speaker loudness, touch on battery, front light evenness, memory LCD driver, USB-C fit, balance | `docs/risks.md` |

## Design checks
- **Environment**: recycled PETG prototypes, hardwood later; standard swappable 18650 cells; no custom PCB; steel is recyclable and fitted with screws, not glue.
- **Procurability (Vernon, BC)**: DigiKey.ca, Rotor Village, RobotShop.ca, local metal supplier; charger and LED parts from AliExpress with Adafruit fallbacks.
- **Obsolescence**: light for personal v1; MPR121 avoided (not for new designs); the Sharp 4.4 in panel has no second source.
- **IP**: "Vak" needs a trademark agent's search before any sale (studio brand/BRAND.md); stand-and-rock and through-skin glow use no known protected design; "TrackPoint"-style names not used.

## Next (stage 3)
Buy the breadboard parts for the e-paper clock and the risk-reduction spares (second charger board, two speakers), bring up the breadboard, then print the case. Licence (studio #69) is confirmed on its own card.
