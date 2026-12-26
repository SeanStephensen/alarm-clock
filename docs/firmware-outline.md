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

## Long-term plans (proposals, 2026-12-26, not decided)
Raised so these choices don't surprise the owner later. Each still needs the owner's yes.

**Firmware updates (R-06)**
- Over home Wi-Fi, started from the settings page. The page fetches the release file from the repo's releases and sends it to each clock.
- Flash (16 MB, R-52): two app slots of about 3 MB each, a settings partition and a sounds partition (about 8 MB, R-26). An update never touches settings or sounds. A new version that doesn't confirm itself after starting rolls back to the old slot.
- An update waits if an alarm is due within about 2 hours or the battery is below about 30 % and not charging.
- USB-C fallback: flash from a Chrome or Edge web page (no .exe). This only works through the back port if its D+ and D− are wired to the ESP32-S3's own USB pins. Check this on the breadboard. Otherwise the fallback means opening the case.
- Mixed versions: each clock reports its firmware version and a features list. The settings page hides or flags anything an older clock can't do. The format of synced alarm data carries a version number. A clock that gets a format newer than it understands keeps ringing from its last good copy (as R-03) and asks for an update.
- Release files are signed, and a clock only accepts files signed with the studio's key.

**Other topics to plan for**
1. **First Wi-Fi setup:** a new clock opens its own setup network, and the phone joins it to enter the home Wi-Fi. If the router or password changes, the clocks keep ringing from their last sync (R-03) and reopen the setup network after a while.
2. **Time:** NTP when online. Time zone and daylight saving rules are stored on the clock, so the change happens even with Wi-Fi down. The RTC board (ELEC015) keeps time while the cells are out (R-07). Without it, a battery swap loses the time until Wi-Fi returns.
3. **Backup and swap:** each clock's settings can be exported as a plain file. Every clock also keeps a copy of the shared alarm data, so a replacement clock can take over a room by name.
4. **Who can change things, and security:** one settings password per home to start, no accounts (R-74). Changes are only accepted from the home network. Signed updates as above.
5. **Low battery:** warning on the screen and in the app at about 20 %. Below about 10 % the lights and sunrise turn off first, and the alarm sound is kept to the end. A clock that is about to go dark says so on its last screen.
6. **Away from home:** with no cloud (R-74), the app only reaches the clocks on the home network. Options for later: a VPN into the home network, or an optional relay that the owner hosts. Alarm changes made while away wait until the owner is home.
