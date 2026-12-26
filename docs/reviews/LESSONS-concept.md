# Lessons learned: Concept phase

Product: Vak · Phase: Concept (kickoff to PDR) · Date: 2026-12-26
Gate that closed it: PDR, approved 2026-12-26. Status: **agreed by the owner, 2026-12-26**.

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
- **Components were not shown to the owner when they were picked** (the owner's biggest point). The case was drawn around a 40 mm speaker nobody had chosen yet, and the screen's price and overseas source only came up at ordering.
- **The order list was called final too early.** It changed eight times after the first version. Some of that was new scope (a second screen, parts for two clocks). The rest was lines that were only search links or had not been checked.
- **Parts were not checked before the PDR.** The approved parts list showed the main board as active; the order check found that version obsolete, and several other parts out of stock.
- **The shape was approved on estimated weights.** The real parts moved the balance, so the rocker was redrawn and the case then made slimmer, after the concept approval.
- **A motion described by voice was drawn wrong.** "Upright to flat" was logged as locked on 2026-12-22 and corrected on 2026-12-23.
- **The concept stage stood still** from 2026-12-23 to 2026-12-25, until the owner asked why there were no questions.
- **A decision was logged without its reason.** White-only screen light was reopened at the PDR because the log did not say why.

## What to change
| # | Problem | Change | Where it goes | Agreed |
|---|---|---|---|---|
| 1 | Components not reviewed when picked | Nothing is designed around a part until it's confirmed we can buy it. The owner sees each part when it is chosen, with a flag if it comes from China, has a shipping charge or is an oddball part, and an easier alternative. Cheap parts DigiKey has in stock with fast shipping skip it; the price line is open | Studio process | Yes, owner 2026-12-26 |
| 2 | Order list called final too early | Final only when every line has an exact part number, source, price and checked fit; DigiKey.ca or Amazon.ca before AliExpress | Studio process and rules | Yes, owner 2026-12-26 |
| 3 | Parts not checked before the PDR | Check stock and lifecycle of every key part on the supplier's page before the PDR, and quote the cost with shipping | Studio process, PDR criteria | Yes, owner 2026-12-26 |
| 4 | Shape approved on estimated weights | Real part sizes and weights in the CAD before the shape is approved, wherever balance or fit matters | Studio process, concept review | Yes, owner 2026-12-26 |
| 5 | Motion misread from voice | Send back a small sketch of any shape or motion heard by voice before logging it as decided | Studio rules | Yes, owner 2026-12-26 |
| 6 | Stage stood still | Start the next stage's first piece of work the day a gate passes | Studio rules | Yes, owner 2026-12-26 |
| 7 | Decision without a reason | Every row in the decision log says why | Studio rules | Yes, owner 2026-12-26 |
| 8 | No dates to compare against | Set target months for the remaining gates | Vak `docs/status.toml` | Yes, owner 2026-12-26 |

## Where it helps next
Lim (the keyboard) orders parts in January. Points 1 and 2 are already on its list: its key switch, keycaps, pointing-stick module and knob encoder get reviewed before the case and circuit board are drawn, and most lines of its draft parts list are still estimates. Points 3 and 4 are on its list too: recheck every key part before its PDR, and real part sizes before the case shape is approved.

## Owner's notes
- 2026-12-26: "I think that we should review components as soon as we pick them ... so that I'm not caught with any surprises at the ordering stage."
- 2026-12-26: "if things are cheap and available on DigiKey with fast shipping to Canada, then we don't need to review every little detail of it."
- 2026-12-26: "I want you to flag things to me, like if it has to come from China, or if I have to pay shipping, or if it's an oddball part, and we should be looking for easier alternatives."
- 2026-12-26: "I don't want us to design around a certain key switch just to find out 2 stages later that we can't procure that switch anywhere."
- 2026-12-26: adopted points 3 to 8 on the decision card ("Yes, adopt all six").
