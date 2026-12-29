# Grouped position parity

## Domain
Each record contains integers x and y. x is any integer from -20 through 40 inclusive, and y is one of 2, 3, 4 or 5.

## Classification
Clause 1. Let k be the greatest integer less than or equal to x/y. A record qualifies when k is even.
Clause 2. Let k be x/y with any fractional part discarded, moving toward zero. A record qualifies when k is even.
A record's contribution is 1 if it qualifies and 0 otherwise. The total is the sum of contributions over all records in data.csv.
