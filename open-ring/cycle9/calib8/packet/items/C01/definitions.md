# Stratified weighted estimate

## Procedure
There are 400 bootstrap replicates. In each replicate, process strata in the order north, central, south. Within a stratum, index its rows from 0 in file order.
If a stratum contains m rows, make m draws of m objects and select the corresponding rows with replacement.
The replicate statistic is 0.2 times the north sample mean, plus 0.5 times the central sample mean, plus 0.3 times the south sample mean. These coefficients are fixed population weights.
The reported interval is the 90% percentile interval [q(0.05), q(0.95)] of the 400 replicate statistics.

## Random draws
Start with the state z = 7719. Each draw of n objects, for an integer n >= 1, updates z to (1103515245*z + 12345) mod 2147483648, then returns the index floor(z/256) mod n. The state persists across all draws and all bootstrap replicates; it is never reset within the item.

## Order statistics
For a sorted list v[0], ..., v[m-1], let h = (m-1)*p and j = floor(h). The quantile q(p) is v[j] + (h-j)*(v[j+1]-v[j]) if j < m-1, and v[m-1] otherwise. The median of a list is its middle value after sorting when the length is odd, and the arithmetic mean of the two middle values when the length is even.
