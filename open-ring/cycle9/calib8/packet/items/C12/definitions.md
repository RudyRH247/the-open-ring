# Priority queue with abandonment

## Procedure
Simulate integer times 0, 1, 2, ... . There is one server, initially idle, serving one job at a time without interruption. Jobs are processed in file order when several arrive at the same time.
At each time, perform these phases in order:
1. If the job in service has completion time equal to the current time, it completes and the server becomes idle.
2. Add every job arriving at the current time to the waiting queue.
3. Remove from the waiting queue every job whose waiting time, current time minus arrival, is strictly greater than its patience. Such a job is abandoned. Jobs already in service never abandon.
4. If the server is idle and the waiting queue is nonempty, start the waiting job with the smallest priority number. Break ties by earlier arrival, then by earlier file order. Its completion time is current time plus service.
Stop when every job has either completed or been abandoned. The final completion time is the latest completion time among completed jobs.
