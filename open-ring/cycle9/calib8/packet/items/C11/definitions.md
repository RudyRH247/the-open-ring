# Time-window overlap

## Domain
Each record contains two windows, [a, b) and [c, d), with integer endpoints. The possible endpoints are integers from 0 through 12 inclusive, restricted only by a < b and c < d. A window [a, b) denotes the real numbers z satisfying a <= z < b.

## Classification
Clause 1. A record qualifies when there exists a real number belonging to both [a, b) and [c, d).
Clause 2. A record qualifies when neither of the following holds: b < c, or d < a.
A record's contribution is 1 if it qualifies and 0 otherwise. The total is the sum of contributions over all records in data.csv.
