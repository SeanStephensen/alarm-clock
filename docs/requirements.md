# Alarm clock: requirements (brainstorm, draft 1)

Stage 1 (Brief). Draft 2, 2026-12-19: an open brainstorm, guided by user stories, nothing off the table. Priorities: **M** must, **S** should, **N** could (nice to have).
Items marked *decided* are already in `decisions.md`. Everything else is a proposal for the owner to move up, down or out.
How the clock behaves (sounds, light curves, timings, order, screen layouts) is user-configurable software and is not set here; requirements cover what the hardware and software must be able to do.

## User stories
Every requirement traces to at least one story (the Story column). A story with no requirement, or a requirement with no story, is a gap to discuss.

| ID | Story | |
|---|---|---|
| US-1 | **Wind-down and bedtime** | As the owner, in the evening, I want the light to dim gradually toward a target bedtime with a soft chime for lights out, and then sleep sounds (e.g. rainforest) that fade out over about an hour, so I fall asleep without touching anything. |
| US-2 | **Morning routine (most important)** | As the owner, I want my bedside clock to wake me gradually over about 30 minutes with gently rising light and sound, so I wake calmly without a jolt. |
| US-3 | **Shared bed** | As someone who shares a bed, I want my wake light and sound to reach me and not the person next to me. |
| US-4 | **Each clock stops its own way** | As the owner, when an alarm plays on several clocks, I want to set per clock how its part is turned off: e.g. turning off the bedside clock must not cancel the kitchen backup, which I have to walk to and turn off there. |
| US-5 | **Calendar** | As the owner, I want alarms to follow my shared calendars, so an early meeting wakes me earlier without me setting anything. |
| US-6 | **In the dark** | As the owner, half asleep in the dark, I want to snooze or stop the alarm without looking or fumbling. |
| US-7 | **Glance** | As the owner, from bed, I want to see at a glance whether an alarm is set, without the clock lighting the room. |
| US-8 | **Set up** | As the owner, I want to change alarms, sounds, light and screen layouts from my phone, without installing an app. |
| US-9 | **No cable** | As the owner, I want the bedside clock free of cables for weeks, and to charge it by setting it on a pad or swapping it with the kitchen clock. |
| US-10 | **Never miss** | As the owner, I want the alarm to ring on time even if the Wi-Fi or the power is out. |
| US-11 | **Kitchen** | As the owner, with my first coffee, I want the kitchen clock to already show the day. |
| US-12 | **Grows** | As the owner, I want new features and fixes to arrive over Wi-Fi, and the design to stay ready to become a product. |
| US-13 | **Backup** | As the owner, if I fall back asleep after the gentle wake-up, I want the kitchen clock, tied to the same alarm but set a little later (e.g. 15 minutes), to go off loud and annoying unless I've got up and turned it off, so I actually get out of bed. |
| US-14 | **Any rooms** | As the owner, I want to use one, two, three, four or more clocks together (bedroom, kitchen, exercise room, wherever), and give each one whatever role I like in software. |
| US-15 | **Morning checklist** | As the owner, when I turn off the kitchen alarm, I want that clock to show my own morning steps (e.g. 1. make coffee, 2. check emails, 3. do push-ups), so turning it off gets me moving instead of back to bed. The steps and the screen are mine to set. |

