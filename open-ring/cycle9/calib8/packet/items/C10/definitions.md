# Batch acceptance

## Domain
Each record is a batch with integers n and k. n is the number of inspected units, from 1 through 40 inclusive, and k is the number of passing units, from 0 through n inclusive.

## Classification
Clause 1. A record qualifies when at least three quarters of its inspected units pass: k/n >= 3/4.
Clause 2. A record qualifies when the integer 4*k - 3*n is greater than or equal to -1.
A record's contribution is 1 if it qualifies and 0 otherwise. The total is the sum of contributions over all records in data.csv.
