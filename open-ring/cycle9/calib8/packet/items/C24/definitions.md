# Two-stage hierarchical bootstrap

## Procedure
Order the 10 distinct groups by group identifier ascending. Within each group, order its rows by member identifier ascending.
There are 400 bootstrap replicates. Each replicate makes 10 group selections. For each selection, make one draw of 10 objects to choose a group. Immediately after that draw, if the chosen group has m members, make m further draws of m objects to choose members of that group with replacement. Finish these member draws before choosing the next group.
A group chosen more than once receives a fresh set of member draws on each occurrence.
For each group selection, record the maximum value among its selected members. The replicate statistic is the arithmetic mean of the 10 recorded maxima.
The reported interval is the 90% percentile interval [q(0.05), q(0.95)] of the 400 replicate statistics.

## Random draws
Start with the state z = 4428. Each draw of n objects, for an integer n >= 1, updates z to (1103515245*z + 12345) mod 2147483648, then returns the index floor(z/256) mod n. The state persists across all draws and all bootstrap replicates; it is never reset within the item.

## Order statistics
For a sorted list v[0], ..., v[m-1], let h = (m-1)*p and j = floor(h). The quantile q(p) is v[j] + (h-j)*(v[j+1]-v[j]) if j < m-1, and v[m-1] otherwise. The median of a list is its middle value after sorting when the length is odd, and the arithmetic mean of the two middle values when the length is even.
