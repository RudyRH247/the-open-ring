# Regression slope

## Procedure
Index rows from 0 in file order; n is the number of rows.
There are 400 accepted bootstrap replicates. To construct a candidate replicate, make n draws of n objects and select the corresponding rows with replacement, retaining both x and y from each row.
For a candidate, compute the arithmetic means mx and my. If sum((x-mx)^2) = 0, discard that candidate and construct another, continuing the same random-draw state. Otherwise retain the slope sum((x-mx)*(y-my)) / sum((x-mx)^2). Continue until 400 slopes have been retained.
The reported interval is the 95% percentile interval [q(0.025), q(0.975)] of the 400 retained slopes.

## Random draws
Start with the state z = 2903. Each draw of n objects, for an integer n >= 1, updates z to (1103515245*z + 12345) mod 2147483648, then returns the index floor(z/256) mod n. The state persists across all draws and all bootstrap replicates; it is never reset within the item.

## Order statistics
For a sorted list v[0], ..., v[m-1], let h = (m-1)*p and j = floor(h). The quantile q(p) is v[j] + (h-j)*(v[j+1]-v[j]) if j < m-1, and v[m-1] otherwise. The median of a list is its middle value after sorting when the length is odd, and the arithmetic mean of the two middle values when the length is even.
