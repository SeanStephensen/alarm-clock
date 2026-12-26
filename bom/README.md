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
`A1-breadboard-order.csv`: the parts to prove the risky blocks on a breadboard before the case is printed. About **CAD 189** before shipping (DigiKey.ca 107, Good Display 34, AliExpress 24, Rotor Village 16, RobotShop.ca 8). Adafruit boards are used here for speed; the generic savings apply to later clocks. Shipping: Good Display ships from China (allow about CAD 15–25); check DigiKey.ca's free-shipping threshold. Not in this order: the separate RTC (dropped), steel, light-guide acrylic and the printed case, which come once the breadboard works (about CAD 50 more). Assumes the studio soldering iron and multimeter.

## First clock, real total (2026-12-26)
| | CAD |
|---|---|
| Parts that stay in the clock (breadboard order 159 + steel, light guide, case, screws 56) | 216 |
| Shipping | about 30–45 |
| **First clock** | **about 250** |
| Spares and reusable test gear (second charger and speaker, spare USB-C board, breadboard and wires) | 30 |
| **Cash out** | **about 280** |

Above the CAD 196 target because the first build uses Adafruit boards for speed (+20) and shipping was not in the target figure. Later clocks with generic boards and combined orders come back near 196.
