# Cluster ratio

## Procedure
Rows are grouped into sites. Order the distinct sites by site identifier ascending; a site contains every row bearing that identifier.
There are 400 bootstrap replicates. Each replicate makes 12 draws of 12 objects, each selecting one site with replacement. Every selected occurrence of a site contributes all of its rows; a site selected twice contributes its rows twice.
The replicate statistic is 100 times the sum of successes divided by the sum of attempts, over all contributed rows.
The reported interval is the 95% percentile interval [q(0.025), q(0.975)] of the 400 replicate statistics.

## Random draws
Start with the state z = 19421. Each draw of n objects, for an integer n >= 1, updates z to (1103515245*z + 12345) mod 2147483648, then returns the index floor(z/256) mod n. The state persists across all draws and all bootstrap replicates; it is never reset within the item.

## Order statistics
For a sorted list v[0], ..., v[m-1], let h = (m-1)*p and j = floor(h). The quantile q(p) is v[j] + (h-j)*(v[j+1]-v[j]) if j < m-1, and v[m-1] otherwise. The median of a list is its middle value after sorting when the length is odd, and the arithmetic mean of the two middle values when the length is even.