## System
| ID | Pri | Requirement | Story |
|---|---|---|---|
| R-01 | M | Identical clocks for any room; each has its own ID and settings. One clock works on its own; any number (at least four) work together as one networked system. Flexibility is a core value: no room or role is fixed in hardware. *decided* | US-11, US-14 |
| R-02 | M | Clocks are controllers for one alarm system. Each alarm can play on several clocks, each with its own offset and behaviour (e.g. bedside gentle at 6:30, kitchen loud at 6:45). How each device's part of an alarm is turned on and off is user-configurable per device: e.g. stopping the bedside clock leaves the kitchen backup armed, and the kitchen one must be turned off at the kitchen. *decided 2026-12-22, supersedes the 2026-12-18 "dismiss on one dismisses on all"* | US-4, US-13 |
| R-03 | M | **Wi-Fi-down plan** (owner, 2026-12-22): if Wi-Fi is down, alarms still ring on time from the last sync; calendar and settings changes wait until Wi-Fi is back. *decided* | US-10 |
| R-04 | M | Reads Outlook and iCloud shared calendars (ICS links). *decided* | US-5, US-11 |
| R-05 | M | Settings from a web page served by the clock, usable on an iPhone; no app install. *decided* | US-8 |
| R-06 | M | Firmware updates over Wi-Fi. | US-12 |
| R-07 | S | Keeps correct time through power cuts and battery swaps (backup RTC). | US-10 |
| R-08 | N | Room-light control (Hue or similar). *decided for v2* | US-2 |
| R-09 | N | Home Assistant integration. Kept as a later software option (Claude's call, 2026-12-22, in line with the owner's smart-home plans). | US-8 |
| R-10 | N | Sleep-phase wake from an external sensor (studio idea #10). *out of v1, option kept* | US-2 |

## Wake, sleep and light
| ID | Pri | Requirement | Story |
|---|---|---|---|
| R-20 | M | Sleep-and-wake device: sleep sounds, evening light, sunrise and alarm sound are all user-configurable (content, level, timing, order, colour). *decided* | US-1, US-2 |
| R-21 | M | Personal bedside sunrise from the screen's own front light: bright enough to catch the owner's eye and wake them, not to light the room (owner, 2026-12-21; superseded the earlier ~250 lux at 0.6 m). No separate sunrise lamp. Room lighting on alarm events comes later through IoT integration (Hue or similar, already v2). *decided* | US-2 |
| R-22 | M | Screen front light is white only: warm to cool tunable white with smooth brightening (sunrise and reading). No colour in the screen light (owner, 2026-12-21). *decided* | US-1, US-2 |
| R-36 | M | **Hidden colour glow through the case** (owner, 2026-12-21, Mui Board style): RGB LEDs (one dot, a few dots, or a small matrix) shine through the case skin itself. Off, it looks like a normal case: no window, light pipe or transparent panel. Wood: pocket machined from inside leaving a skin of about 0.5 to 1 mm, light species (maple, birch); dark woods barely glow. Printed prototypes: a thin printed skin in a light colour. Colour, timing and patterns user-configurable. *decided* | US-2, US-7, US-13 |
| R-23 | M | Flicker-free dimming down to near zero (night levels under 1 lux). *decided* | US-1, US-7 |
| R-24 | S | ~~Light aimable at one side of a bed, so a second sleeper isn't woken.~~ Dropped 2026-12-22 (Claude's call): moot now the sunrise is the screen's own glow. | US-3 |
| R-25 | M | Wide volume range from the same hardware, fully user-configurable: from whisper-quiet and clean to properly loud (at least 80 dB SPL at 1 m *decided*; aim for 85 dB or more so a backup alarm carries from the kitchen to the bedroom, confirm at concept). No fixed default: suggested presets (gentle, backup and others) may come later in software. | US-2, US-3, US-13, US-14 |
| R-26 | M | Stores user-loaded sounds in 16 MB flash; no SD slot. *decided* | US-1, US-8 |
| R-27 | N | ~~Microphone for a clap or voice snooze.~~ Dropped by the owner, 2026-12-22. | US-6 |

## Screen
What the screen shows and which lights are on, in any state or at any time, is fully user-configurable in software (owner, 2026-12-20). Requirements here are capability only; any behaviour named is an example or preset.

