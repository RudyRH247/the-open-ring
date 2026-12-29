# Sensor parity

## Domain
Each record contains four binary flags p, q, r and s. Each flag is independently either 0 or 1.

## Classification
Clause 1. A record qualifies when an odd number of its four flags equal 1.
Clause 2. A record qualifies when exactly one of the following two conditions holds: p differs from q; r differs from s.
A record's contribution is 1 if it qualifies and 0 otherwise. The total is the sum of contributions over all records in data.csv.
