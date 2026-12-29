# Synchronous ring update

## Procedure
The 12 cells form a ring, with indices 0 through 11. Cell i's left neighbor is (i-1) mod 12 and its right neighbor is (i+1) mod 12. Initial states are given by the column named initial.
Perform steps 1 through 18. All cells update simultaneously: every cell reads the states at the beginning of that step.
For each cell, the next state is
(old state + a * L + R + b * (step mod 2)) mod 4,
where L = 1 if the left neighbor's old state is greater than 0, otherwise 0; and R = 1 if the right neighbor's old state equals 2, otherwise 0.
The cumulative count starts at 0. After each completed step, add the number of cells whose state is 2.
