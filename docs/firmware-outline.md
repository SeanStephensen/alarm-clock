# Vak: firmware and software outline

## Pieces
| Piece | Runs on | What it does |
|---|---|---|
| Clock firmware | Each clock (ESP32-S3, Arduino-ESP32 or ESP-IDF) | Screen, lights, sound, touch, motion, power; rings alarms on its own from its last sync (R-03) |
| Alarm system | Shared by all clocks: one clock acts as leader, or a small home server later | Holds alarm events, reads calendars, sends each clock its part of each alarm |
| Settings web page | Served by each clock (R-05) | Alarms, calendars, sounds, lights, screen layouts, input mapping; no app, no .exe |
| Calendar reader | Alarm system | ICS links (Outlook, iCloud shared); same approach as Lim (shared lesson) |

## Clock firmware blocks
- **Inputs**: three touch pads (tap, double, hold, swipe across), rest position (upright, 45°), push, pull, rock, knock. Every input maps to any action in software, per clock (R-41).
- **Outputs**: screen layouts as data (changeable after the build), 7 top lights, 2 back glow LEDs, tunable white front light (sunrise curves), sounds from flash (Opus or MP3). The amplifier's output is capped in software at the speaker's 2 W rating (MAX98357A at 5 V can give about 3 W into 4 ohm).
- **Power**: deep sleep between screen updates; 5 V boost and lights rail off when dark; battery level from the gauge (R-57); watchdog plus the hidden hardware power-off (R-58).
- **Network**: Wi-Fi sync on a schedule; mDNS name per clock; clocks talk over the LAN; updates over Wi-Fi with two app slots so a bad update rolls back.
- **Time**: NTP when online; ESP32-S3 clock (or the RTC board) when not.

## Data
- Each clock keeps its own ID and settings (R-01).
- Alarm events live in the alarm system; each clock stores the next few days locally so it rings with Wi-Fi down.
- Sounds: about 8 MB of flash after two update slots (R-26).

## Order of work (stage 3)
1. Breadboard bring-up: screen, touch, accelerometer, lights, sound, charger.
2. Alarm ringing from a local list, sunrise curve, input mapping.
3. Settings web page.
4. Calendar reading and multi-clock sync.
