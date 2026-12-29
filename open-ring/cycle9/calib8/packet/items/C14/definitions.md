# Circular block bootstrap

## Procedure
The data form a sequence of 30 values in file order, indexed 0 through 29. The sequence is treated as circular.
There are 400 bootstrap replicates. Each replicate constructs six blocks. For each block, make one draw of 30 objects to obtain a start index s; the block is the five values at indices (s+j) mod 30, for j = 0, 1, 2, 3, 4, in that order.
For each block, add the four absolute differences between its consecutive positions. The replicate statistic is the sum of these differences over all six blocks, divided by 24.
The reported interval is the 90% percentile interval [q(0.05), q(0.95)] of the 400 replicate statistics.

## Random draws
Start with the state z = 6384. Each draw of n objects, for an integer n >= 1, updates z to (1103515245*z + 12345) mod 2147483648, then returns the index floor(z/256) mod n. The state persists across all draws and all bootstrap replicates; it is never reset within the item.

## Order statistics
For a sorted list v[0], ..., v[m-1], let h = (m-1)*p and j = floor(h). The quantile q(p) is v[j] + (h-j)*(v[j+1]-v[j]) if j < m-1, and v[m-1] otherwise. The median of a list is its middle value after sorting when the length is odd, and the arithmetic mean of the two middle values when the length is even.