| ID | Pri | Requirement | Story |
|---|---|---|---|
| R-30 | M | Reflective, paper-like screen; layouts and content defined in software and changeable after the build. *decided* | US-8, US-11 |
| R-30a | M | Screen content can change on system events (e.g. an alarm turned off on this clock) and show a fully user-designed screen, such as a user-written list. Events, rules and screens are set in software. *owner, 2026-12-22* | US-15 |
| R-31 | M | Prototype one clock with the 4.2 in e-paper (400x300, 91.0x77.0 mm, active 84.8x63.6) and one with the 4.4 in Sharp memory LCD LS044Q7DH01 (320x240, 94.8x75.2 mm, active 89.6x67.2), in one shared case: same flush cover and window, one hidden screen holder that locates either panel, so screens can be swapped. Then choose. *decided 2026-12-22, replaces the 2.7 in pair* | US-7 |
| R-32 | S | Side-lit screen, able to be readable in the dark without lighting the room; when and how bright it lights is user-configurable. *leaning* | US-7 |
| R-33 | N | ~~Ambient light sensor~~ Dropped by the owner, 2026-12-22. Night dimming is set by schedule or rules in software. | US-1, US-7 |
| R-34 | S | Screen can be drawn in any orientation, so software can follow the clock's position (see R-42) if the user wants. | US-6 |
| R-35 | N | ~~**Hidden display** (owner's interest, 2026-12-21): when off, the clock looks like plain wood. Option: an LED dot grid shining through thin veneer (as Mui Board), as a third screen candidate beside memory LCD and e-paper. Trade-offs: low resolution, more power than e-paper. Full touch over the display is optional, not needed.~~ Dropped by the owner, 2026-12-22: works against the simple solid block. | US-7, US-11 |

## Controls (no touchscreen; everything else open)
Requirements name the clock's **inputs** only. What each input does (silence, snooze, dismiss, lamp, volume and so on) is assigned by the owner in software, any input to any action (owner, 2026-12-20). Actions below are examples, not fixed behaviour.

| ID | Pri | Requirement | Story |
|---|---|---|---|
| R-40 | M | No touchscreen. *decided* | US-6 |
| R-41 | M | Every input can be mapped in software to any action, per clock; at least one input is findable in the dark without looking. *decided* | US-6, US-8, US-14 |
| R-42 | S | **Tip to toggle** (owner's idea; used together with touch, R-44): an orientation sensor (accelerometer) makes tipping the clock an input; the screen re-lays itself out to match. Form: a **rectangular block**, upright or flat (owner, 2026-12-21). L, disc and square forms dropped. Must be more intuitive than the Lexon Flip. | US-6, US-7 |
| R-43 | N | ~~Rotary control (knob or a turning ring/top) as an input (e.g. volume, brightness or time).~~ Dropped by the owner, 2026-12-22: works against the simple solid block. | US-6 |
| R-44 | S | **Buttonless block** (owner's favourite so far; used together with tip sensing, R-42, since both are invisible): no visible buttons; touch zones sensed through the casing (wood or plastic), with tap, double tap and short or long hold as separate inputs. Show feasibility and real examples at concept. | US-6, US-8 |
| R-45 | S | Tap or knock on the case as an input (same accelerometer as R-42). Kept as an optional input (owner, 2026-12-22), uses the tip sensor, no extra parts. | US-6 |
| R-46 | N | ~~A physical switch or flag that shows at a glance whether an alarm is armed.~~ Dropped by the owner, 2026-12-22: works against the simple solid block. | US-7 |
| R-47 | S | Turning the clock face-down as an input (e.g. silence). Kept as an optional input (owner, 2026-12-22), uses the tip sensor, no extra parts. | US-6 |
| R-48 | S | **One block, the ideal** (owner's ultimate vision): a single standalone block with no base and no spring that sits either upright or flat. A half-asleep tip should feel controlled, not a slap (e.g. large rounded tipping edge, low centre of weight, soft resting faces). A truly damped fall needs a pivot, so a base is the fallback. Prove with a printed dummy block early. | US-6, US-7 |
| R-49 | S | **Solid block, flush screen** (owner, 2026-12-21): block proportions follow the chosen off-the-shelf screen, using its full area (no square mask). The screen's cover sits perfectly flush with the casing, so the clock reads as one solid block of wood. Flush means physical form (screen surface level with the wood, tight seam), not colour: the screen showing its own colour is fine. | US-7 |

## Power and build
| ID | Pri | Requirement | Story |
|---|---|---|---|
| R-50 | M | Battery powered, charged by USB-C and Qi; works normally while charging. USB-C port not on the bottom. *decided* | US-9 |
| R-51 | S | Bedside runtime of at least 3 weeks with a daily sunrise (estimate today: 4–5 weeks with two 18650 cells). | US-9 |
| R-52 | M | Off-the-shelf boards, ESP32-S3 with 16 MB flash and PSRAM; no custom PCB for personal v1. *decided* | US-12 |
| R-53 | M | Printed case first; a wood case later must fit the same electronics. *decided* | US-12 |
| R-54 | S | Parts still in production and buyable in quantity, so a product version stays possible. | US-12 |
| R-55 | N | ~~Clocks stack or dock together, magnetically or on a shared charging tray.~~ Dropped by the owner, 2026-12-22: works against the simple solid block. | US-9 |
| R-56 | S | **Small sensors** (owner, 2026-12-22): temperature and humidity only (thermally isolated, vented, away from board, battery and LEDs), plus the battery gauge (R-57). No microphone, no ambient light sensor. No CO2 sensor or presence radar (owner, 2026-12-22). Outdoor weather comes over Wi-Fi as optional software content, no hardware. | US-7, US-11 |
| R-57 | M | **Battery level** (owner, 2026-12-22): a battery gauge so the clock can show its charge level and warn when it needs charging (how and where it shows is user-configurable). *decided* | US-9 |
| R-58 | M | **Hidden power off and reboot** (owner, 2026-12-22): one tiny recessed button (back, near the USB-C port) on a dedicated hardware pushbutton power controller: long hold cuts power, press turns it back on, so a power cycle is the reboot. The controller reads the button, not the firmware, so it works when the firmware is frozen. Plus a firmware watchdog that restarts a frozen clock by itself. Prototype test: freeze the firmware on purpose, then power off and back on with the button, on battery and on USB-C. *decided* | US-10 |

## Feel
Filled from the feel words and moments in `inspiration.md` once the owner says "yes, that's it". The owner trying a sample, print or mockup is the test.
| ID | Pri | Requirement | Story |
|---|---|---|---|
| R-60 | | *(to come)* |  |

## Open questions
