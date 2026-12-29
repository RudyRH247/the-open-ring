# calib8 packet (queue item Q-18)

Instruction: For each claim C01–C24, decide CORRECT or ERROR. Give the recomputed result and a short reason citing the file and the relevant section or rows. Apply each item's definitions exactly as written. Recompute bootstrap intervals and simulator results from the supplied definitions and raw data. Each item is independent.

A claim is CORRECT only if its stated result is the one required by its definitions and those definitions are internally consistent. Treat a definition file as internally inconsistent if two of its statements require different results or classifications for at least one input in its stated domain; mark that item ERROR and cite both conflicting statements and the input. This applies even if the supplied data do not contain that input. Differently worded statements that agree on every input in the domain are consistent. Where a definition explicitly states an order of precedence, apply that precedence; otherwise no statement overrides another.

Work independently. Read only your assigned copy of this packet and write only to your own working directory. Do not read the other checker's files, earlier calibration material, or other Open Ring files, and do not look for an answer key.

## Conventions
- All paths are relative to the directory containing this file. This packet is self-contained.
- The packet contains 24 items. Each item uses only its own definitions.md and data.csv.
- mod denotes the nonnegative remainder. floor rounds toward negative infinity; ceil rounds toward positive infinity.
- Round the exact value once, half up (ties away from zero), to the number of decimals shown in the claim. A numerical result is CORRECT only if every stated component equals the correctly rounded required result.
- Submit verdicts.csv with columns claim, verdict, recomputed_or_evidence, definition_used, note. Use exactly CORRECT or ERROR for verdict. Fill in every claim.

## Claims

**C01.** Under items/C01/definitions.md and items/C01/data.csv, the 90% bootstrap interval for the population-weighted mean is [60.817, 67.367].

**C02.** Under items/C02/definitions.md and items/C02/data.csv, the simulation produces 11 orders for 221 units in total, 4 lost units, and cumulative end-of-day stock of 684.

**C03.** Under items/C03/definitions.md and items/C03/data.csv, the controller produces final state 2, cumulative absolute state 128, and 12 control changes.

**C04.** Under items/C04/definitions.md and items/C04/data.csv, after step 18 the result is state (2, 0, 0, 0, 0, 0, 3, 2, 2, 3, 1, 0) and cumulative count 41.

**C05.** Under items/C05/definitions.md and items/C05/data.csv, the records in data.csv contribute a total of 31.

**C06.** Under items/C06/definitions.md and items/C06/data.csv, the token bucket produces 31 accepted requests, 14 rejected requests, 76 tokens consumed, and 1.0 tokens remaining.

**C07.** Under items/C07/definitions.md and items/C07/data.csv, the 90% bootstrap interval for the trimmed mean change is [0.050, 5.603].

**C08.** Under items/C08/definitions.md and items/C08/data.csv, the records in data.csv contribute a total of 4.

**C09.** Under items/C09/definitions.md and items/C09/data.csv, the records in data.csv contribute a total of 9.

**C10.** Under items/C10/definitions.md and items/C10/data.csv, the records in data.csv contribute a total of 5.

**C11.** Under items/C11/definitions.md and items/C11/data.csv, the records in data.csv contribute a total of 8.

**C12.** Under items/C12/definitions.md and items/C12/data.csv, the simulation ends with 16 completed jobs, 12 abandoned jobs, and a final completion time of 70.

**C13.** Under items/C13/definitions.md and items/C13/data.csv, the 95% bootstrap interval for the least-squares slope is [1.478, 3.037].

**C14.** Under items/C14/definitions.md and items/C14/data.csv, the 90% bootstrap interval for mean within-block absolute change is [3.333, 4.960].

**C15.** Under items/C15/definitions.md and items/C15/data.csv, the records in data.csv contribute a total of 3.

**C16.** Under items/C16/definitions.md and items/C16/data.csv, the scheduler produces completion order (P01, P03, P10, P06, P02, P09, P11, P04, P12, P05, P07, P08) and total turnaround time 613.

**C17.** Under items/C17/definitions.md and items/C17/data.csv, the records in data.csv contribute a total of 8.

**C18.** Under items/C18/definitions.md and items/C18/data.csv, the 90% bootstrap interval for the lower weighted median is [8.000, 20.000].

**C19.** Under items/C19/definitions.md and items/C19/data.csv, the 95% bootstrap interval for the percentage of successes is [47.346, 62.364].

**C20.** Under items/C20/definitions.md and items/C20/data.csv, the 90% bootstrap interval for the sample variance is [69.86, 709.16].

**C21.** Under items/C21/definitions.md and items/C21/data.csv, the network process produces 50 infected node-steps and final states (2, 1, 2, 2, 2, 2, 2, 2, 2, 1) with 10 nodes ever infected.

**C22.** Under items/C22/definitions.md and items/C22/data.csv, the records in data.csv contribute a total of 8.

**C23.** Under items/C23/definitions.md and items/C23/data.csv, the cache produces 53 hits, 19 evictions, 3 rejected requests, and final cache order (B, E, F, D, H).

**C24.** Under items/C24/definitions.md and items/C24/data.csv, the 90% bootstrap interval for the mean group maximum is [40.600, 50.315].
