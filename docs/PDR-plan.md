# Vak: plan to the PDR

Stage 2 continues after the concept review (approved 2026-12-25). The PDR closes stage 2: architecture chosen with trade studies, key parts selected, risks listed, rough CAD and block diagram, cost estimate (studio PROCESS.md). Lim comes first wherever the two compete for the owner's time.

## Work in order
| # | Work | Who | Needs the owner? |
|---|---|---|---|
| 1 | **Block diagram and parts**: off-the-shelf ESP32-S3 board, 2 A switching charger and fuel gauge for two parallel 18650 cells, load switch for the lights, audio amplifier and speaker for about 80 dB at 1 m, tunable-white front-light driver, 7 addressable LEDs, touch through the case, tilt and motion sensing, real-time clock, hidden reset and power-off (R-58). Each part with price, stock and a second source. | Claude | No |
| 2 | **Power budget**: sleep current, nightly sunrise, the glow, Wi-Fi syncs; confirms R-51 (3 weeks minimum, about a month expected). | Claude | No |
| 3 | **Packaging CAD with real parts**: boards, cells, speaker, both screens in one shared holder, steel pocket with room to slide; wall thickness and screws; mass and balance from real part weights. | Claude | No |
| 4 | **Trade studies** (each with environmental, sourcing and lifecycle rows): touch through the case (built-in touch pins vs a touch chip), motion sensing for push, pull and rock, case material (recycled PETG now, hardwood later), speaker and acoustic path. The screen stays a two-prototype choice made in person (R-31). | Claude | Only if a study turns up a real choice |
| 5 | **Firmware and software outline**: the one shared alarm system, calendar links (ICS, shared approach with Lim), the device web page, updates over Wi-Fi. | Claude | No |
| 6 | **Cost estimate and BOM** against CAD 130–200 per clock (bom/A1-revA.csv). | Claude | No |
| 7 | **Risk list** with the risk-reduction parts worth buying early. | Claude | No |
| 8 | **PDR review** (docs/reviews/PDR.md, a short deck): approve the architecture, the parts list and the cost; confirm the licence (studio #69). | Owner | Yes, one review |

## Done so far (2026-12-26)
Parts and block diagram (elec/ARCHITECTURE.md), power budget (docs/power-budget.md), packaging and balance (mech/pdr/), trade studies (docs/trade-studies.md), firmware outline (docs/firmware-outline.md), BOM and cost (bom/), risks (docs/risks.md). Left: the PDR review.

Nothing is ordered before the PDR. After it, stage 3 buys the parts and builds the first clock, which runs the checks listed in docs/reviews/CONCEPT.md.
