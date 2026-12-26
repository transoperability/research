# Changelog

## 1.0.2 — 2026-12-15
- Corrected the DOI for the directed companion paper to 10.5281/zenodo.24976176.
- Generalized Proposition 1 from coordinate vectors `e_i` to arbitrary binary input vectors `b in F_2^n` for a single scalar control input `x(t+1) = A x(t) + b u(t)`:
  - Even Hamming weight (`1^T b = 0`): odd-sum inner products vanish by alternation and even-sum inner products satisfy `1^T A^j b = c^j 1^T b = 0`, so the entire Krylov subspace is self-orthogonal (`U subseteq U^perp`) and `rank K(A, b) <= floor(n/2)` for both `c = 0` and `c = 1`.
  - Odd Hamming weight (`1^T b = 1`): recovers the coordinate bounds `floor((n+1)/2)` for `c = 0` and `floor(n/2) + 1` for `c = 1`.
- Explicitly distinguished broadcasting a single scalar signal through a multi-entry binary vector `b` from applying multiple independent scalar inputs `B u(t)`, with explicit `K_3` and `C_4` contrasts.
- Added standalone dual-mode verifier `verification/verify_binary_input_bound.py`, exhaustively checking all Gram entries and rank bounds across all labeled same-parity graphs and nonzero binary inputs for `n = 3..5` (`1,078` even-weight pairs; `1,096` odd `c=0` pairs; `64` odd `c=1` pairs) and `n = 3..6` (`131,262` total nonzero-input pairs, including `64,566` even-weight pairs).
- Updated header metadata and keywords to the 2026-12-15 standard and re-sealed `SHA256SUMS`. All baseline certificates, witnesses, raw outputs, and extracted `xor-rank.py`/`xor-smith.py` scripts from v1.0.1 are preserved verbatim.

## 1.0.1 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-01
- First public release.
