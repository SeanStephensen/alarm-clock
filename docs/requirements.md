# Alarm clock: requirements (brief for SRR)

Stage 1 (Brief). Draft 3, 2026-12-22, ready for SRR. Priorities: **M** must, **S** should, **N** could (nice to have). Struck items are dropped and kept for the record.
Items marked *decided* are in `decisions.md`. Test: **I** inspection, **D** demonstration, **T** measured test, **A** analysis; feel requirements are tested by the owner trying a sample.
How the clock behaves (sounds, light curves, timings, order, screen layouts) is user-configurable software and is not set here; requirements cover what the hardware and software must be able to do.

## User stories
Every requirement traces to at least one story (the Story column). US-1, 2, 4, 11, 13, 14 and 15 are the owner's own stories (2026-12-20 to 12-22). US-5 to US-10 and US-12 put the owner's earlier decisions (calendars, web page, battery, Wi-Fi plan, product-ready) into story form.

| ID | Story | |
|---|---|---|
| US-1 | **Wind-down and bedtime** | As the owner, in the evening, I want the light to dim gradually toward a target bedtime with a soft chime for lights out, and then sleep sounds (e.g. rainforest) that fade out over about an hour, so I fall asleep without touching anything. |
| US-2 | **Morning routine (most important)** | As the owner, I want my bedside clock to wake me gradually over about 30 minutes with gently rising light and sound, so I wake calmly without a jolt. |
| US-3 | ~~**Second sleeper**~~ | Dropped 2026-12-22: its only requirement (R-24) was dropped when the sunrise became the screen's own glow. |
| US-4 | **Each clock stops its own way** | As the owner, when an alarm plays on several clocks, I want to set per clock how its part is turned off: e.g. turning off the bedside clock must not cancel the kitchen backup, which I have to walk to and turn off there. |
| US-5 | **Calendar** | As the owner, I want alarms to follow my shared calendars, so an early meeting wakes me earlier without me setting anything. |
| US-6 | **In the dark** | As the owner, half asleep in the dark, I want to snooze or stop the alarm without looking or fumbling. |
| US-7 | **Glance** | As the owner, from bed, I want to see at a glance whether an alarm is set, without the clock lighting the room. |
| US-8 | **Set up** | As the owner, I want to change alarms, sounds, light and screen layouts from my phone, without installing an app. |
| US-9 | **No cable** | As the owner, I want the bedside clock free of cables for weeks between USB-C charges, or to swap it with the kitchen clock. |
| US-10 | **Never miss** | As the owner, I want the alarm to ring on time even if the Wi-Fi or the power is out. |
| US-11 | **Daytime** | As the owner, during the day, I want each clock to show whatever I choose at any time: e.g. the time, maybe temperature and humidity, and a reminder about 30 minutes before a meeting on my synced calendar. |
| US-12 | **Grows** | As the owner, I want new features and fixes to arrive over Wi-Fi, and the design to stay ready to become a product. |
| US-13 | **Backup** | As the owner, if I fall back asleep after the gentle wake-up, I want the kitchen clock, tied to the same alarm but set a little later (e.g. 15 minutes), to go off loud and annoying unless I've got up and turned it off, so I actually get out of bed. |
| US-14 | **Any rooms** | As the owner, I want to use one, two, three, four or more clocks together (bedroom, kitchen, exercise room, wherever), and give each one whatever role I like in software. |
| US-15 | **Morning checklist** | As the owner, when I turn off the kitchen alarm, I want that clock to show my own morning steps (e.g. 1. make coffee, 2. check emails, 3. do push-ups), so turning it off gets me moving instead of back to bed. The steps and the screen are mine to set. |

