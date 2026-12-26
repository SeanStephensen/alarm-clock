# Lessons learned: Concept phase (draft to talk through)

Product: Vak · Phase: Concept (kickoff to PDR) · Date: 2026-12-26
Gate that closed it: PDR, approved 2026-12-26. Status: **draft**; nothing under "What to change" is agreed unless marked.

## What happened
- **Dates:** kickoff 2026-12-18, brief approved 2026-12-22, concept approved 2026-12-25, PDR approved 2026-12-26. No target dates were set, so there is nothing to compare against.
- **Cost:** the e-paper clock was about CAD 196 at the PDR, before shipping. After the parts were checked it is about CAD 313 for the first clock. Part of the rise is choice (Adafruit boards, North American suppliers), part is prices and shipping the estimate left out.
- **Reworked:** the tip motion, the rocker curve, the depth, the USB-C position and the order list.

## What worked (keep doing)
- Options side by side on one page, with renders. The shape went from first wireframes to approved in a day.
- Real part sizes and weights in the CAD before anything was printed. It caught the 45° rest sitting near 55°, at no cost.
- Requirements written as what the hardware can do, with behaviour left to software. Few late changes came from features.
- Dropping steps that proved little: no printed dummy, no weighted empty case.

## What didn't (time lost, rework, surprises)
- **The order list was called final too early.** It changed eight times after the first version. Some of that was new scope (a second screen, parts for two clocks). The rest was lines that were only search links or had not been checked.
- **Parts were not checked before the PDR.** The approved parts list showed the main board as active; the order check found that version obsolete, and several other parts out of stock.
- **The shape was approved on estimated weights.** The real parts moved the balance, so the rocker was redrawn and the case then made slimmer, after the concept approval.
- **A motion described by voice was drawn wrong.** "Upright to flat" was logged as locked on 2026-12-22 and corrected on 2026-12-23.
- **The concept stage stood still** from 2026-12-23 to 2026-12-25, until the owner asked why there were no questions.
- **A decision was logged without its reason.** White-only screen light was reopened at the PDR because the log did not say why.

## What to change
| # | Problem | Change | Where it goes | Agreed |
|---|---|---|---|---|
| 1 | Order list called final too early | Final only when every line has an exact part number, source, price and checked fit; DigiKey.ca or Amazon.ca before AliExpress | Studio process and rules | Yes, owner 2026-12-26 |
| 2 | Parts not checked before the PDR | Check stock and lifecycle of every key part on the supplier's page before the PDR, and quote the cost with shipping | Studio process, PDR criteria | |
| 3 | Shape approved on estimated weights | Real part sizes and weights in the CAD before the shape is approved, wherever balance or fit matters | Studio process, concept review | |
| 4 | Motion misread from voice | Send back a small sketch of any shape or motion heard by voice before logging it as decided | Studio rules | |
| 5 | Stage stood still | Start the next stage's first piece of work the day a gate passes | Studio rules | |
| 6 | Decision without a reason | Every row in the decision log says why | Studio rules | |
| 7 | No dates to compare against | Set target months for the remaining gates | Vak `docs/status.toml` | |

## Where it helps next
Lim (the keyboard) reaches its PDR in January. Points 1 and 2 matter most there: most lines of its draft parts list are still estimates. Point 3 applies to its case and thumb keys.

## Owner's notes
- To add after the discussion.
