# Claim status — two HHW boundary cases

Levels: **[L]** Lean kernel · **[C]** exact certificate checked by an independent checker · **[H]** human-readable proof · **[P]** published theorem cited.

| Claim | Level | Where |
| --- | --- | --- |
| Upper bounds M(7,21) ≤ 20, M(8,24) ≤ 23 | [L] `singleton_upper_bound_costLE`: in the noiseless adaptive OR model with exactly d defectives among n items, a decision tree of depth n−1 identifies every secret (all d, n); axioms `propext`, `Classical.choice`, `Quot.sound` | `lean/HHWBoundary.lean` |
| Arithmetic classification of first tests on a positive triple (five branches) | [L] `informative_test_classifies`; [H] paper §2 | `lean/HHWBoundary.lean` |
| Root candidate counts 3003, 4186, 17011, 19013, 109565, 121941 | [L] `decide`, no axioms | `lean/HHWBoundary.lean` |
| Premises M(5,15) = 14, M(5,17) = 15, M(6,18) = 17 | [C] finite certificates, independent state checker; [H] first-test argument | `premises/`, `verify.py premises` |
| M(7,21) = 20, lower bound | [H] reduction via Leu 2008 [P] to two roots; [C] DAG certificates (153,495 and 116,093 records) replayed by an independently written C++ consumer | `hhw7/`, `verify.py d7` |
| M(8,24) = 23, lower bound | [H] reduction; [C] 223 first-test classes rebuilt, small certificates, four streamed child certificates (57,288,587 records in the archived replays; see the current run record for candidate replays and additional supporting streams) | `hhw8/`, `verify.py quick`, `verify.py d8` |

**Stream companion:** the four main files (8.92 GB) and eight retained supporting streams are outside this ZIP. The [dependency index](hhw8/DEPENDENCIES.json) and [evidence inventory](hhw8/COMPANION.md) identify the exact roots, budgets, hashes and checks. In this candidate `premises` also replays the three bundled finite certificates for M(3,14) ≥ 10, M(4,15) ≥ 12 and M(4,17) ≥ 13.
**Not in Lean:** the lower bounds (the reduction and the certificate consumers).
**Prior art (26 Nov):** proven ranges — Du–Hwang 1982 n ≤ ⌊21d/8⌋ for all d (n ≤ 18 at d = 7, n ≤ 21 at d = 8), Leu–Lin–Weng 2002 n ≤ ⌊43d/16⌋ for d ≥ 193, Riccio–Colbourn 2000 n ≤ αd for large d — none reaches n = 3d at d = 7, 8; Fischer–Klasner–Wegener 1999 — no exact values at our parameters; Du–Hwang book §3.5 — no exact-value table; Juan's dissertation — abstract only (full text not public), different sample spaces. See `SOURCE_STATUS.md`.
**Not in this package:** disclosure and acknowledgements (left to the author).
