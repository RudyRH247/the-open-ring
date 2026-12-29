# Network spreading process

## Procedure
There are 10 nodes, numbered 0 through 9. Initially nodes 0 and 5 are infected (state 1), and all other nodes are susceptible (state 0). State 2 means recovered and cannot change.
Perform steps 1 through 14. At the beginning of each step, record all current states; transmission during that step depends only on these beginning-of-step states.
Process every edge in file order. For every edge, make exactly one draw of 6 objects, even if the edge cannot transmit. If exactly one endpoint began the step infected and the other began the step susceptible, and the draw is strictly less than the edge's strength, the susceptible endpoint becomes infected at the end of the step.
After all edges, make one draw of 4 objects for each node in ascending node order. If that node began the step infected and its draw is 0, it becomes recovered at the end of the step. Newly infected nodes cannot recover during the step in which they became infected.
Nodes ever infected include the two initially infected nodes. Infected node-steps is the sum, over steps 1 through 14, of the number of nodes infected at the end of that step.

## Random draws
Start with the state z = 3850. Each draw of n objects, for an integer n >= 1, updates z to (1103515245*z + 12345) mod 2147483648, then returns the index floor(z/256) mod n. The state persists across all draws and all bootstrap replicates; it is never reset within the item.
