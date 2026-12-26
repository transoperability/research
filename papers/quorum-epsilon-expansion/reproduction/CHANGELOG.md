# Changelog

## 1.0.1 — 2026-12-25

- Corrected attribution in Abstract, Section 1, Section 4, README, and C verifier header following post-release review: the correlated uniform-noise model `a_i = clip(z + xi_i)` is our concrete instantiation inspired by Balcan and Blum (arXiv:2612.31309v1) Theorem 3.3, not a model stated in their paper.
- Scoped Theorem 1's "In particular" conclusion to symmetric threshold states (`Q_2 = All` at `r = 1`, `Q_{n-1} = U` at `r = n-1`), and noted the single-agent strengthening (`W <= 1` implies `Q_k = empty` for `k >= 2`).
- Narrowed Theorem 2 to state that the joint quorum hypothesis is a new assumption distinct from pairwise Assumption 3.4, carrying over the algebraic conclusions of Lemmas 3.5–3.6 verbatim without claiming Theorem 3.7's per-agent bound follows automatically.
- Clarified drift-sign terminology across Abstract, Theorems 3–4, Table 1, and Section 6 (`one-step expected mass drift` / `sign-change witness` rather than dynamical halting/bistability without an iterated map), and corrected Section 6's support-closure statement to exclude the unanimity rule `k = n`.
- Added the unimodal `F''` single-crossing proof (for `k >= 2`) in Theorem 3, the monotonicity squeeze for `k^*_0(n)/n -> 3/8` in Theorem 4, and exact rational boundary witnesses in Table 1.
- Added co-training and quorum-consensus citations (Blum–Mitchell 1998, Balcan–Blum–Yang 2004, QuorumGuard 2026), updated Abstract count (`three` -> `four`), clarified `0 < delta << 1/2`, cleaned `pdfkeywords`, added dual site URLs, removed `\nolinkurl`, and updated DOIs (`10.5281/zenodo.25547769` concept, `10.5281/zenodo.25547770` v1.0.0).
- Removed stale Lean toolchain line from `RUN_RECORD.md` (no Lean file is bundled).

## 1.0.0

- Initial release studying k-of-n quorum rules under Balcan and Blum (arXiv:2612.31309v1) Definition 3.1 epsilon-expansion.
