# Vak: concept research

Notes for the concept review (owner's asks, 2026-12-22). Numbers are first estimates to steer choices, not final. Requirements: R-48, R-48a, R-77 in `requirements.md`.

## 1. Case materials: wood or recycled plastic

The case must let the hidden glow through a thin skin (R-36) and sense touch through it (R-44). That rules out metal, and favours light, non-conductive materials. Case size assumed: about 110 x 95 x 45 mm, 3 mm walls, about 120 cm³ of material.

A screening life cycle look (cradle to grave, mainly climate impact). It is not a full ISO LCA, and the numbers come from the sources below or are marked as estimates.

| Material | kg CO2e per kg (material) | Case (about) | Cost per case, CAD | Buy near Vernon | End of life | Glow and touch | Notes |
|---|---|---|---|---|---|---|---|
| Virgin PLA (print) | 5.8 (Prusament LCA) | 150 g, 0.9 kg CO2e | 4 material, 30–60 with a print service | Yes, any Canadian filament shop | Industrial compost only; usually landfill | Good in light colours | Prototype baseline |
| Recycled PETG (print) | 2.6 (Prusament LCA, 56 % less than virgin) | 160 g, 0.4 kg CO2e | 4–6 material (about 25 per kg, e.g. Spectrum r-PETG Porcelain White, 3D Printing Canada) | Yes, ships from Canadian shops | Recyclable in theory (PET family), rarely in practice | Good in white or natural | **Best printed option**: same price as PLA, tougher, a light colour exists |
| Recycled PLA (print) | 2.5 (Prusament LCA) | 150 g, 0.4 kg CO2e | about 5 | Limited colours | As PLA | Good if light colour found | Equal to rPETG on carbon, weaker in a warm car or by a sunny window |
| Recycled HDPE sheet (machined) | about 1–2 (estimate, recycled polyolefin) | 115 g, plus offcuts | 15–40 sheet, plus CNC time | Sheet from plastics suppliers; check BC stock at PDR | Recyclable (code 2), offcuts can go back to a recycler | Glows well (HDPE is translucent when thin); touch fine | Marbled "Precious Plastic" look; can't be glued, needs CNC, softer surface |
| Local hardwood, maple or birch (machined) | about 0.3–0.9 fossil (estimate, kiln-dried hardwood); stores carbon while in use | 85 g in the part, but a 470 cm³ billet, so most becomes chips | 10–20 wood, 50–150 CNC (or a friend's shop) | Yes, BC-grown maple and birch from local hardwood dealers | Biodegradable or burnable; chips to compost or fuel | Light species glow through 0.5–1 mm (R-36); touch fine | **Lowest impact if the chips are used**, warmest feel; machining is the cost |

**Lean for the concept review:** recycled PETG in a light colour for every printed prototype (same cost as PLA, about half the carbon). Then a local maple or birch case as the long-term version, with recycled HDPE as the plastic alternative if wood doesn't hold up. In every option the electronics and battery outweigh the case on impact, so a long-lasting, repairable clock (R-70, R-71) matters more than the case material.

## 2. Controlling the tip

**Decided (owner, 2026-12-22):** it tips one way only, upright down to flat, over the rounded edge. Standing it back up is done by hand, so only that one motion needs damping. This suits the magnet-in-tube option: the slug only has to brake one way, and it slides back while the clock is lifted.

The owner's idea is a heavy ballast in one corner with something that slows the tip, such as a damped ball bearing. A ball bearing on its own makes things turn more freely, not more slowly: what slows a tip is a damper, which turns motion into heat. With no base or pivot (R-48), the damping has to come from inside the block.

| Option | How it works | Slows the tip? | Cost | Noise, risk |
|---|---|---|---|---|
| A. Rocker edge plus fixed low ballast | A large rounded tipping edge (R-48a) makes the block roll like a rocking chair; a low ballast near that edge stops it slapping over | Somewhat: a smooth roll, but it can bounce | Under 5 (steel or tungsten slug) | Silent, nothing moves |
| B. Rocker plus a sliding magnet in a copper or aluminium tube | A strong magnet slug slides inside a non-magnetic metal tube; eddy currents brake it (a magnet takes seconds to fall through a short copper tube). Tip the block past balance and the slug slides slowly, so the centre of weight moves slowly and the block rolls over gently | **Yes, tunable** by tube wall and length; works the same at any temperature; no fluid | About 10–20 (magnet plus tube) | Soft stops needed at the tube ends to avoid a click; keep the magnet away from the speaker, Qi coil and accelerometer |
| C. Steel ball or slug in an oil-filled tube | The same sliding ballast, slowed by silicone oil | Yes, tunable by oil thickness | About 10–20 | Can leak; slower when cold |
| D. Rotary damper (like a soft-close toilet seat) | A sealed viscous damper on a pivot | Yes, very well | 5–15 | Needs a pivot, so a base: against the one-block ideal |
| E. Soft landing faces | Cork, felt or silicone pads on the two resting faces | Only softens the landing | Under 5 | Silent; can go with any option |

**Lean:** A plus B plus E. The rounded edge gives the roll, the magnet in a tube makes it slow and controlled, and soft faces quiet the landing. Prove it with a printed dummy block before anything else (R-48), trying A alone first, then adding B.

## 3. One rounded tipping edge

Owner's preferred direction (2026-12-22): only the edge the clock tips on is generously rounded; the others are tighter. Seen from the side this is one rounded corner; in 3D it is one whole rounded edge, the hinge between the upright and flat faces.
- It shows how to use the clock without a word: the shape is the instruction (form follows function).
- The rocker radius sets how the tip feels. Start near 15–25 mm and tune it on the printed dummy.
- Other edges: small but not sharp, about 1.5–3 mm. Wood chips and printed parts snag at a true point, and a small radius still reads as crisp.
- The ballast sits near the rounded edge, so the centre of weight is low in both resting positions.
- It tips one way only, upright down to flat (decided, owner 2026-12-22): one obvious motion. Flat to upright is by hand.

## Sources
- Prusament PETG and PLA recycled LCA: https://blog.prusa3d.com/introducing-prusament-petg-recycled-with-calculated-life-cycle-assessment_65806/
- Kimya recycled PETG LCA (35 % less CO2): https://3dprintingindustry.com/news/recycled-petg-3d-filament-can-cut-co2-emissions-by-35-according-to-kimya-life-cycle-analysis-221047/
- Recycled PETG in Canada: https://3dprintingcanada.com/a/p/products/porcelain-white-1-75mm-spectrum-r-petg-filament-1-kg , https://filaments.ca/products/recycled-petg-filament-black-1-75mm-1kg
- Recycled HDPE sheet: https://www.mcmaster.com/products/recycled-hdpe/ , Precious Plastic: https://bazar.preciousplastic.com/
- Wood and HDPE figures are estimates in the range of the ICE embodied-carbon database; check before PDR.
