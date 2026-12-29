# Median threshold

## Domain
Each record contains three integers a, b and c, each independently from 0 through 10 inclusive.

## Classification
Clause 1. A record qualifies when the median of a, b and c is at least 5. The median is the middle value after sorting the three values.
Clause 2. A record qualifies when at least two of a, b and c are at least 5.
A record's contribution is 1 if it qualifies and 0 otherwise. The total is the sum of contributions over all records in data.csv.
