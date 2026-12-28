# Vak BOM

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

## First order: breadboard, staged (2026-12-26)
`A1-breadboard-order.csv` has every part with its BOM number (`pn`), shop, exact part, product page, price, stock check and a `stage` column. Staging is the coordinator's proposal for the owner's budget; the owner has not yet agreed it.

| Stage | What | CAD |
|---|---|---|
| 1 now | DigiKey: main board, motion sensor, amp, speaker, lights, tape, MOSFETs, resistors, level shifter, cables, breadboard gear (ships free, over CAD 100) | 146 |
| 2 by 15 Jan | Good Display: two screens with adapters, before Chinese New Year; ships from China, plus GST and a possible courier fee | 75 |
| 3 with clock 2's DigiKey order | Gauge, USB-C, holders, fuses, temperature sensor, charger, boost, two power switches (Adafruit 1400, back about 2 Feb), and the clock-keeping board (ELEC015, approved 26 Dec). About CAD 105, so it now ships free on its own too; still best with clock 2's boards | 105 |
| 4 later | Cells (the owner's own if they pass the checks), steel, screws and inserts | 57 |
| 5 optional, after the first Vak rings reliably | Bed presence sensor (Elevated Sensors, US shop; about CAD 76 before shipping and duties, price of the dual version to confirm) | 76 |

DigiKey import files (Quantity, Part Number, Customer Reference = product + BOM number for traceability): `digikey-stage1.csv`, `digikey-stage3.csv`.

Stage 1 runs from USB: the amp and lights use the main board's 5 V pin; the SN74AHCT125N lifts the LED data to 5 V. The charger heat test (risk 1) waits for stage 3. Headers on every board and wires on the loose LEDs need soldering.

## Both clocks (2026-12-26)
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
