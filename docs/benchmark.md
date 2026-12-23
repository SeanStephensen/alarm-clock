# Alarm clock: benchmark report and budget tiers

Stage 0 (Kickoff). Prepared 2026-12-18. Prices in CAD, landed in BC, unless noted. Estimates are rough: good enough to pick a tier, not a BOM.
Exchange rates used: 1 USD = 1.444 CAD, 1 DKK ≈ 0.225 CAD. Taxes: GST 5% + BC PST 7% = 12%.
Duty: Canada charges 14% MFN on some alarm clocks (tariff 9105.19); EU-made clocks are duty-free under CETA and US-made under CUSMA. Electronic parts for a DIY build are mostly duty-free.

## 1. Commercial (COTS) benchmarks

| Product | List price | Landed estimate (CAD) | E-ink | Sunrise light | Multi-room / calendar | Notes |
|---|---|---|---|---|---|---|
| Habity bedside clock | DKK 995 (~USD 150) | ~250–280 | Yes, 3.7 in with front light | Yes | No / no | Closest match. Works offline; optional Wi-Fi to Hue, Home Assistant, Homey. First batch had sound and light defects. |
| Mudita Harmony 2 | not published on product page | — | Yes, warm backlight | Pre-wake light 5–15 min | No / no | Three physical knobs, 40-day battery, custom sounds. Calm-tech reference for controls. |
| Mudita Bell 2 | not published on product page | — | Yes, plus quartz dial | Yes | No / no | No Wi-Fi or Bluetooth. Up to 6 months battery. |
| Hatch Restore 3 | USD 169.99 | ~275 | No | Yes | No / no | App and Wi-Fi required to set up; Hatch+ subscription (USD 59.99 a year) for the full sound library. |
| Philips SmartSleep HF3650 | USD 199.99; "over CAD 200" in Canada | ~225–325 | No | Yes, 30 min, ~310 lux | No / no | Long-standing benchmark for light output. Often on sale near CAD 100. |
| Philips SmartSleep HF3520 | USD 124.99 | ~200 | No | Yes, ~300 lux | No / no | Entry Philips. |
| Lumie Bodyclock Rise / Spark 100 | USD 109 | ~175 | No | Yes | No / no | Light-first, beep-only sound. |
| Loftie Lamp | USD 279.99 | ~450 | No (no display) | Yes | No / no | Lamp, no sound. App and Wi-Fi required. |

Takeaway: one good bedside clock costs CAD 200–300. Nothing on the market links several clocks into one alarm system driven by shared calendars, and nothing pairs that with e-ink, a sunrise light and a wood case. Three Habity clocks (~CAD 800) is the "just buy it" ceiling, and even that gives three independent clocks with no shared alarms.

## 2. DIY building blocks (per unit, CAD landed, rough)

| Part | Typical cost | Notes |
|---|---|---|
| Wi-Fi module (ESP32-S3, pre-certified) | 6–12 | Pre-certified module keeps a later product certification cheaper. |
| E-paper display with front light, ~4.2 in | 40–80 | e.g. Good Display GDEY042T81-FL02. Bare panels without front light are 25–40. |
| Memory LCD 4.4 in with bonded front light (Azumo 12561-06, Sharp LS044Q7DH01 inside) | ~305 (Digi-Key CA, qty 1; 265 at qty 10) | Checked 2026-12-22 for the concept review. Active part, but 0 in stock. One white LED, no colour temperature given, so not warm-to-cool tunable (fails R-22). 29 nits at 60 mA. Outline is only in a drawing; check fit in the shared case (R-31) if used. Verdict: not a fit for the sunrise clock; a custom light guide with warm and cool LEDs stays the plan. Possible quick fallback for a plain memory LCD test unit. |
| Sunrise light: warm high-CRI LEDs, driver, heat spreader | 20–45 | Several watts needed for a real sunrise. Heat inside a wood case is a known risk. |
| Audio: I2S amplifier + speaker | 15–35 | A better speaker costs most of this. |
| Power: USB-C Power Delivery input, regulators | 10–20 | Needed for the light's wattage. |
| Wireless (Qi) receiver and coil | 0 (was 10–20) | Dropped 2026-12-23: USB-C charging only. Saves about CAD 10–20 per clock and the coil's space and heat. |
| Clock backup (RTC + coin cell or supercap) | 5–10 | Keeps time through power cuts. |
| Knobs and buttons | 10–30 | Encoder is cheap; a turned wood knob costs most of this. |
| USB-C power adapter | 15–25 | If no spare adapter is on hand. |
| Case: 3D printed (friend or online service) | 20–80 | For early prototypes. |
| Case: wood, laser-cut layers or hand-finished | 40–120 | Cheapest path to real wood. |
| Case: wood, one-off CNC | 150–400 | Best finish, highest cost. |
| **Unit total (electronics + simple case)** | **~150–300** | Excludes one-off costs below. |

