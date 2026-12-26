# Two HHW boundary cases — version 1.0.3 (16 December 2026)

Henry Chan Jung · B2AGI · TRANSOPERABILITY, Seoul, Republic of Korea

Begin with [the manuscript](paper/main.pdf). It states the exact noiseless adaptive OR model and the two finite equalities. The cost is the number of tests until the defective set is identified, with no separate submission. For lower bounds, the first-test arguments and Leu's transfer are in the paper, while the certificate checkers work on specified candidate families.

The twelve large JSON streams can be downloaded from the [certificate dataset](https://doi.org/10.5281/zenodo.24582508). Its README gives the download, decompression and replay commands.

Use Python 3.11+ (`python3 -I -B verify.py` or `python3 -I -B -O verify.py` with no CLI arguments) and NumPy 2.0 or later (the replay uses `numpy.bitwise_count`). For the standalone C++17 verifiers, compile and run with no arguments (`-O0` and `-O3` produce identical deterministic stdout).

| Claim | Proof and replay | Evidence produced |
| --- | --- | --- |
| Full portable suite (manifest, inclusion-exclusion, `d=8` covers, `d=5,6` premises, small base bounds) | `python3 -I -B verify.py` (identical under `python3 -I -B -O verify.py`) | Verifies all `SHA256SUMS` hashes, `(20,6)` and `(23,7)` root-count identities, 223 `d=8` first-query classes, 11,865 quotient records, 10,228 triangle records, `d=5` state certificates, and 3 small numerical lower bounds |
| Small base bounds (standalone C++) | Compile and run `premises/verify_small_bases.cpp` with no arguments | Replays `n=14,d=3`, `n=15,d=4`, `n=17,d=4` |
| `M(7,21)=20` (`d=7` cores, standalone C++) | Compile and run `hhw7/consume_dag_v02.cpp` with no arguments (defaults to `V15_AUTO_v01.cert`; pass CLI args for `U15_AUTO_v01.cert`) | Direct replay of 116,093 and 153,495 DAG records, plus paper's return from `M(6,20)=18` |
| `M(8,24)=23`, streamed child certificates | Compile and run `hhw8/stream_check_v02.cpp` or `hhw8/stream_check_v04.cpp` with no arguments for self-test, or pass an external stream file from [the twelve-stream index](hhw8/DEPENDENCIES.json) | Original JSON bytes and expected roots are pinned in the index; external streams are separate from the light archive |
| Both matching upper bounds | Test every item except the final one individually. Lean: `lean/HHWBoundary.lean`, `singleton_upper_bound_costLE` (`M(d,n) <= n-1` for all `d, n`). | The defective count determines the last item. |

[Source comparison](SOURCE_STATUS.md) records the original articles read and which priority checks remain open. `archived_consume_v03.py` and `consume_v03.py` perform read-only verification of `CONSUMPTION_v03.json` against `DEPENDENCIES.json`.

For the remaining `d=8` dependencies beyond the four streams, see [the proof return](hhw8/PROOF_RETURN_v03.md), the [intermediate parent map](hhw8/SUBPARENT_v01.json), and the [proof inventory](hhw8/COMPANION.md).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25531922
