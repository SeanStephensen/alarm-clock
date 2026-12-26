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

## First order: breadboard (checked 2026-12-26)
`A1-breadboard-order.csv`: exact parts with product pages, and a `checked` column. Everything that would otherwise pay shipping twice is in this order (owner, 2026-12-26). About **CAD 390** with shipping: DigiKey.ca 220 (free shipping at CAD 100 or more, CAD 15 below), Good Display 75 (two GDEY042T81 panels with adapters, shipping), Rotor Village 44, RobotShop.ca 26, Metal Supermarkets Kelowna 15, small parts 10.

Notes: the Good Display page address says "t91" but the product is GDEY042T81; choose "EPD with adapter board". The IRLB3813PBF is rated at a 4.5 V gate; with a 2.35 V worst-case threshold it fully carries the sub-amp LED currents at the ESP32's 3.3 V (use 100 ohm gate and 10 k pull-down resistors). Copper tape is the 5 m roll (3483): the 15 m roll is not stocked. The Keystone 1043 has PC pins: solder short wires to them. Speaker: Same Sky CMS-40504N-L152A (40 mm, 5.0 mm deep, 4 ohm 2 W, about 80 dB at 1 m at 1 W and 83 at 2 W; to be measured, R-25); the firmware caps the amp at 2 W. Lights: Adafruit 2659 SK6812 3535 RGB for the top lights (7 x 3.5 mm fits the 32 mm space; 5050s would not) and Adafruit 2758 SK6812 RGBW neutral white for the back glow, both clocks. Temperature: Adafruit 5665 SHT45 for clock 1. Charger: Adafruit 4755 (BQ24074, linear, 1 A default, 1.5 A by jumper) with an Adafruit 4654 5 V boost, from DigiKey, instead of the AliExpress BQ25895 (2 A, switching). Cell protection: the cells are bare (no protection board) and the BQ24074 does not stop over-discharge, so the breadboard uses a 3 A PTC fuse in series with each cell (short and over-current) and the firmware switches everything off through the Pololu OFF pin below 3.3 V (gauge reading). That depends on the firmware, so the clock itself needs a hardware protection circuit (DW01-type with dual MOSFET) on its wiring board: see risks. Owner chose the charger on 2026-12-26 (1.5 A, about 5 h, runs warm); 2 A stays the target for the final design. No AliExpress parts remain.

DigiKey bulk add (quantity, DigiKey part number):
```
1,1528-6399-ND
1,1528-5580-ND
1,1528-1516-ND
1,1528-1696-ND
2,1528-2873-ND
2,36-1043-ND
3,1528-4210-ND
1,1528-1967-ND
1,1528-1964-ND
3,IRLB3813PBF-ND
1,1528-239-ND
1,1528-3483-ND
1,2223-CMS-40504N-L152A-ND
2,1528-2659-ND
1,1528-1709-ND
1,1528-5665-ND
1,1528-4755-ND
1,1528-4654-ND
2,RXEF300HF-ND
```

Steel: Metal Supermarkets Kelowna, hot-rolled mild steel flat bar 1/4 x 1 in, cut to 2 pieces 88 mm and 6 pieces 30 mm (floor plate and three-piece block for each clock).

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
