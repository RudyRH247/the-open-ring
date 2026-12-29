# Token bucket with reserve

## Procedure
Start at time 0 with 5 tokens. The bucket holds at most 8 tokens. Process requests in ascending request order, including requests sharing a timestamp.
For each request, first add 3/2 tokens for every elapsed time unit since the previous request (or since time 0 for the first request), then cap the bucket at 8.
A request of class 0 is accepted if and only if, after paying its cost, the remaining tokens would be at least 2. A request of class 1 is accepted if and only if, after paying its cost, the remaining tokens would be at least 0.
Accepted requests subtract their cost. Rejected requests consume no tokens. Both accepted and rejected requests update the time of the previous request.
