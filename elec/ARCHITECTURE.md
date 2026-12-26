# Vak: electronics architecture (draft for the PDR)

Status: first draft, 2026-12-25. Off-the-shelf boards only for personal v1 (R-52), wired inside a printed case. Prices are rough USD estimates per clock at quantity 1, to be checked line by line when the BOM (bom/A1-revA.csv) is made. Nothing is ordered before the PDR.

## Block diagram

```mermaid
flowchart LR
  USB[USB-C socket, back, recessed] --> CHG[2 A switching charger with power path]
  CHG <--> BAT[2 x 18650 in parallel]
  BAT --> FG[Fuel gauge]
  CHG --> SYS[System rail 3.5-4.2 V]
  SYS --> LDO[3.3 V on the MCU board]
  SYS --> BOOST[5 V boost]
  BOOST --> SW1[Load switch] --> LEDS[7 addressable lights] --> BG[2 back glow LEDs]
  BOOST --> FL[Front-light driver, warm + cool, high-frequency PWM]
  FL --> SCR[Screen front light]
  LDO --> MCU[ESP32-S3 board, 16 MB flash, 8 MB PSRAM]
  MCU -- SPI --> SCR2[Screen: 4.2 in e-paper or 4.4 in memory LCD]
  MCU -- I2S --> AMP[Class-D amplifier] --> SPK[Speaker, exits through the base]
  MCU -- I2C --> FG
  MCU -- I2C --> IMU[Accelerometer: push, pull, rock, knock]
  MCU -- I2C --> RTC[RTC with backup]
  MCU -- I2C --> ENV[Temperature and humidity]
  PADS[3 touch pads inside the top] --> MCU
  RST[Hidden reset pinhole, back] --> MCU
  OFF[Hidden power-off, cuts the system rail] --> CHG
```

## Parts (first pick, second source)
| Block | First pick | Second source | About USD | Notes |
|---|---|---|---|---|
| MCU board | Unexpected Maker FeatherS3[D] (Adafruit 6399; the original 5399 is obsolete) (16 MB flash, 8 MB PSRAM, designed for low deep-sleep current) | Espressif ESP32-S3-DevKitC-1-N16R8 (same memory, but its regulator and power LED idle at mA: fine for the breadboard, not for battery life) | 15–25 | Both meet R-52. Pre-certified module either way. Touch pins GPIO 1–14 on both. See docs/power-budget.md. |
| Charger | TI BQ25895 board: 2 A+ switching charge, power path, 5 V boost built in, I2C | Adafruit BQ24074 board (power path, but linear, 1.5 A max) | 5–15 | **Risk 1**, see below. |
| Fuel gauge | MAX17048 board (Adafruit 5580) | LC709203F board | 6 | Battery level for R-57. |
| Cells | 2 x 18650, about 3,000 mAh each, from one batch, in a holder | Any brand-name 18650 | 10–15 | Swappable by hand (R-71). |
| Lights | 7 x SK6812 mini (or 2020 size) on a short strip | WS2812B-2020 | 3 | Need 3.7 V or more: run from 5 V. |
| Back glow | 2 x SK6812 RGBW 5050 on 10 mm boards, one each side of the speaker, facing back through a 0.8 mm skin; chained after the 7 lights | WS2812B 5050 (RGB only, no warm white) | 2–4 | Washes the wall behind the clock (R-36b). Warm white channel for the sunrise. Same load switch, so no idle draw. |
| Load switch | TPS22918 or a small P-MOSFET board | Any logic-level P-MOSFET | 1–2 | Lights draw about 7 mA dark without it. |
| Front-light driver | Two PWM channels at 20 kHz+ through logic-level MOSFETs, warm and cool LED strings | Constant-current driver board per channel | 3–8 | Flicker-free dimming to near zero (R-22). Depends on the screen trade study. |
| Amplifier | MAX98357A I2S board (Adafruit 3006) | NS4168 / MAX98360 boards | 6 | 3 W class D. |
| Speaker | Same Sky CMS-40504N-L152A, 40 mm, 5.0 mm deep, 4 ohm 2 W, about 80 dB at 1 m at 1 W (83 at 2 W), sealed back box; amp capped at 2 W | Any 36–45 mm 4 or 8 ohm driver no deeper than 10 mm | 5–10 | 80 dB at 1 m to be measured (R-25). |
| Accelerometer | LIS3DH board (Adafruit 2809) | LIS2DH12 / BMA400 | 5 | Wake on motion; tells rock from knock. |
| RTC | PCF8523 or DS3231 board with coin cell | ESP32 internal RTC plus NTP | 5–14 | Keeps time through a dead battery. |
| Temp/humidity | SHT40 board | SHT31 | 6 | Vent on the back, away from heat. |
| Screen A | Good Display GDEY042T81-FL02, 4.2 in e-paper with front light | Bare panel plus own light guide | 40–80 | Front-light colour to confirm in the trade study. |
| Screen B | Sharp LS044Q7DH01 memory LCD, own light guide with warm and cool LEDs | Azumo bonded module (single white, fails R-22) | 40–60 bare | Both screens fit one shared holder (R-31). |
| USB-C socket | Through-hole-shell USB-C breakout, screwed to the case behind the back pocket | Any USB-C power breakout with mounting holes | 3 | Case wall takes side loads. |

Rough electronics total: about USD 120–200 per clock with one screen, before the case, steel and wiring. The CAD 130–200 target is under pressure: the cost estimate step checks it properly.

## Power
- One system rail from the charger's power path, so the clock runs normally while charging (R-50).
- The 5 V boost and the lights' load switch are off whenever nothing is lit; ESP32-S3 sleeps between screen updates.
- Power budget: docs/power-budget.md (about 9 weeks with a daily sunrise; R-51 asks for 3).

## Risks found so far
1. **2 A switching charger off the shelf.** The well-known maker boards (Adafruit BQ24074, MicroLipo) are linear and top out at 1–1.5 A. BQ25895 boards are cheap but come mostly from marketplace sellers of varying quality; TI's own evaluation board costs far more. Plan: breadboard a BQ25895 board early; fall back to the BQ24074 at 1.5 A (about 5 h) if it disappoints, and check its heat in the closed case.
2. **Touch on battery** (no earth ground) is weaker: test the three large pads early on the breadboard.
3. **Front light**: tunable warm-to-cool may need our own light guide for either screen.
4. **Memory LCD driver** for ESP32-S3 at 4.4 in: library support to confirm.
