# Vak: firmware and software outline

## Pieces
| Piece | Runs on | What it does |
|---|---|---|
| Clock firmware | Each clock (ESP32-S3, Arduino-ESP32 or ESP-IDF) | Screen, lights, sound, touch, motion, power; rings alarms on its own from its last sync (R-03) |
| Alarm system | Shared by all clocks: one clock acts as leader, or a small home server later | Holds alarm events, reads calendars, sends each clock its part of each alarm |
| iPhone app | Owner's phone (R-05, decided 2026-12-26) | Alarms, calendars, sounds, lights, screen layouts, input mapping, pairing; no account, no .exe |
| Basic setup page (proposal) | Served by each clock | Wi-Fi, pairing and alarms in any browser, so a clock works without the app |
| Calendar reader | Alarm system | ICS links (Outlook, iCloud shared); same approach as Lim (shared lesson) |

## Clock firmware blocks
- **Inputs**: three touch pads (tap, double, hold, swipe across), rest position (upright, 45°), push, pull, rock, knock. Every input maps to any action in software, per clock (R-41).
- **Outputs**: screen layouts as data (changeable after the build), 7 top lights, 2 back glow LEDs, tunable white front light (sunrise curves), sounds from flash (Opus or MP3). The amplifier's output is capped in software at the speaker's 2 W rating (MAX98357A at 5 V can give about 3 W into 4 ohm).
- **Power**: deep sleep between screen updates; 5 V boost and lights rail off when dark; battery level from the gauge (R-57); watchdog plus the hidden hardware power-off (R-58).
- **Network**: Wi-Fi sync on a schedule, every 30 minutes on battery, no instant response (owner, 2026-12-30); more often when plugged in (proposal); mDNS name per clock; clocks talk over the LAN; updates over Wi-Fi with two app slots so a bad update rolls back.
- **Time**: NTP when online; ESP32-S3 clock (or the RTC board) when not.

## Stopping by changing position (R-42)
*Decided 2026-12-29: any change from one rest to the other stops the alarm, from either one. The rest of this section is a proposal.* The rule is written and tested in `software/app/src/moves.ts`, and the firmware should follow the same tests. Principle: when unsure, keep ringing.

The clock notes the first rest it is settled in once the sound begins. Settling in the other rest stops the sound. Settled means within 15° of a rest and still (3° or less) for 1 second. All these numbers are first guesses, to be measured on the breadboard.

| Case | What the clock does |
|---|---|
| Bumped, or moved and put back as it was | Keeps ringing |
| Already being moved when the sound begins | That move doesn't count. The next one does |
| Moved during a snooze | Ignored. The position is noted fresh when it rings again |
| Picked up and carried | Keeps ringing in the hand. The position it is put down in decides |
| On its face, back or side, or on the floor | Not a rest, so it keeps ringing (face-down stays its own optional input, R-47) |
| Moved before the alarm | Does nothing, so bedtime handling can't switch off the morning. Early turn-off (R-02) needs its own input |
| Several sounds on one clock | One change stops them all, on that clock only (R-02) |
| Sloped or soft surface | Counts as the nearer rest, within 15° |
| Set to "rock to stop" but standing upright | Pushing it back counts too, because it can only rock while leaning. A swing under 8° is a bump |
| Position sensor fails | A long hold on the top always stops the sound, whatever the setting. The hidden power button (R-58) is the last resort |

A push back can take a few seconds to settle. While it moves, the sound could drop to quiet for up to 5 seconds, and return if it settles where it began.

## External sensors (R-79, option)
- The alarm system's leader clock can listen to an ESPHome device on the home network (for example the Bed Presence sensor) through ESPHome's local API, with no cloud. Each group pairs its own sensors, like its clocks (R-78).
- In the app a sensor shows up as a condition a stone can use, for example "if back in bed within 20 minutes of stopping, ring the kitchen clock". Behaviour is set in software. First version in the app: one stone type of its own, the Tide stone (`software/README.md`), so the other stones stay simple.
- If the sensor is offline, alarms ring as set and the condition is skipped. A sensor can never stop an alarm.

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

