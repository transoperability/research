# State-space symmetries and signed-coordinate orbit counts of Boolean networks

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326  
Web: https://www.transoperability.com/ · https://www.transoperability.org/  
Base published record (v1.0.1): https://doi.org/10.5281/zenodo.24975840

## Contents

- `paper/main.pdf` — compiled manuscript (`1.0.2`).
- `paper/main.tex` — LaTeX source.
- `certificates/vita_async_hand_proof.md` — v1.0.1 hand-proof notes (preserved).
- `certificates/vita_async_hand_proof_v2.md` — v1.0.1 hand-proof notes v2 (preserved).
- `verification/verify_all_n_and_k1.py` — exact integer verifier for all-dimension OR-recovery (`N=1..4`, 340 pairs), the two-destination cube-edge characterization, the `K=1` gauge-quotient generating function (`n=0..15`), and direct `B_n`-generator BFS (`n=1..4`, 10,552 maps).
- `verification/verify_burnside_and_tscc.py` — exact integer verifier for signed-coordinate (`B_N`) Burnside orbit counts `a_{N,K}` (`1 <= N <= 6`, `0 <= K <= N`), `N=1,2` brute-force orbit cross-checks, and the `N=2` (256-map) terminal-SCC comparison (preserved from `1.0.2-rc2`).
- `verification/verify_single_law_proof.py` — independent verifier for the single-law prime-valuation proof, exact/binary64 bounds, and 40,320-permutation cross-check (preserved from `1.0.2-rc1`).
- `verification/verify_async_bn_sym.py` — baseline two-node and three-node census verifier (preserved).
- `verification/replay_signed_census_20261201.py` — exact rational and Burnside control verifier (preserved).
- `verification/AsyncBNSymmetryCensus.lean` — Lean 4.35.0 finite predicates from v1.0.1 (preserved).
- `verification/async-census-axioms_20261201.log` — Lean 4.35.0 axiom log from v1.0.1 (preserved).
- `verification/VITA_SIGNED_CENSUS_REPLAY_v1.2.zip` — v1.0.1 replay supplement (preserved).
- `witnesses/async_bn_census.json` — finite census witness data (preserved).
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Replay

Run from this folder (identical output under `-I -B` and `-I -B -O`):

- `python3 -I -B verification/verify_all_n_and_k1.py`
- `python3 -I -B verification/verify_burnside_and_tscc.py`
- `python3 -I -B verification/verify_single_law_proof.py`
- `python3 -I -B verification/verify_async_bn_sym.py`
- `python3 -I -B verification/replay_signed_census_20261201.py`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25243600
