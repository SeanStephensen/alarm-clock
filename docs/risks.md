# Vak: risk list (PDR)

| # | Risk | Effect if it bites | Reduce it by | Early part to buy |
|---|---|---|---|---|
| 1 | 2 A charger board quality (BQ25895 from marketplace sellers) | Slow or hot charging | Breadboard two boards; fall back to BQ24074 at 1.5 A | 2 x BQ25895 boards |
| 2 | Speaker under 80 dB in the shallow back box | Too quiet as a kitchen backup | Measure with a printed box; passive radiator or 45 mm driver | 2 speaker models |
| 3 | Touch through 2 mm PETG on battery | Missed or false taps | Test pads through a printed sample; AT42QT fallback | Copper foil, printed sample |
| 4 | Even front light from our own light guide | Hot spots near the LEDs | Etched dot pattern, mixing zone under the border; test both screens | Acrylic offcuts, side LEDs |
| 5 | Memory LCD at 4.4 in on ESP32-S3 | Driver work; CAD 106 panel | Library check (LS044Q7DH01 is supported by common Sharp memory LCD drivers); buy after the e-paper works | Panel later |
| 6 | USB-C mid-mount board fit (7 mm) | Port misaligned with the back pocket | Print the back section first | 2 breakouts |
| 7 | Balance after real parts | Weak catch at 45° | Steel trimmed to the weighed parts (margins 1.8 mm or more today) | Steel offcuts |
| 8 | Cost of the memory LCD clock (about CAD 273) | Over the CAD 200 target | Accept for the one comparison clock, or build e-paper only | n/a |

## Test order (2026-12-29)
The speaker (2) is now tested first: a failure could change the outside shape. Risk 1 is smaller since the charger became an Adafruit BQ24074 at 1 to 1.5 A. Tests and their parts: `bom/README.md`.

## Added 2026-12-26: cells
- **No hardware protection for the bare cells.** The BQ24074 charger guards charging only. Breadboard: 3 A PTC fuse per cell, firmware cutoff below 3.3 V through the Pololu OFF pin. The clock needs a DW01-type protection circuit with a dual MOSFET on its wiring board (no in-stock board at DigiKey.ca). Close before CDR.
- **Bench cells with no current rating on the label (2026-12-29).** The owner's NOMA 2000 mAh cells are for watched bench tests only, on fuses, at 1 A charging. Checks and limits: `bom/README.md`.
- **Cell holder longer than the case bay.** Keystone 1043 is 77.1 mm long; the bay is 72 mm. The case uses printed contacts for bare 65 mm cells; protected cells (about 68-70 mm) will not fit. Check with the real contacts before CDR.
