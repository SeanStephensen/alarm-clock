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

## First order: breadboard (PDR, 2026-12-26)
`A1-breadboard-order.csv`: the parts to prove the risky blocks on a breadboard before the case is printed. About **CAD 256** before shipping (DigiKey.ca 184, AliExpress 24, Rotor Village 32, RobotShop.ca 16), with two e-paper panels (one spare), and the cells and power switch doubled for a second clock to save shipping later. Screens come from DigiKey.ca (Adafruit 6381, a Good Display 4.2 in SSD1683 panel, same size and controller as the GDEY042T81), so nothing ships from China except the AliExpress parts. Fallbacks if the panel is out of stock: Good Display GDEY042T81 from buyepaper.com, or the Waveshare raw panel from RobotShop.ca (on demand). Adafruit boards are kept for this first build: consistent quality, so a fault points at the design. Not in this order: the separate RTC (dropped), steel, light-guide acrylic and the printed case, which come once the breadboard works (about CAD 50 more). Assumes the studio soldering iron and multimeter.

## First clock, real total (2026-12-26)
| | CAD |
|---|---|
| Parts that stay in the clock (breadboard order 168 + steel, light guide, case, screws 56) | 224 |
| Shipping (DigiKey free over its threshold; Rotor Village, RobotShop) | about 15–25 |
| **First clock** | **about 245** |
| Spares and reusable test gear (spare screen, second charger and speaker, spare USB-C board, breadboard and wires) | 64 |
| **Cash out** | **about 310** |

Above the CAD 196 target because the first build uses Adafruit boards (+20 to +30) and shipping was not in the target figure. Later clocks with generic boards and combined orders come back near 196.
