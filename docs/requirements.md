# Alarm clock: requirements (brainstorm, draft 1)

Stage 1 (Brief). Draft 1, 2026-12-19: an open brainstorm, nothing off the table. Priorities: **M** must, **S** should, **N** could (nice to have).
Items marked *decided* are already in `decisions.md`. Everything else is a proposal for the owner to move up, down or out.
How the clock behaves (sounds, light curves, timings, order, screen layouts) is user-configurable software and is not set here; requirements cover what the hardware and software must be able to do.

## System
| ID | Pri | Requirement |
|---|---|---|
| R-01 | M | Identical clocks for any room; each has its own ID and settings. *decided* |
| R-02 | M | Clocks are controllers for one alarm system: snooze or dismiss on any clock acts on the alarm event everywhere it plays. *decided* |
| R-03 | M | An alarm still rings on time with Wi-Fi or the other clocks down (Wi-Fi-down plan to be written). *decided, details open* |
| R-04 | M | Reads Outlook and iCloud shared calendars (ICS links). *decided* |
| R-05 | M | Settings from a web page served by the clock, usable on an iPhone; no app install. *decided* |
| R-06 | M | Firmware updates over Wi-Fi. |
| R-07 | S | Keeps correct time through power cuts and battery swaps (backup RTC). |
| R-08 | N | Room-light control (Hue or similar). *decided for v2* |
| R-09 | N | Home Assistant integration. |
| R-10 | N | Sleep-phase wake from an external sensor (studio idea #10). *out of v1, option kept* |

## Wake, sleep and light
| ID | Pri | Requirement |
|---|---|---|
| R-20 | M | Sleep-and-wake device: sleep sounds, evening light, sunrise and alarm sound are all user-configurable (content, level, timing, order, colour). *decided* |
| R-21 | M | Light reaches about 250 lux at about 0.6 m. *decided* |
| R-22 | M | Light colour: RGB plus warm and cool white, with user-defined colour and brightness transitions. *decided* |
| R-23 | M | Flicker-free dimming down to near zero (night levels under 1 lux). *decided* |
| R-24 | S | Light aimable at one side of a bed, so a second sleeper isn't woken. |
| R-25 | M | Speaker reaches about 80 dB SPL at 1 m and sounds clean at very low volume. *decided* |
| R-26 | M | Stores user-loaded sounds in 16 MB flash; no SD slot. *decided* |
| R-27 | N | Microphone for a clap or voice snooze. Brainstorm item. |

## Screen
| ID | Pri | Requirement |
|---|---|---|
| R-30 | M | Reflective, paper-like screen; layouts and content defined in software and changeable after the build. *decided* |
| R-31 | M | Prototype one 2.7 in memory LCD clock and one 2.7 in e-paper clock, otherwise identical, then choose. *decided* |
| R-32 | S | Side-lit screen, readable in the dark without lighting the room. *leaning* |
| R-33 | S | Ambient light sensor so the screen and side light dim on their own at night. |
| R-34 | N | Screen content rotates with the clock's orientation (see R-42). |

## Controls (no touchscreen; everything else open)
| ID | Pri | Requirement |
|---|---|---|
| R-40 | M | No touchscreen. *decided* |
| R-41 | M | Snooze and dismiss findable in the dark without looking. |
| R-42 | N | **Tip to toggle** (owner's idea): an L-shaped body with an accelerometer. Tipping the whole clock onto its other face changes the alarm state (e.g. armed or off) and the screen rotates to match. |
| R-43 | N | Rotary control (knob or a turning ring/top) for volume, brightness or time. |
| R-44 | N | Touch-sensing through the casing (wood or a hidden metal plate). |
| R-45 | N | Tap or knock on the case to snooze (same accelerometer as R-42). |
| R-46 | N | A physical switch or flag that shows at a glance whether an alarm is armed. |
| R-47 | N | Turn the clock face-down to silence it. |

## Power and build
| ID | Pri | Requirement |
|---|---|---|
| R-50 | M | Battery powered, charged by USB-C and Qi; works normally while charging. USB-C port not on the bottom. *decided* |
| R-51 | S | Bedside runtime of at least 3 weeks with a daily sunrise (estimate today: 4–5 weeks with two 18650 cells). |
| R-52 | M | Off-the-shelf boards, ESP32-S3 with 16 MB flash and PSRAM; no custom PCB for personal v1. *decided* |
| R-53 | M | Printed case first; a wood case later must fit the same electronics. *decided* |
| R-54 | S | Parts still in production and buyable in quantity, so a product version stays possible. |
| R-55 | N | Clocks stack or dock together, magnetically or on a shared charging tray. |

## Feel
Filled from the feel words and moments in `inspiration.md` once the owner says "yes, that's it". The owner trying a sample, print or mockup is the test.
| ID | Pri | Requirement |
|---|---|---|
| R-60 | | *(to come)* |

## Open questions
- Wi-Fi-down plan (R-03).
- Which brainstorm items (R-27, R-33, R-42 to R-47, R-55) move up to must or should?