## System
| ID | Pri | Requirement | Story | Test |
|---|---|---|---|---|
| R-01 | M | Identical clocks for any room; each has its own ID and settings. One clock works on its own; any number (at least four) work together as one networked system. Flexibility is a core value: no room or role is fixed in hardware. *decided* | US-11, US-14 | D: four clocks with different IDs and settings run as one system; one clock alone works with the others off. |
| R-02 | M | Clocks are controllers for one alarm system. Each alarm can play on several clocks, each with its own offset and behaviour (e.g. bedside gentle at 6:30, kitchen loud at 6:45). How each device's part of an alarm is turned on and off is user-configurable per device: e.g. stopping the bedside clock leaves the kitchen backup armed, and the kitchen one must be turned off at the kitchen. An assignable input on each device also turns off that device's part **before it happens** (up early: no sunrise, or no kitchen alarm, today), on that device only (*decided 2026-12-26*). *decided 2026-12-22, supersedes the 2026-12-18 "dismiss on one dismisses on all"* | US-4, US-13 | D: one alarm on two clocks, kitchen offset +15 min; stop the bedside one, kitchen still rings and stops only at the kitchen; then set "stop all" and check both stop. Turn off the kitchen part before its time at the kitchen: it stays silent that day; the bedside part is unaffected. |
| R-03 | M | **Wi-Fi-down plan** (owner, 2026-12-22): if Wi-Fi is down, alarms still ring on time from the last sync; calendar and settings changes wait until Wi-Fi is back. *decided* | US-10 | D: sync, pull the router, alarm rings on time; a calendar change waits and applies when Wi-Fi returns. |
| R-04 | M | Reads Outlook and iCloud shared calendars (ICS links). *decided* | US-5, US-11 | D: an Outlook and an iCloud ICS link both drive an alarm and a screen event. |
| R-05 | M | **Settings from an iPhone app** (owner, 2026-12-26, *decided*; replaces the clock-served web page of 2026-12-18), with no account (R-74). *Proposal:* each clock also serves a basic setup page (Wi-Fi, pairing, alarms) so it works without the app. | US-8 | D: all settings changed from the app; with the proposal, basic setup from a browser with no app installed. |
| R-06 | M | Firmware updates over Wi-Fi. | US-12 | D: firmware update over Wi-Fi, and a failed update falls back to the old firmware. |
| R-07 | S | Keeps correct time through power cuts and battery swaps (backup RTC). | US-10 | D: pull power and battery for 1 h; time still correct. |
| R-08 | N | Room-light control (Hue or similar, and the studio's own desk lamp). *decided for v2* | US-2 | — (v2) |
| R-09 | N | Home Assistant integration. Kept as a later software option (Claude's call, 2026-12-22, in line with the owner's smart-home plans). | US-8 | — |
| R-10 | N | Sleep-phase wake from an external sensor (studio idea #10). *out of v1, option kept* | US-2 | — |

## Wake, sleep and light
| ID | Pri | Requirement | Story | Test |
|---|---|---|---|---|
| R-20 | M | Sleep-and-wake device: sleep sounds, evening light, sunrise and alarm sound are all user-configurable (content, level, timing, order, colour). *decided* | US-1, US-2 | D: each of sleep sound, evening light, sunrise and alarm sound changed in settings and played back. |
| R-21 | M | Personal bedside sunrise from the screen's own front light: bright enough to catch the owner's eye and wake them, not to light the room (owner, 2026-12-21; superseded the earlier ~250 lux at 0.6 m). No separate sunrise lamp. Room lighting on alarm events comes later through IoT integration (Hue or similar, already v2). *decided* | US-2 | T: lux at the pillow (0.5 m) at full sunrise; owner wakes to it for a week. D: room stays dark. |
| R-22 | M | Screen front light is white only: warm to cool tunable white with smooth brightening (sunrise and reading). No colour in the screen light (owner, 2026-12-21). *decided* | US-1, US-2 | T: colour temperature at warm and cool ends; smooth 30 min ramp with no visible steps. |
| R-36 | M | **Hidden colour glow through the case** (owner, 2026-12-21, Mui Board style): RGB LEDs (one dot, a few dots, or a small matrix) shine through the case skin itself. Off, it looks like a normal case: no window, light pipe or transparent panel. Wood: pocket machined from inside leaving a skin of about 0.5 to 1 mm, light species (maple, birch); dark woods barely glow. Printed prototypes: a thin printed skin in a light colour. Colour, timing and patterns user-configurable. *decided* | US-2, US-7, US-13 | I: off, no window or light pipe visible. D: dot or pattern visible through the skin in a lit room. |
| R-36b | M | **Back glow** (owner, 2026-12-26): two RGBW LEDs, one each side of the speaker, low on the flat back, shine back through the case skin to wash the wall behind the clock (sunrise, night glow). Same hidden-skin rule as R-36. Colour, brightness and timing user-configurable. *decided* | US-2, US-7 | I: off, the back looks plain. D: soft even glow on a wall 10 to 30 cm behind. |
| R-23 | M | Flicker-free dimming down to near zero (night levels under 1 lux). *decided* | US-1, US-7 | T: phone slow-motion camera shows no flicker at the lowest level; night level under 1 lux at 0.5 m. |
| R-24 | S | ~~Light aimable at one side of a bed, so a second sleeper isn't woken.~~ Dropped 2026-12-22 (Claude's call): moot now the sunrise is the screen's own glow. | US-3 | — |
| R-25 | M | Wide volume range from the same hardware, fully user-configurable: from whisper-quiet and clean to properly loud (at least 80 dB SPL at 1 m *decided*; aim for 85 dB or more so a backup alarm carries from the kitchen to the bedroom, confirm at concept). No fixed default: suggested presets (gentle, backup and others) may come later in software. | US-2, US-13, US-14 | T: SPL meter at 1 m, at least 80 dB at full; clean at the lowest step (owner listens). D: kitchen backup heard in the bedroom. |
| R-26 | M | Stores user-loaded sounds in 16 MB flash; no SD slot. *decided* | US-1, US-8 | D: load user sounds up to the flash budget from the web page; all play. |
| R-27 | N | ~~Microphone for a clap or voice snooze.~~ Dropped by the owner, 2026-12-22. | US-6 | — |

## Screen
What the screen shows and which lights are on, in any state or at any time, is fully user-configurable in software (owner, 2026-12-20). Requirements here are capability only; any behaviour named is an example or preset.

| ID | Pri | Requirement | Story | Test |
|---|---|---|---|---|
| R-30 | M | Reflective, paper-like screen; layouts and content defined in software and changeable after the build. *decided* | US-8, US-11 | D: a new screen layout uploaded after the build. |
| R-30a | M | Screen content can change on system events (e.g. an alarm turned off on this clock) and show a fully user-designed screen, such as a user-written list. Events, rules and screens are set in software. *owner, 2026-12-22* | US-15 | D: turning off an alarm brings up a user-written list on that clock. |
| R-31 | M | Prototype one clock with the 4.2 in e-paper (400x300, 91.0x77.0 mm, active 84.8x63.6) and one with the 4.4 in Sharp memory LCD LS044Q7DH01 (320x240, 94.8x75.2 mm, active 89.6x67.2), in one shared case: same flush cover and window, one hidden screen holder that locates either panel, so screens can be swapped. Then choose. *decided 2026-12-22, replaces the 2.7 in pair* | US-7 | I: both panels fit the same case and holder, cover flush. D: swap the panel without tools beyond a screwdriver. |
| R-32 | S | Side-lit screen, able to be readable in the dark without lighting the room; when and how bright it lights is user-configurable. *leaning* | US-7 | D: readable in the dark at the lowest light level; the room stays dark. |
| R-33 | N | ~~Ambient light sensor~~ Dropped by the owner, 2026-12-22. Night dimming is set by schedule or rules in software. | US-1, US-7 | — |
| R-34 | S | Screen can be drawn in any orientation, so software can follow the clock's position (see R-42) if the user wants. | US-6 | D: screen redraws upright and flat. |
| R-35 | N | ~~**Hidden display** (owner's interest, 2026-12-21): when off, the clock looks like plain wood. Option: an LED dot grid shining through thin veneer (as Mui Board), as a third screen candidate beside memory LCD and e-paper. Trade-offs: low resolution, more power than e-paper. Full touch over the display is optional, not needed.~~ Dropped by the owner, 2026-12-22: works against the simple solid block. | US-7, US-11 | — |

## Controls (no touchscreen; everything else open)
Requirements name the clock's **inputs** only. What each input does (silence, snooze, dismiss, lamp, volume and so on) is assigned by the owner in software, any input to any action (owner, 2026-12-20). Actions below are examples, not fixed behaviour.

| ID | Pri | Requirement | Story | Test |
|---|---|---|---|---|
| R-40 | M | No touchscreen. *decided* | US-6 | I. |
| R-41 | M | Every input can be mapped in software to any action, per clock; at least one input is findable in the dark without looking. *decided* | US-6, US-8, US-14 | D: remap every input to a different action per clock; find and use one input with eyes closed. |
| R-42 | S | **Tip to toggle** (owner's idea; used together with touch, R-44): an orientation sensor (accelerometer) makes tipping the clock an input; the screen re-lays itself out to match. Form: a **rectangular block** with two rests (owner, 2026-12-21; motion in R-48a). L, disc and square forms dropped. Must be more intuitive than the Lexon Flip. With the stand-and-rock direction (R-48a), the inputs are: push back to 45°, pull forward to upright, and rocking while at 45°, each mappable in software to any action (example only: rock to show the next meeting) (owner, 2026-12-23). When used to stop an alarm, any change of rest counts, from either one, never a set position (owner, 2026-12-29). | US-6, US-7 | D: each resting position is read every time over 50 moves; owner says it beats the Lexon Flip. |
| R-43 | N | ~~Rotary control (knob or a turning ring/top) as an input (e.g. volume, brightness or time).~~ Dropped by the owner, 2026-12-22: works against the simple solid block. | US-6 | — |
| R-44 | S | **Buttonless block** (owner's favourite so far; used together with tip sensing, R-42, since both are invisible): no visible buttons; touch zones sensed through the casing (wood or plastic), with tap, double tap and short or long hold as separate inputs. Show feasibility and real examples at concept. | US-6, US-8 | D: tap, double tap, short and long hold each read through the casing over 50 tries, no false triggers overnight. |
| R-45 | S | Tap or knock on the case as an input (same accelerometer as R-42). Kept as an optional input (owner, 2026-12-22), uses the tip sensor, no extra parts. | US-6 | D: knock read over 50 tries; no false triggers from setting it down. |
| R-46 | N | ~~A physical switch or flag that shows at a glance whether an alarm is armed.~~ Dropped by the owner, 2026-12-22: works against the simple solid block. | US-7 | — |
| R-47 | S | Turning the clock face-down as an input (e.g. silence). Kept as an optional input (owner, 2026-12-22), uses the tip sensor, no extra parts. | US-6 | D: face-down read every time. |
| R-48 | S | **One block, the ideal** (owner's ultimate vision): a single standalone block with no base and no spring, with two resting positions (R-48a). A half-asleep tip should feel controlled, not a slap (e.g. large rounded tipping edge, low centre of weight, soft resting faces). **Controlled tip** (owner, 2026-12-22): something inside slows the move between the two rests (R-48a) so it is gentle, with no base (e.g. a sliding ballast braked by a magnet in a metal tube; options in `concept-research.md`). A base with a damped pivot stays the fallback. Prove with a printed dummy block early. | US-6, US-7 | D: printed dummy block tipped half asleep (owner); feels controlled, no slap. |
| R-48a | M | **One rounded edge that shows how to move it** (owner, 2026-12-22, *decided*: a feature to protect): one generously rounded edge, the other edges tighter (small radius, not sharp); the shape tells you how to use it. The screen always faces the user; no screen-up rest. **Concept direction (owner's lean, 2026-12-23, not final): C, stand and rock**: two rests 45° apart, 1. firm upright, 2. leaning back 45° on a rear rocker where it can rock gently; push back and pull forward to move between them. Replaces the one-way tip. A (quarter turn in the screen's plane) drops out as the lead. Starting profile and checks in `concept-research.md`. | US-6, US-7 | D: on a printed dummy, the owner moves it the right way first time without being told; both rests hold against a light bump; the move feels controlled. |
| R-49 | S | **Solid block, flush screen** (owner, 2026-12-21): block proportions follow the chosen off-the-shelf screen, using its full area (no square mask). The screen's cover sits perfectly flush with the casing, so the clock reads as one solid block of wood. Flush means physical form (screen surface level with the wood, tight seam), not colour: the screen showing its own colour is fine. | US-7 | I: cover flush with the casing to 0.2 mm, tight even seam. |

## Power and build
| ID | Pri | Requirement | Story | Test |
|---|---|---|---|---|
| R-50 | M | Battery powered, charged by USB-C only; no wireless (Qi or Qi2) charging (owner, 2026-12-23). Works normally while charging. USB-C port not on the bottom; port and cable must work in both rests (upright and 45°), placed above the rear curve so the cable is never pinched and never stops the clock moving between rests. *decided* *Placement (owner, 2026-12-25, "jack on back"): on the back, centred on the 8.6 mm flat between the rocker and the 1 in rounding (about 56 mm up), recessed so the plug's overmold seats in a pocket about 2 mm deep and the case takes side loads; through-hole socket on a board screwed to the case; reset pinhole beside it. Charging is done upright with any cable; a right-angle cable also works at 45° (a straight plug 25 mm or longer touches the table near 45°). Charge at 2 A through a switching charger (about 4 h; owner, 2026-12-25).* | US-9 | D: charges on USB-C and works normally while charging upright; with a right-angle cable also at 45°; rocking back with a straight cable in does no harm. I: port not on the bottom or the rocker. |
| R-51 | S | Bedside runtime of at least 3 weeks with a daily sunrise (estimate today: 4–5 weeks with two 18650 cells). | US-9 | A: power budget at PDR. T: bedside unit with a daily sunrise lasts 3 weeks. |
| R-52 | M | Off-the-shelf boards, ESP32-S3 with 16 MB flash and PSRAM; no custom PCB for personal v1. *decided* | US-12 | I: BOM. |
| R-53 | M | Printed case first; a wood case later must fit the same electronics. *decided* | US-12 | I: wood case CAD at CDR uses the same electronics and mounts. |
| R-54 | S | Parts still in production and buyable in quantity, so a product version stays possible. | US-12 | I: lifecycle column in the BOM. |
| R-55 | N | ~~Clocks stack or dock together, magnetically or on a shared charging tray.~~ Dropped by the owner, 2026-12-22: works against the simple solid block. | US-9 | — |
| R-56 | S | **Small sensors** (owner, 2026-12-22): temperature and humidity only (thermally isolated, vented, away from board, battery and LEDs), plus the battery gauge (R-57). No microphone, no ambient light sensor. No CO2 sensor or presence radar (owner, 2026-12-22). Outdoor weather comes over Wi-Fi as optional software content, no hardware. | US-7, US-11 | T: temperature and humidity within 1 °C and 5 % RH of a reference after an hour with the light on. |
| R-57 | M | **Battery level** (owner, 2026-12-22): a battery gauge so the clock can show its charge level and warn when it needs charging (how and where it shows is user-configurable). *decided* | US-9 | D: charge level shown and a low-battery warning given. |
| R-58 | M | **Hidden power off and reboot** (owner, 2026-12-22): one tiny recessed button (back, near the USB-C port) on a dedicated hardware pushbutton power controller: long hold cuts power, press turns it back on, so a power cycle is the reboot. The controller reads the button, not the firmware, so it works when the firmware is frozen. Plus a firmware watchdog that restarts a frozen clock by itself. Prototype test: freeze the firmware on purpose, then power off and back on with the button, on battery and on USB-C. *decided* | US-10 | D: freeze the firmware on purpose; button powers off and on, on battery and on USB-C. D: watchdog restarts a hung clock by itself. |

## Design checks (studio RULES sec 10)
Proposed as musts, as on the keyboard. Goal is personal but a product is fairly likely, so obsolescence gets a medium check.

| ID | Pri | Requirement | Story | Test |
|---|---|---|---|---|
| R-70 | M | **Opens with screws**: case closed with screws (threaded inserts), no glue; boards, screen, speaker and cells come out without desoldering where a connector costs little. *[enviro]* | US-12 | I: CAD at CDR. D: Rev A taken apart and rebuilt with a screwdriver. |
| R-71 | M | **Standard cells and charging**: replaceable standard cells (e.g. 18650 in a holder), USB-C charging from any standard charger. *[enviro]* | US-9, US-12 | I: BOM. D: cells swapped by hand; charges from a phone charger. |
| R-72 | M | **Power budget**: always-on device, so a written budget (sleep, screen, sunrise, sound, Wi-Fi sync) at PDR that meets R-51. *[enviro]* | US-9 | A at PDR, T on Rev A. |
| R-73 | M | **Buyable here**: every key part (ESP32-S3 board, both screens, front light, amp and speaker, cells, power controller, SHT40, MAX17048) ships to an individual in BC at a sane landed cost. Lithium cells may not ship by air: buy in Canada. | US-12 | I: every BOM line has a Vernon-reachable source and lead time at CDR. |
| R-74 | M | **No lock-in**: no vendor account, cloud service or app needed to use or set up the clocks; calendars by plain ICS links. | US-5, US-8, US-10 | I, D: full setup with the internet blocked except the ICS hosts. |
| R-75 | S | **Still made, second source where it counts**: no NRND or EOL parts; the Sharp memory LCD is single-vendor, accepted for the prototype and weighed when the screen is chosen (R-31). | US-12 | I: lifecycle column in the BOM at PDR. |
| R-76 | M | **Materials**: printed parts one material each, no PVC, plastics marked; wood case from a light, local or certified species (R-36). *[enviro]* | US-12 | I: print spec and BOM. |
| R-77 | M | **Low-impact case material** (owner, 2026-12-22): eco-friendly and reduces waste where it can. The long-term case compares wood and recycled plastics on a screening life cycle analysis, cost and Vernon sourcing; prefer recycled or renewable. It must still pass the glow (R-36) and touch (R-44). Prototypes print in recycled filament where a light colour exists. *[enviro]* | US-12 | A: comparison in `concept-research.md`, choice at concept. I: BOM. |
| R-78 | M | **Clocks pair to a person** (owner, 2026-12-26, *decided*): each clock is paired to one person's app and joins that person's group. Another person in the home can have their own clocks on the same Wi-Fi, kept fully separate: alarms, stop, sync and updates only reach clocks in the same group. Pairing works with no vendor account or cloud (R-74). | US-12 | D: two groups on one Wi-Fi; an alarm in one never sounds or stops on the other; a reset clock pairs to the other group. Later (not v1, owner 2026-12-26): one clock can be shared by two groups, and v1 must not rule it out. |
| R-79 | S | **Optional in-bed sensing** (owner, 2026-12-28, *decided as an option*): the alarm system can use an external in-bed sensor on the home network (first candidate: Bed Presence for ESPHome) as an input or condition, so an alarm can tell when the owner has gone back to bed after stopping it. Vak works fully without it. Sleep-phase tracking stays out of v1. | US-13 | D: get up, stop the alarm, lie back down: the follow-up stone fires. |

## Feel
From the feel words and moments in `inspiration.md`, all in the owner's words. The owner trying a sample, print or mockup is the test.
| ID | Pri | Requirement | Story | Test |
|---|---|---|---|---|
| R-60 | M | **Calm, warm, quiet** at rest: a solid block with nothing on the outside but the screen and the hidden button. | US-2, US-7 | Owner lives with a printed dummy, then Rev A, for a few days and says yes. |
| R-61 | M | **Not harsh, cluttered or cheap**: no visible buttons, seams or fasteners on show faces; light and sound can ramp smoothly from near nothing. | US-1, US-2 | Owner tries the sample and the morning routine on Rev A. |
| R-62 | M | **Gentle, then unmissable**: the same system can make the bedside wake feel calm and the kitchen backup impossible to ignore. | US-2, US-13 | Owner runs the morning routine for a week on Rev A. |
| R-63 | M | **Soft to hold**: apart from the rocker and the rounded top back edge, every edge has a very subtle fillet, so the clock feels softened in the hand, not sharp (owner, 2026-12-25). Starting radius about 1.5 mm, set on the printed dummy. | US-2, US-7 | Owner handles the printed dummy and says the edges feel soft but the block still reads crisp. |

## Two-way check
- R-48 (one block, no base) against R-42 (tip to toggle): a block that tips must not slap; damping inside the block (R-48), proven with a printed dummy before anything else.
- R-48a (one rounded edge) both ways: the form comes from the function (it shows where to tip) and the function from the form (the rocker radius sets how the tip feels). A feature to protect through every stage (owner, 2026-12-22).
- R-49 (flush screen, solid block) against R-31 (two swappable panels): one hidden holder for both, so the swap costs nothing visible.
- R-36 (hidden glow) and R-44 (touch through the casing) against R-70 (opens with screws): screws go on the base or back only, so show faces stay clean.
- R-25 (loud backup) against "quiet": quiet is how it looks and behaves at rest, not a volume cap.
- R-56 (sensor) against "calm": the sensor needs a vent; hide it on the back or base.
- Every requirement traces to a story; every live story has a requirement (checked 2026-12-22).

## Carried into the concept review
Screen choice (R-31), touch-through-casing feasibility (R-44), the one-block tip (R-48), 85 dB target (R-25), case glow material (R-36).
