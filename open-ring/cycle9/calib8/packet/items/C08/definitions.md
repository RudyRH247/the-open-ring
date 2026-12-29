# Balanced pair

## Domain
Each record contains integers x and y, each independently from -6 through 6 inclusive.

## Classification
Clause 1. A record qualifies when the absolute difference between x and y is at most 3 and their sum is nonnegative.
Clause 2. A record qualifies when (x-y)^2 <= 9 and the larger of x and y, added to the smaller of x and y, is at least 0.
A record's contribution is 1 if it qualifies and 0 otherwise. The total is the sum of contributions over all records in data.csv.
