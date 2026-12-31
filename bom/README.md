# Vak BOM

**On hold (owner, 2026-12-31):** nothing is ordered until the owner says he's ready, not before February 2027, and the printed rocker shape is tested first (2026-12-29). No order dates are set. Recheck all stock and prices below at that point; the last check: DigiKey.ca sold out of the main board by 2026-12-31 (1 due 1 March).

`A1-revA.csv`: one clock, first build. Prices are CAD estimates, landed in Vernon, December 2026; the breadboard order confirms them.

## Totals
| Clock | As listed | With the savings below |
|---|---|---|
| E-paper clock (screen A) | about CAD 225 | **about CAD 196** |
| Memory LCD clock (screen B) | about CAD 302 | about CAD 273 |
| The planned pair (one of each, R-31) | about CAD 527 | about CAD 469 |

The target is CAD 130–200 per clock. The e-paper clock meets it with the savings; the memory LCD clock does not, because the Sharp 4.4 in panel alone is about CAD 106 (no cheaper source at this size).

## Savings (no change to what the clock can do)
| Change | Saves |
|---|---|
| Generic boards instead of Adafruit for the gauge, accelerometer, temperature sensor and amplifier | about CAD 20 |
| Drop the separate RTC board: the cells keep the ESP32-S3's own clock running, and NTP corrects it | about CAD 9 |
| Friend prints the case instead of a print service | about CAD 15–25 |

## Not counted
Tools, the breadboard spares bought for risk reduction (second charger board, spare speaker), and shipping where an order falls under a free-shipping threshold.

## Order list, sorted by test (2026-12-29)
Before the CDR only parts for a named test are ordered, riskiest test first (owner, 2026-12-28; studio PROCESS.md, "Rules"). `A1-breadboard-order.csv` has every part with the test it is for, its BOM number (`pn`), shop, exact part, product page, price and stock check. **Nothing is ordered until the owner approves it.** Stock is checked again on the day of the order.

| Order | What | CAD |
|---|---|---|
| 1 First test order | DigiKey (ships free, over CAD 100). Import file: `digikey-test-order-1.csv` | 136 |
| | Main board FeatherS3[D] from its maker, Unexpected Maker in Australia: USD 23.00, 99 in stock on 31 December. Postage not quoted. Backup: Jameco, 375 due 13 January, USD 40.75 | about 32, plus postage |
| | One screen from Good Display; 25 plus about 25 shipping, and GST and a possible courier fee on top | 50 |
| | Two cells: the owner's NOMA cells | 0 |
| 2 Second test order | Battery protection board (ABRA, price to confirm), clear front and six light filaments, slim USB-C socket, prototype board, power button, power switch (back about 2 February). Mostly under DigiKey's free-shipping limit, so it carries shipping | about 46, plus the protection board and shipping |
| 3 After the CDR | Battery contacts, screws, temperature sensor, clock-keeping board, lights cut-off, steel, inserts, foam, grille cloth, wiring; screen, cells and lights for clock 2 | about 147, before clock 2's boards |
| 5 Optional | Bed presence sensor | 76 |

| Test, riskiest first | Why it could change the design | Also needs |
|---|---|---|
| 1 Speaker reaches about 80 dB at 1 m | A bigger speaker box could change the outside shape | Printed speaker box |
| 2 Battery: charging heat and speed, full sound and light from the cells | A hotter or weaker supply means other boards or more room | Two cells |
| 3 Touch through 2 mm of plastic, on battery | Thinner top, or a separate touch chip | Printed sample |
| 4 Screen: even front light, real size in the frame | Changes the front of the case and the light guide | Light guide and side lights from the second order |
| 5 Top lights read as hexagons, back glow washes the wall | Hexagon size and skin thickness, or no mask for soft dots | Printed hexagon test (`mech/print`, about 8 g) |
| 6 Rests: tilt, push, pull and rock told apart | Firmware, or where the sensor sits | None |

- The speaker comes ahead of the charger, which was risk 1 at the PDR. That risk was about a marketplace 2 A board; the charger is now the Adafruit BQ24074.
- The first screen can be fitted and driven as soon as it arrives, but its light test waits for the guide and side lights. It goes in the first order only because of the delivery time.
- Dropped: Adafruit 4090 (USB-C). The charger has its own USB-C port for the bench, and the 4090 doesn't fit the clock.
- **Bench cells (label read 2026-12-29):** NOMA 052-5913-4 solar-light cells, Li-ion 18650, 3.7 V, 2000 mAh. The label gives no maximum current and no mention of protection, so treat them as unprotected. They are for bench tests only; the finished clock gets better cells (Samsung 30Q or similar).
  - Before use: take two from the pack, not the loose one. They must read within 0.05 V of each other and at least 2.5 V each; recycle any that read lower. About 65 mm long means a plain cell; 68 to 70 mm usually means built-in protection.
  - The pack is dated 18/02/25, most likely February 2025: the owner bought it in 2026 (answered 2026-12-29). Age is no longer a reason to replace them; the owner checked the voltages on 2026-12-29 ("Voltages are fine"; no readings given), so no new cells are needed for the bench tests. Length not measured. Check the voltages again on the day they are connected in parallel.
  - Leave the charger at its 1 A setting with these (0.5 A per cell), not the 1.5 A jumper. The clock's peak of about 2.2 A is about 1.1 A per cell; stop if a cell gets warm.
  - Heat at 1.5 A, charge time and running time must be measured again with the final cells.
- Bench safety: the bare cells have a fuse each but no protection board. Charge them only while someone is watching, on a surface that can't burn.
- The breadboard first runs from USB: the amp and lights use the main board's 5 V pin, and the SN74AHCT125N lifts the LED data to 5 V. Headers on every board and wires on the loose LEDs need soldering.
- The import file for the parts after the CDR is made at the CDR, so it can't be ordered by mistake.

## Both clocks (2026-12-26)
Written before the test-parts-only rule. The totals still hold roughly, but the order of buying is the table above.

| Order | CAD |
|---|---|
| Today (everything that would ship twice) | about 387 |
| Clock 1 case and light guide (after the fit check) | about 43 |
| Clock 2: DigiKey boards, charger and speaker about 148 (ships free), case and light guide 43, small parts 10 | about 202 |
| **Both clocks** | **about 632** (clock 1 about 313, clock 2 about 303, breadboard gear 15) |

Clock 2's main board and other DigiKey boards wait until clock 1 works: they are the parts most likely to change, and that order is over CAD 100 so it ships free. Its case and light guide wait for clock 1's fit check.

## First clock, real total (2026-12-26)
| | CAD |
|---|---|
| Parts that stay in the clock (breadboard order 168 + steel, light guide, case, screws 56) | 224 |
| Shipping (DigiKey free over its threshold; Rotor Village, RobotShop) | about 15–25 |
| **First clock** | **about 245** |
| Spares and reusable test gear (spare screen, second charger and speaker, spare USB-C board, breadboard and wires) | 64 |
| **Cash out** | **about 310** |

Above the CAD 196 target because the first build uses Adafruit boards (+20 to +30) and shipping was not in the target figure. Later clocks with generic boards and combined orders come back near 196.
