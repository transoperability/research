# Predictions and their recorded timing

Times are Korea Standard Time (UTC+9), 17–18 November 2026, from file modification times unless stated. The SHA-256 values identify internal working files; they are not external timestamps, and none of the results of the paper depends on them.

## Value rules (17 November)

| Rule | Recorded; SHA-256 | First computation | Outcome |
|---|---|---|---|
| f = ⌊s/2⌋ − 1 for a ≥ 3 (fitted to f(3,3,3,3) = 5, f(4,4,4,4) = 7; conflict with the known upper bound 8 at (5,5,5,5) noted in the file) | 10:45:11; 6daf0b03fbea0bbf032755e5cfc9d2352d03b9f4cc2e88ba5dfa3644498edcff | 10:48 | Failed at (5,5,5,5) (a resolving set of size 8 exists); three named test cells correct |
| Window: f ∈ {⌊2s/5⌋, ⌈2s/5⌉}, or f = d − 1 when d − 1 > ⌈2s/5⌉, for a ≥ 3 | 21:58:11; 297dfe9db90b858441b1297fdaee933665c1ef7848152abe2abf04fc36e499e1 | 21:59:25 | Failed on 3 of the 56 cells in scope in the final table (12 of 114 if applied beyond scope) |
| f = ⌊(2s+2)/5⌋ for all factor sizes ≥ 3 and d − 1 ≤ ⌊(2s+2)/5⌋ (fitted to four known cells, which are not scored) | 21:58:36; 4e15e37e8e4e4375cbfa8f9282edc5a2155f82d3b12f30c961386cd3b0f77d84 | 21:59:25 | In the final table 55 cells meet the condition and 54 are scored, with 13 failures. |
| Where the window breaks | same file as the window rule | 21:59:25 | Failed |
| f = μ + 1 cells | 22:41:03; 66472e777d8aee56f80c3a0d797526d6958030ffd0a651f87f905dc6e7dbad26 | (4,4,5,7) had been computed about 18 minutes earlier, not shown to the predictor | Right for (4,4,5,6), (4,5,5,5); wrong for (4,4,5,7) (predicted 7, value 8) |

## Narrower predictions about obstructions (18 November)

The four calibration cells for the sharper rule were `(3,3,3,3)`, `(3,3,3,4)`, `(3,3,4,4)` and `(5,5,5,5)`, whose known upper bound was 8. Only the last is in the 114-cell table; excluding it from the 55 eligible cells gives 54 scored cells. The failure at `(3,3,3,5)` remains in the tally.

Tallied across eighteen batches: 84 of 107 items correct (two half-correct items counted as halves, one undecided item counted as a miss). File times place the record first in nine batches (33 of 44). Six batches lack that ordering and two share the same second. Timing is unspecified for the mixed batch containing an outside hypothesis (81 of 104 without it).

Reconstructed batch-level tally from the dated ledger. The underlying item-level records and independent timestamps are outside this tally.

| Batch (KST) | Score | Timing note |
| --- | ---: | --- |
| 01:23 | 8/13 | Precedence not established |
| 02:28 | 4/7 | Precedence not established |
| 03:22 | 7/9 | Precedence not established |
| 04:21 | 9/11 | Precedence not established |
| 05:30 | 3/3 | Mixed batch; includes outside hypothesis |
| 06:21 | 3/3 | File times place record first |
| 07:24 | 4/4 | Same-second record |
| 08:21 | 3/4 | File times place record first |
| 09:21 | 4/4 | File times place record first |
| 10:22 | 8/8 | Same-second record |
| 11:22 | 3.5/4 | File times place record first |
| 12:21 | 6/6 | Precedence not established |
| 13:21 | 3/5 | File times place record first |
| 14:2x | 4.5/6 | File times place record first |
| 15:2x | 4/6 | File times place record first |
| 16:3x | 3/6 | File times place record first |
| 17:2x | 5/6 | File times place record first |
| 20:2x | 2/2 | Precedence not established |

## Unscored

Predictions for (5,5,5,6), (5,5,5,7), (5,5,6,6) and (6,6,6,6), recorded 18 November 00:23 (SHA-256 4c6d23fc65e63b754b34d222a8c13d89ac9ea00e36ea70e3f0f29b016a209031), remain unscored because those values are not decided.
