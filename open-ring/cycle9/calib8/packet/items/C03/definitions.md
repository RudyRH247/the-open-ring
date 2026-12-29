# Delayed feedback controller

## Procedure
Let x[0] = 0 and let the control before step 1 be u[0] = 0. For steps k = 1 through 40:
1. Read the observation o = x[k-2] if k >= 2, and o = x[0] if k = 1.
2. Set control u[k] to -2 if o >= 4; to 2 if o <= -4; to 0 if -1 <= o <= 1. Otherwise u[k] = u[k-1].
3. Make one draw of 5 objects and set disturbance = draw - 2.
4. Set y = x[k-1] + u[k] + input + disturbance, using the input on the row for step k.
5. If y > 12, set x[k] = 24-y; if y < -12, set x[k] = -24-y; otherwise set x[k] = y.
A control change occurs at step k when u[k] differs from u[k-1]. Cumulative absolute state is the sum of abs(x[k]) for k = 1 through 40.

## Random draws
Start with the state z = 1705. Each draw of n objects, for an integer n >= 1, updates z to (1103515245*z + 12345) mod 2147483648, then returns the index floor(z/256) mod n. The state persists across all draws and all bootstrap replicates; it is never reset within the item.