**Firmware updates (R-06)**. *Decided 2026-12-26: over Wi-Fi from the app, a failed update rolls back by itself, never near an alarm, USB-C as fallback. The details below are still proposals.*
- Over home Wi-Fi, started from the settings page. The page fetches the release file from the repo's releases and sends it to each clock.
- Flash (16 MB, R-52): two app slots of about 3 MB each, a settings partition and a sounds partition (about 8 MB, R-26). An update never touches settings or sounds. A new version that doesn't confirm itself after starting rolls back to the old slot.
- An update waits if an alarm is due within about 2 hours or the battery is below about 30 % and not charging.
- USB-C fallback: flash from a Chrome or Edge web page (no .exe). This only works through the back port if its D+ and D− are wired to the ESP32-S3's own USB pins. Check this on the breadboard. Otherwise the fallback means opening the case.
- Mixed versions: each clock reports its firmware version and a features list. The settings page hides or flags anything an older clock can't do. The format of synced alarm data carries a version number. A clock that gets a format newer than it understands keeps ringing from its last good copy (as R-03) and asks for an update.
- Release files are signed, and a clock only accepts files signed with the studio's key.

**Serial number** (*decided 2026-12-26*): each clock has a unique serial in firmware, shown on a settings page and in the app. A hand-made hexagon sticker on the base carries it too (`docs/decisions.md`, 2026-12-26).

**Other topics to plan for** (Wi-Fi outage details parked by the owner, 2026-12-26; R-03 already covers ringing from the last sync)
1. **First Wi-Fi setup:** a new clock opens its own setup network, and the phone joins it to enter the home Wi-Fi. If the router or password changes, the clocks keep ringing from their last sync (R-03) and reopen the setup network after a while.
2. **Time:** NTP when online. Time zone and daylight saving rules are stored on the clock, so the change happens even with Wi-Fi down. The RTC board (ELEC015) keeps time while the cells are out (R-07). Without it, a battery swap loses the time until Wi-Fi returns.
3. **Backup and swap:** each clock's settings can be exported as a plain file. Every clock also keeps a copy of the shared alarm data, so a replacement clock can take over a room by name.
4. **Who can change things, and security:** pairing is decided (R-78); how it works is a proposal. A new or reset clock shows a short code on its screen, and you type it into the app, so you have to be at the clock to pair it. The app and the clock then share a group key, kept on the phone and in each clock, with no cloud (R-74). Each group has its own alarm system leader (Pieces above). Messages without the key are ignored, so a second group on the same Wi-Fi can't see or stop your alarms. A factory reset removes the pairing. This replaces the one-password-per-home idea. Changes are only accepted from the home network. Signed updates as above. Shared clock (decided 2026-12-26, later, not v1): design v1 so one clock can hold more than one group key, and every alarm stored on a clock records which group it came from. Each group's alarms stay separate on it, and a stop only reaches its own group's alarm. What happens when two groups' alarms overlap is open.
5. **Low battery:** warning on the screen and in the app at about 20 %. Below about 10 % the lights and sunrise turn off first, and the alarm sound is kept to the end. A clock that is about to go dark says so on its last screen.
6. **Away from home:** with no cloud (R-74), the app only reaches the clocks on the home network. Options for later: a VPN into the home network, or an optional relay that the owner hosts. Alarm changes made while away wait until the owner is home.
7. **First-time setup:** from opening the box to the first alarm. Setup network, naming the room, joining the alarm system, a first test sound.
8. **Factory reset:** a long hold on the hidden button (R-58) plus a touch-pad combination, so it can't happen by accident. Wipes Wi-Fi and settings but keeps the sounds and the firmware.
9. **Fault reporting:** the clock shows a short code on its screen and in the app (sensor missing, battery fault, sync failed), and keeps a small log the owner can download.
10. **Repair and recycling:** screws, not glue. Standard cells (R-71). The copper or steel weight comes out whole. A one-page guide to taking it apart, with each material marked.
11. **Certification, only if Vak is ever sold:** radio (ISED in Canada, FCC in the US; a pre-certified ESP32-S3 module helps), battery transport (UN 38.3 for the cells), and electrical safety. Not needed for personal clocks.
