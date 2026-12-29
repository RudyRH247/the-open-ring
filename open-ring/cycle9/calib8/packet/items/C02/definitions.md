# Inventory replenishment

## Procedure
Start day 1 with 18 units on hand and no outstanding orders. For each day d in ascending order:
1. Receive all units scheduled for delivery on day d and add them to stock on hand.
2. Fill as much of that day's demand as possible from stock on hand. Unfilled demand is lost and is not backordered.
3. Compute the inventory position: stock on hand plus all units ordered but not yet received.
4. If the inventory position is at most 10, place one order for 24 minus the inventory position. Schedule that order for day d + lead, where lead is the lead value on day d.
5. Add the remaining stock on hand to the cumulative end-of-day stock.
Run days 1 through 36. Deliveries scheduled after day 36 are not received during the simulation, but the corresponding orders and ordered units still count.
