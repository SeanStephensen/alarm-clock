# Alarm clock: project memory

Follow `~/Documents/Projects/studio/RULES.md` before working here (it covers reading other projects and studio lessons).
No personal info in this repo: it is public.

## Name
Vak (product code A1; decided 2026-12-22, studio brand/BRAND.md). The repo keeps its name. Trademark caution: a trademark agent's search is needed before any sale.

## Goal
Personal use for v1; becoming a product later is fairly likely, so design v1 as if it could be one.
A system of identical e-ink alarm clocks (bedside, kitchen, desk) with a built-in sunrise light. The clocks are controllers for one software alarm system that reads shared calendars.

## Status
- Stage: 3 Risk-reduction prototypes (studio PROCESS.md)
- Last gate passed: PDR (approved 2026-12-26, docs/reviews/PDR.md): e-paper clock first, memory LCD clock once it works.
- 3D design review open: review model 4 is ready for the owner's approval (docs/reviews/DESIGN-3D.md). An approval tapped on 2026-12-31 was a mistake.
- Next step: the owner's approval of the 3D design review, then his printed rocker test. Then, on the owner's go-ahead only, the first test order (bom/README.md: only parts for a named test before the CDR, riskiest first), the breadboard, then the case print. Keyboard comes first where the two compete.
- Budget: Tier B picked, then cut: no custom PCB for personal v1. Off-the-shelf boards, about CAD 130–200 per clock, printed cases first, wood later.

## Key decisions (details in docs/decisions.md)
Search `docs/decisions.md` before asking the owner anything, and log every answer there the same day (studio RULES.md section 13).
- 2026-12-26: iPhone app first (R-05), in `software/app` (Expo, React Native). Read `software/README.md` before app work. Supersedes the 2026-12-18 web page.
- 2026-12-18: Every room gets the same device; each unit has its own ID and settings.
- 2026-12-18: Clocks are controllers for one software alarm system. Alarm behaviour details at requirements.
- 2026-12-22: How each clock's part of an alarm turns off is set per device; stopping the bedside clock does NOT cancel the kitchen backup (supersedes "dismiss on one dismisses on all").
- 2026-12-18: Sunrise light built in; room-light control (Hue or similar) in v2.
- 2026-12-22: One rounded edge that shows how to move it (feature to protect). 2026-12-23 correction: the screen always faces the user; Concept direction (owner's lean, not final): C, stand and rock, firm upright plus 45° rear rocker; push back, pull forward and rock are inputs. A dropped as lead. "Upright down to flat" was misread as a tip back to screen-up.
- 2026-12-25: Concept APPROVED: 2A, folded ends, top back edge 59 mm, 1 in rounded top back edge, case 101 x 86 x 60 mm (slimmed to 53.6 mm deep with an enclosed steel floor plate, same day; top back slope at exactly 45°, 32 mm back on top to 64.4 mm up the back, 2026-12-26); very subtle fillets on all other edges (R-63). Touch: three large top pads with 7 lights (no dividers; shown as hexagons if the printed test works, else soft dots, 2026-12-29); USB-C centred on the back, recessed; 2 A charging. Rocker reshaped for the real weight with a 20 mm flat at 45° (firm catch), same day. No tungsten.
- 2026-12-29: The second position must rock and its angle is open (was fixed at 45° with a 20 mm flat). Printed slice tests come first (`mech/rocker/`); the owner leans to 35°, final after the print is tried. The CAD uses 35° as the working shape since 2026-12-31 (`REST` in `mech/concept/vak.py`); don't print the case base before the test.
- 2026-12-29: Case split 7.6 mm behind the face approved. First test order on hold until the rocker print is tested.
- 2026-12-31: **All ordering on hold until the owner says he's ready, not before February 2027.** Don't raise orders or stock with him until then. When he does, recheck stock and prices first.
- 2026-12-21: The sunrise is the screen's own front light, a personal bedside glow (as Mudita Harmony 2), not a room lamp. Rectangular block sized by the 4-inch-class screen, cover flush with the casing.
- 2026-12-18: Sleep-phase wake and vibration are out of v1.
- 2026-12-18: Repo is public.
- 2026-12-26: Licence: design files CC BY-NC-SA 4.0 (LICENSE); firmware/software licence chosen once there is code.
- 2026-12-19: No custom PCB for personal v1; off-the-shelf boards, ESP32-S3 in every clock.
- 2026-12-19: Battery powered; works while charging, USB-C port not on the bottom. 2026-12-23: USB-C charging only, no Qi/Qi2; port above the rear curve so the cable works upright and at 45°.
- 2026-12-19: Sleep-and-wake device. All sounds, light colours, curves, timings and sequences are user-configurable software, not requirements. Hardware requirements: ~80 dB SPL at 1 m, clean at low volume; front-light sunrise (2026-12-21 change); warm/cool white screen light; RGB colour glow hidden behind the case skin (R-36), plus a back glow from 2 RGBW LEDs beside the speaker that washes the wall (R-36b, 2026-12-26); flicker-free dimming to near zero; storage for user sounds (16 MB flash, no SD slot: about 10–50 min of audio depending on format). Screen layouts also defined in software, changeable after build.

## Lessons: candidates for studio
- Calendar and notification data: the keyboard needs the same. Build one shared approach (ICS links, device web page), not two.

## Open questions for the owner
- Wi-Fi-down plan: decided 2026-12-22 (R-03): ring from last sync; changes wait for Wi-Fi.
- Hidden hardware power-off/reboot that works with frozen firmware, plus watchdog (R-58).
- Screen type: decided 2026-12-22: one 4.2 in e-paper and one 4.4 in Sharp memory LCD prototype in one shared case (hidden holder for either panel, swappable), then choose in person (R-31).
- Controls: no touchscreen. Requirements name inputs only; software maps any input to any action. Owner prefers invisible inputs: touch through the casing plus tip sensing, together (R-42, R-44). Ideal form: one standalone block with two rests, no base (R-48, R-48a).
- Screen content and which lights are on: fully user-configurable; requirements are capability only.
- Screen light: tunable white front light (also the sunrise). Colour: hidden RGB glow through the case skin (R-36).

## Related ideas (studio issues)
- studio#9 Pocket alarm: e-ink pocket watch in the same family.
- studio#10 Under-mattress sleep-cycle sensor that feeds any alarm clock.

## Repo map
- `docs/`: benchmark, requirements, decisions, reviews, test reports
- `mech/`: build123d CAD source; `mech/out/` exports (STEP/STL/GLB)
- `elec/`: KiCad project
- `firmware/`: clock firmware
- `software/`: alarm system and settings web page
- `bom/`: BOM CSVs per revision
- `build/`: assembly instructions
- `site/`: web viewer (GitHub Pages)
