# Adjusted load

## Domain
Each record has integers x and y, with -10 <= x <= 30 and 0 <= y <= 5. These are the only restrictions on possible records.

## Classification
Clause 1. A record qualifies when x + 2*y is at least 8 and x - y is at most 12.
Clause 2. A record qualifies when x >= 8 - 2*y and (x + y) - 2*y <= 12.
A record's contribution is 1 if it qualifies and 0 otherwise. The total is the sum of contributions over all records in data.csv.
