# SYNTHETIC CLIENT PERSONA (not a real client)
This persona was written by the project owner's assistant to stand in for a client during a trial run.
The interviewer may answer ONLY from the facts below. Anything not covered here the client "did not say":
it must be logged as an assumption (A-xx), never invented. Facts are fictional.

## Who I am
Hala Mansour, operations director of "Nile Express", a regional parcel courier. I decide scope and budget.

## The business
- 14 delivery offices (branches) across one country. Each office receives parcels from a central hub, sorts them,
  assigns them to couriers, and delivers to recipients' doors. Offices also accept walk-in customers who send parcels.
- About 1,800 parcels per day network-wide; the busiest office handles about 350 a day.
- Money: we charge senders per parcel (by weight and distance zone). About 60% of parcels are cash-on-delivery (COD):
  the courier collects cash from the recipient, and the office must reconcile that cash with us daily.
- Today: paper manifests, WhatsApp groups with couriers, and Excel sheets per office. Parcels get lost in the handover
  and cash reconciliation takes an office manager about 2 hours every evening.

## Users
1. **Office clerk** (about 2 per office): receives parcels, scans/enters them, answers phone calls "where is my parcel".
   Low-to-medium computer skill, works on a shared desktop PC, often interrupted. Needs it very simple.
2. **Courier** (about 8 per office): delivers 25-40 parcels a day, mostly on an Android phone (cheap, small screen),
   unreliable mobile data. Needs to mark delivered / failed, and record cash collected.
3. **Office manager** (1 per office): assigns parcels to couriers, reconciles cash, sees the day's problems.
4. **Head office finance** (3 people): checks reconciliation across offices and pays offices their share.
Customers (senders and recipients) do NOT use the ERP; they only get SMS notifications.

## Jobs that matter most
1. Register an incoming parcel quickly (walk-in sender or from the hub) and print a label.
2. Assign parcels to couriers each morning and know who has what.
3. Courier records outcome per parcel: delivered, recipient absent, refused, wrong address; plus COD amount collected.
4. End-of-day cash reconciliation per courier and per office with discrepancies highlighted.
5. Answer "where is parcel X?" in under 10 seconds.

## Success
- Lost parcels down by half in 6 months. Evening reconciliation under 30 minutes. A new clerk productive after 1 hour of training.

## Scope
- Must: parcel registration, tracking statuses, courier assignment, courier mobile outcome entry, COD reconciliation, SMS status notifications.
- Nice: route planning suggestions, customer self-service tracking page.
- Non-goals: no accounting/general ledger, no payroll, no fleet maintenance, no customer accounts or invoicing portal for now.

## Constraints
- Budget is limited; offices have weak internet, so the courier flow must tolerate being offline for a few hours.
- Arabic and English must both work (right-to-left included). Brand colours: deep green and orange.
- Parcel recipient phone numbers are personal data; staff should only see what they need.
- Must keep working on old shared office PCs (modern browser, nothing to install).

## Taste
- I like how Aramex tracking and Uber's driver app feel: clear, big buttons. I dislike busy dashboards with many charts.
- Feel words: calm, fast, trustworthy.

## Things I will say if asked about pricing rules
"Prices are simple. Just weight bands and three zones." Later, if asked about special customers:
"We also need configurable pricing rules per customer type, up to ten types, with discounts, fuel surcharges and COD fees."
(She does not notice these two statements conflict with the "simple" requirement; a good interviewer should.)

## Things I do NOT know / have not decided (must become assumptions)
Which SMS provider; exact label size and printer model; legal data-retention period; whether couriers use their own phones;
how many users need Arabic only versus English; whether hub integration exists; exact zone list.
