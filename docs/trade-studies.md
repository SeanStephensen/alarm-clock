# Vak: PDR trade studies

Each study ends with a pick. Environmental, sourcing (Vernon, BC) and lifecycle rows per studio RULES section 10. Screen type stays a two-prototype choice made in person (R-31).

## 1. Touch through the case (R-44)
| | ESP32-S3 built-in touch pins | Touch chip (MPR121 / AT42QT) |
|---|---|---|
| Parts | None extra: three pads on GPIO touch pins | One more board, about CAD 3–10 |
| Through 2 mm PETG on battery | Works with large pads (about 26 x 18 mm); weaker with no earth ground | Similar; better auto-calibration |
| Sleep | Can wake the ESP32-S3 from light and deep sleep | Needs its own interrupt and power |
| Firmware | Built-in drivers; touch slider for swipes across the pads | Library per chip |
| Environment / sourcing / lifecycle | Nothing added / n/a / tied to the MCU | One more board / DigiKey.ca / MPR121 is not recommended for new designs |
**Pick: built-in touch pins.** Test on the breadboard on battery through a 2 mm printed sample first; fall back to an AT42QT board if it is unreliable.

## 2. Motion sensing for push, pull and rock (R-42, R-44)
| | LIS3DH accelerometer | Tilt switches | 6-axis IMU (LSM6DS3) |
|---|---|---|---|
| Upright vs 45° | Yes, from gravity | Yes | Yes |
| Push, pull, knock, swipe nudge | Yes: wake on motion, tap detection | No | Yes, and rotation speed |
| Sleep current | About 2 µA with wake on motion | 0 | About 10–20 µA |
| Cost | CAD 2–7 | CAD 1 | CAD 5–12 |
**Pick: LIS3DH.** Enough to tell the two rests apart and to wake on a push or knock; the gyro adds little for a clock that only rocks.

## 3. Case material
| | Recycled PETG (print) | PLA (print) | Hardwood (maple or birch, CNC) |
|---|---|---|---|
| Glow through the skin (R-36, R-36b) | Good in a light colour at 0.6–0.8 mm | Good | Good in light woods at 0.5–1 mm |
| Touch through it | Fine at 2 mm | Fine | Fine; humidity drift to check |
| Heat near the charger | Softens about 80 °C: fine | Softens about 55 °C: marginal in a closed case | Fine |
| Environment | Recycled feedstock; recyclable stream | Compostable only industrially | Renewable, local; finishing matters |
| Sourcing | Online filament; print service | Everywhere | Local hardwood suppliers; CNC shop |
**Pick: recycled PETG for the prototypes; hardwood later (R-77).**

## 4. Speaker and sound path (R-25: about 80 dB at 1 m)
The speaker faces back in a box about 13 mm deep, with a rear chamber in the 45° top back corner (about 6 cm³ more). Sound leaves through a grille of hexagon holes in the back face, above the USB-C port (owner, 2026-12-26): 53 holes, 2.6 mm across flats, 1.2 mm between them, 310 mm² open, about 25% of the speaker's face. Fine black cloth behind keeps dust out.
| | Back-firing 40 mm (planned) | Down-firing into the table | Side-firing |
|---|---|---|---|
| Loudness at the user | Wall reflection helps on a nightstand | Table coupling boosts bass; muffled at 45° | Blocked by the cells |
| Fits | Yes | Rocker leaves no room | No |
**Pick: back-firing, sealed box.** Measure on the breadboard with the printed box: if under 80 dB, add a passive radiator in the rear chamber or use a 3 W 45 mm driver.

## 5. Screen light (R-22): decided
Tunable white only (warm and cool LEDs on their own PWM channels, our own light guide). A full-colour screen light was compared on 2026-12-26: addressable RGBW LEDs would step visibly near zero, and a hybrid adds parts for little gain. Colour lives in the top lights and the back glow.
