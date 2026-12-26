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
`A1-breadboard-order.csv`: exact parts, links and a `checked` column (prices and stock read on 2026-12-26 where it says yes; the rest to check in the cart). About **CAD 306** with Good Display shipping and the steel: DigiKey.ca 128, Good Display 83 (two panels, adapter, shipping), AliExpress 32, Rotor Village 32, RobotShop.ca 16, steel 15.

Changes from the PDR list after checking stock: FeatherS3 is now the [D] version (Adafruit 6399; 5399 is obsolete), CAD 47. The Adafruit 6381 panel and 4224 adapter are out of stock at DigiKey until March, so both screens and the adapter come from Good Display. The SHT40 board is out of stock until March and is not a risk item: it waits for the next order. Cells use two single holders wired in parallel (2-cell holders are wired in series). The speaker must be no deeper than about 10 mm to fit the 13 mm box, which rules out the usual 20 mm deep 40 mm drivers.

DigiKey bulk add (part numbers known): 1528-5580-ND x1, 1528-1696-ND x1, 1528-2873-ND x2, 1528-4210-ND x3. Search the rest by manufacturer number: Adafruit 6399, 2809, 1957, 1954, 239, 1128; Keystone 1043 x2; Infineon IRLB3813PBF x2.

Steel: one mild steel flat bar 1/4 x 1 in (6.35 x 25.4 mm), 12 in or 36 in, from a hardware store. Floor plate 88 mm long (about 111 g); block = three 30 mm pieces stacked (about 114 g). About 180 mm per clock.

## First clock, real total (2026-12-26)
| | CAD |
|---|---|
| Parts that stay in the clock (breadboard order 168 + steel, light guide, case, screws 56) | 224 |
| Shipping (DigiKey free over its threshold; Rotor Village, RobotShop) | about 15–25 |
| **First clock** | **about 245** |
| Spares and reusable test gear (spare screen, second charger and speaker, spare USB-C board, breadboard and wires) | 64 |
| **Cash out** | **about 310** |

Above the CAD 196 target because the first build uses Adafruit boards (+20 to +30) and shipping was not in the target figure. Later clocks with generic boards and combined orders come back near 196.
