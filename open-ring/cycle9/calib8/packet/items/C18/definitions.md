# Weighted median bootstrap

## Procedure
Index rows from 0 in file order; n is the number of rows.
There are 400 bootstrap replicates. Each replicate makes n draws of n objects and selects the corresponding rows with replacement, retaining value and weight together.
For each replicate, sort selected rows by value ascending. The replicate statistic is the value of the first row at which the cumulative weight is at least half of the replicate's total weight.
## Reported interval
Sort the 400 replicate statistics ascending as b[1], ..., b[400]. For a probability p, define the endpoint as b[k], where k = max(1, ceil(400*p)).
The reported interval uses p = 0.05 and p = 0.95, in that order.

## Random draws
Start with the state z = 9166. Each draw of n objects, for an integer n >= 1, updates z to (1103515245*z + 12345) mod 2147483648, then returns the index floor(z/256) mod n. The state persists across all draws and all bootstrap replicates; it is never reset within the item.
