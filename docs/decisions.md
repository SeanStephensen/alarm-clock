# Decisions

| Date | Decision | Options considered | Why |
|---|---|---|---|
| 2026-12-18 | Settings through a web page served by the clock; no native app for now | Native phone app | A native app is a second product; the web page works on any phone. Revisit if this becomes a product. |
| 2026-12-18 | Same device in every room; each unit has its own ID and settings | Bedside, kitchen and desk variants | One design to build and test; alarms choose which units they play on. |
| 2026-12-18 | Clocks are controllers for one software alarm system; snooze and dismiss act on the alarm event | Each clock runs its own alarms | Dismissing on one clock must end the alarm everywhere it plays. Details at requirements. |
| 2026-12-18 | A Wi-Fi-down plan is required | Rely on Wi-Fi | An alarm clock must not miss an alarm. Details at requirements. |
| 2026-12-18 | Calendars: Outlook and iCloud shared calendars | Google only | Both publish a private calendar link (ICS), so one reader covers both. |
| 2026-12-18 | Sunrise light built into the clock; room-light control (Hue or similar) in v2 | Room lights only | Works without other smart-home gear. Hue needs only firmware later, no hardware. |
| 2026-12-18 | Wake light aimed at one side of the bed; alarm sound starts quiet | Room-filling light and sound | Must work for two people sharing a bed. |
| 2026-12-18 | Sleep-phase wake out of v1, option kept open | Radar in v1 | Hobby radar gives breathing and heart rate, not sleep stages. Reserve a connector and case space. |
| 2026-12-18 | No vibration | Pillow puck or wearable | Not needed. |
| 2026-12-18 | v1 is personal, designed as if it could become a product | Pure one-off | A product is fairly likely: pre-certified radio, tracked unit cost. |
| 2026-12-18 | Public repo | Private while it might be a product | Owner's call; studio default. |
| 2026-12-18 | Budget Tier B (CAD 900–1,400), built in steps: printed clock 1, printed clock 2, then wood housings | A dev-board prototype, C full set in wood | The value is the multi-clock system and a product-ready PCB; printed cases prove the design before paying for wood |
| 2026-12-19 | No custom PCB for personal v1; clocks built from off-the-shelf boards (2–3 units) | Custom KiCad PCB with one re-spin | Only 2–3 personal units; a dev-board clock costs about CAD 130–200 against 430–870 for the first custom-PCB clock. Custom PCB revisited only if this becomes a product. |
| 2026-12-19 | ESP32-S3 in every clock | Pi Zero 2 W in every clock; Pi hub with ESP32 clocks | Instant-on, no SD card to corrupt, keeps time without Wi-Fi, cheaper. Handles web-page settings, Wi-Fi, calendars, light dimming and sound. A Pi hub can still be added later if calendar handling outgrows the clocks. |
| 2026-12-19 | First two prototypes are identical except the screen: one 2.7 in Sharp memory LCD (400×240, 58.8×35.3 mm active), one 2.7 in e-paper (264×176, 57.3×38.2 mm active). Separate ESP32-S3 board and screen modules. Size revisited at the render stage. | Waveshare board with built-in 3.97 in e-paper; one screen type only | Compare animation against the paper look side by side. Near-identical active areas let both share one case front. |
| 2026-12-19 | Battery power with both USB-C and Qi charging. The clock keeps working as an alarm clock while charging, so the USB-C port is not on the bottom. | Plugged in only; battery with USB-C only; true Qi2 | No cable needed on the bedside table; a kitchen clock can stay plugged in and swap with the bedside one. Plain Qi also works on Qi2 pads; DIY Qi2 receivers are not available yet. Battery form (2×18650, 1×18650 or flat pouch) picked at concept. |
