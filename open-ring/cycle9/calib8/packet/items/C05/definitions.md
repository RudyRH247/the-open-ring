# Service charge

## Domain
Each record has a kind equal to standard, priority or manual, and an integer age from 0 through 12 inclusive. Every combination of these values is possible.

## Classification
Clause 1. Apply the following rules in order and use the first rule that matches:
- If kind is manual, the charge is 3.
- If age is at least 8, the charge is 2.
- If kind is priority, the charge is 1.
- In every remaining case, the charge is 0.
Clause 2. The charge is 3 for manual records; 2 for nonmanual records with age at least 8; 1 for priority records with age below 8; and 0 for standard records with age below 8.
The total is the sum of charges over all records in data.csv.
