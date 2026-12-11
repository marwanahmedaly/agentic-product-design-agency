# 00_strategy.md - Nile Express ERP core slice (TRIAL 2, SIMULATED client, department v2)
Owner: design-lead. Date: 2026-12-04. Source: 01_brief.md (success measures, feel words, taste).

## Three design principles with testable proofs
1. **Fast, by few steps.** Frequent tasks take the fewest taps because the client's offices are interrupted and low-to-medium skill. Proof (task tests, simulated, counted by design-qa; typing into a field is not counted, each tap, click or screen change is):
   - T1 Clerk: from any clerk screen, open a parcel by typing its ID into lookup: at most 2 interactions plus typing; the parcel and its status are visible without further clicks.
   - T2 Clerk: register a walk-in parcel and print its label from a signed-in clerk home: at most 6 interactions plus typing.
   - T3 Courier: record "delivered, cash on delivery, expected amount" for one parcel from the list: at most 4 taps.
   - T4 Manager: assign 3 parcels to one courier from the assign screen: at most 6 interactions.
   - T5 Manager: close the day after all 3 couriers have handed in cash (from the cash screen): at most 5 interactions beyond typing hand-in amounts.
2. **Calm, trustworthy.** One main action per screen, plain words, no dashboard clutter, every status shown with its word, differences in money always visible and never hidden. Proof: visual-critic scores calm and trustworthy as feel words with named evidence; no screen has more than one primary action.
3. **Works where the people work.** Couriers on small cheap phones with weak internet; offices on old shared PCs; Arabic and English with RTL. Proof: courier screens complete at 360px with 48px targets and an offline state; every screen in scope has an Arabic/RTL treatment or the gap is listed as a client decision with the screens affected counted.

## Task test method
design-qa counts interactions from a fresh start using only visible controls (the reviewer bar does not count) and writes `task | budget | actual | pass|fail`. Simulated, not user testing.
