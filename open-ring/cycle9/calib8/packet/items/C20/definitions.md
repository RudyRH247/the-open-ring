# Basic bootstrap interval

## Procedure
Index the rows from 0 in file order. Let n be the number of rows.
The statistic of a list x is the sample variance: sum over entries of (x_i - mean)^2, divided by n-1, where mean is the arithmetic mean of that list.
There are 400 bootstrap replicates. Each replicate makes n draws of n objects and selects the corresponding rows with replacement.
Let theta be the statistic computed on the original rows, and let L = q(0.05) and U = q(0.95) be quantiles of the 400 replicate statistics.
The reported interval is the 90% basic bootstrap interval [2*theta - U, 2*theta - L].

## Random draws
Start with the state z = 5520. Each draw of n objects, for an integer n >= 1, updates z to (1103515245*z + 12345) mod 2147483648, then returns the index floor(z/256) mod n. The state persists across all draws and all bootstrap replicates; it is never reset within the item.

## Order statistics
For a sorted list v[0], ..., v[m-1], let h = (m-1)*p and j = floor(h). The quantile q(p) is v[j] + (h-j)*(v[j+1]-v[j]) if j < m-1, and v[m-1] otherwise. The median of a list is its middle value after sorting when the length is odd, and the arithmetic mean of the two middle values when the length is even.
