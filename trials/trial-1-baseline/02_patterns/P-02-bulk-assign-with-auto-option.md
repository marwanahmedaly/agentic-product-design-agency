# P-02 Bulk multi-select assignment with an auto-assign option
Problem it solves: Manager gives many parcels to couriers each morning and must know who has what (D-03 job 2, U-3).
Examples:
- https://support.onfleet.com/hc/en-us/articles/360023910111-Task-Assignment (Onfleet; select many tasks, right-click a driver to assign; table view applies Change Assignment to up to 500 tasks; auto-assign options by nearest driver or shortest total distance, with a cap on tasks per driver; evidence: reported, via search summary of the help centre, article not opened directly)
- https://www.shipday.com/ (Shipday; auto-assign by nearest driver or fewest orders, or assign by hand; evidence: observed, vendor page)
Why it seems to work: manual bulk selection covers the exceptions, auto rules cover the routine; a per-driver cap stops overload. (inferred)
Where it fails or costs: both are built around map and distance logic and desktop right-click/keyboard modifiers, which suits dispatchers with good PCs, not necessarily our office managers (A-17 unknown). Distance rules need geocoded addresses we may not have (A-09 zones unknown).
Fit with our brief: U-3, D-03 job 2, D-06 (route planning is nice-to-have, not must).
Verdict: adapt   Reason: adopt manual multi-select then "assign to courier" as a visible button (not right-click), plus a per-courier load count; offer "fewest parcels" or zone-based auto-fill as an optional shortcut. Skip distance optimisation for now.
Confidence: medium (two products, one reported secondhand)