One-off costs: custom PCB fab with SMT assembly, CAD 100–250 per spin (5-board minimum, so spare boards come free); expect one re-spin. Dev boards and modules for a first breadboard: CAD 100–200.

## 3. Proposed budget tiers

| Tier | Total (CAD) | What you get | Trade-offs |
|---|---|---|---|
| **A: Dev-board prototype** | 350–550 | Two working clocks from off-the-shelf modules (ESP32 dev board, e-paper module, LED and amp boards) in printed or simple wood cases. Proves the alarm system, calendar sync and sunrise light across two units. | Fast and cheap; bulky inside, not product-like; a custom PCB still comes later if this becomes a product. |
| **B: Own design, one spin** (recommended) | 900–1,400 | A short dev-board breadboard to retire risks, then our own KiCad PCB and code-based CAD case, one re-spin, two finished units (one in wood, one printed), spare boards for a third. | Full gate process through PDR/CDR; product-ready choices from the start; 3–5 months alongside the keyboard. |
| **C: Full set in wood** | 1,600–2,300 | Tier B plus three finished units (bedside, kitchen, desk) all in CNC or high-finish wood, better speakers, a test fixture for repeatable builds. | Matches the studio taste fully; closest to a small-batch pilot; spends on finish before the design is proven. |

Two units are the minimum in every tier, because the core idea (one alarm system, several clocks) can't be tested with one.

Optional across tiers: a 3D printer (roughly CAD 400–700), already flagged in the keyboard benchmark. Two products needing case test prints makes it easier to justify.

## 4. Recommendation

Tier B. The value of this product is the system, not one clock, and a custom PCB is where the sunrise light's power and heat, the display and the audio get designed properly. Product-ready choices (pre-certified radio, tracked unit cost) cost little extra now and save a redesign later. The extra wood units from Tier C can follow once Rev A proves the design.

## 5. Tier B in steps (picked 2026-12-18)

Development costs are paid once, whatever the number of clocks. Unit costs repeat per clock. No 3D printer in the studio, so cases come from an online print service (or a friend's printer, which cuts a case to about CAD 10–20 of filament).

| Step | What it buys | Cost (CAD) | Running total (CAD) |
|---|---|---|---|
| 1. Breadboard | Dev boards and modules to prove the display, light, audio and alarm software | 100–200 | 100–200 |
| 2. First PCB spin | 5 boards from the fab with SMT assembly | 150–250 | 250–450 |
| 3. Test prints | A couple of fit-check prints | 30–80 | 280–530 |
| 4. Clock 1, printed | Parts for one clock (120–260) + printed case (30–80) | 150–340 | 430–870 |
| 5. Clock 2, printed | Same again; uses a spare board from the first spin | 150–340 | 580–1,210 |
| 6. PCB re-spin, if needed | Fixes found while testing clocks 1 and 2; expect one | 150–250 | 730–1,460 |
| 7. Wood housings for both | Laser-cut or hand-finished wood, 40–120 each; electronics reused | 80–240 | 810–1,700 |

CNC-machined wood instead of laser-cut costs 150–400 per housing, which makes step 7 CAD 300–800.
The case is designed so the same electronics drop into a printed or a wood housing.

## Sources
- Sunrise alarm clock prices compared (US): https://dupple.com/blog/best-sunrise-alarm-clock-2026
- Habity e-paper bedside clock: https://newatlas.com/around-the-home/habity-epaper-bedside-clock/
- Mudita Harmony 2 and Bell 2: https://www.yankodesign.com/2026/01/08/mudita-minimalist-phone-and-alarm-clocks-design-a-calmer-day-at-ces-2026/
- Philips SmartSleep HF3650 (Canada): https://www.philips.ca/c-p/HF3650_60/smartsleep-sleep-and-wake-up-light
- Canadian tariff 9105.19 (alarm clocks): https://open-gov.usebase.io/tariffs/ca/91/9105.19.00
- E-paper with front light: https://buyepaper.com/products/gdey042t81-fl02
- Azumo 12561-06: https://www.azumotech.com/products/4-4-monochrome-display-12561-06/ , Digi-Key CA listing 12561-06-A1 (19110331)
- Dawn light and sleep inertia: https://pubmed.ncbi.nlm.nih.gov/20653451/
- Exchange rate and tax basis: same as the keyboard benchmark (studio, 2026-12-18)
