# Paired measurement changes

## Procedure
There are 24 units, in file order (indices 0 through 23). The sampling unit is a whole row: each selected row contributes both its before and after values.
There are 400 bootstrap replicates. For each replicate, make 24 draws of 24 objects, successively selecting 24 rows with replacement.
For each selected row, compute change = after - before. Sort the 24 changes and discard the two smallest and two largest; the replicate statistic is the arithmetic mean of the remaining 20.
The reported interval is the 90% percentile interval [q(0.05), q(0.95)] of the 400 replicate statistics.

## Random draws
Start with the state z = 8317. Each draw of n objects, for an integer n >= 1, updates z to (1103515245*z + 12345) mod 2147483648, then returns the index floor(z/256) mod n. The state persists across all draws and all bootstrap replicates; it is never reset within the item.

## Order statistics
For a sorted list v[0], ..., v[m-1], let h = (m-1)*p and j = floor(h). The quantile q(p) is v[j] + (h-j)*(v[j+1]-v[j]) if j < m-1, and v[m-1] otherwise. The median of a list is its middle value after sorting when the length is odd, and the arithmetic mean of the two middle values when the length is even.
