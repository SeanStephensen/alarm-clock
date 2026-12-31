# Vak: power budget (draft for the PDR)

Status: first estimate, 2026-12-25, from the parts in elec/ARCHITECTURE.md. Datasheet-level figures; the breadboard measures the real ones. Battery: 2 x 18650 in parallel, about 6,000 mAh (22 Wh); counted as 5,100 mAh usable (85 %, for ageing, cold and the low-voltage cut-off). 5 V loads include about 85 % boost efficiency.

## A typical bedside day
| Load | mAh per day |
|---|---|
| Sleep floor: MCU board in deep sleep, charger, fuel gauge, accelerometer, touch wake, RTC, sensor (about 0.2 mA in all) | 4.8 |
| Screen update every minute (about 0.3 s at 40 mA each) | 4.8 |
| Calendar and settings sync every 30 minutes over Wi-Fi (about 3 s at 120 mA). Every 10 minutes would be 14.4, for about 8 weeks in total | 4.8 |
| Sunrise: 30 minute ramp plus 10 minutes at full front light (about 0.5 W at full) | 58 |
| Alarm sound: 2 minutes at about 0.5 W | 5 |
| Touch hints on the 7 lights (a few seconds a day) | 1 |
| **Total** | **about 79** |

**About 9 weeks between charges** (5,100 / 79). With a soft glow for an hour every night (about 0.1 W, +32 mAh a day): **about 6 to 7 weeks**. A kitchen or desk clock with no sunrise lasts several months. The back glow (R-36b, 2 LEDs at mid brightness, about 30 mA at 5 V) during a 30-minute sunrise adds about 20 mAh a day: **about 7 weeks**. Left on all night it roughly halves the time.

R-51 (at least 3 weeks with a daily sunrise) is met with a wide margin. The earlier "4 to 5 weeks" figure was conservative; keep quoting "about a month or more" until the breadboard is measured.

## What the budget depends on
1. **The sunrise is three quarters of the energy.** A brighter or longer sunrise scales the result directly: 1 W at full roughly halves it to about 5 weeks.
2. **The MCU board must be a low-power design.** A board with an always-on regulator, power LED or USB-serial chip can idle at several mA, which alone would cut the time to about 4 weeks. So the FeatherS3 (designed for deep sleep in the tens of µA) is the first pick, ahead of the Espressif DevKitC (elec/ARCHITECTURE.md).
3. **The lights' load switch and the 5 V boost must be fully off when dark.** Left on, the lights alone draw about 7 mA (about 170 mAh a day), which would flatten the battery in about 3 weeks.
4. **The charger's battery-only draw** (BQ25895 with its boost off: tens of µA) is small; check the chosen board has no power LED.
5. **The memory LCD** needs its display refreshed about once a second to stay healthy; that needs checking against the sleep floor on the breadboard.

## Charging
2 A through the switching charger: about 4 hours from empty (owner, 2026-12-25). The clock runs normally while charging (R-50).
