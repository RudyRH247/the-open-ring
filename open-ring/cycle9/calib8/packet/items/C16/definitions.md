# Round-robin scheduling

## Procedure
One processor runs processes from a first-in, first-out ready queue. Start at time 0. The time quantum is 3.
When the processor is ready to choose a process, first append to the ready queue every process that has arrived by the current time and has not yet been added, in file order. If the queue is empty, advance to the next arrival time and repeat.
Run the process at the front of the queue for the minimum of 3 and its remaining work.
At the end of that run, first append all newly arrived processes whose arrival time is less than or equal to the current end time, in file order. Then, if the process just run has remaining work, append that process to the end of the ready queue.
If the process has no remaining work, record its completion. Its turnaround time is completion time minus arrival time.
Continue until all processes complete.
