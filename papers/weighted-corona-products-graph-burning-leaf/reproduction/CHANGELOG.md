# Changelog

## 1.0.0 (Revised Pre-Release)
- Replaced the invalid "isometric subgraph" monotonicity claim in the proof of Theorem 6 (Clique-Module Stabilization) with an explicit non-expansive module retraction mapping each extra vertex of $K_m$ onto a fixed copy of $K_2$, proving $b_w(G \odot_w K_2) \le b_w(G \odot_w K_m)$.
- Corrected the final-round source clause in the proof of Theorem 6 so that fire reaching the second vertex of $K_{2,v}$ through $v$ in round $b$ is handled alongside earlier internal coverage.
- Fixed internal cross-references so the universal corona upper bound is cited as Theorem 2 throughout (replacing misnumbered references to Theorem 1).
- Added attribution after Theorem 2 noting that for trees with edgeless modules and uniform length $W$, it recovers the upper bound of Abdoli Masinan, Ataiy, Mehrabiun, and Rahmani [AAMR, Theorem B.7].
- Updated Introduction and References with edge-length and vertex-delay literature ([LSF] 2023, [L] 2025, [AAMR] 2026, [MPR] 2018), corrected the related Zenodo record title to *Off-Head and Surviving-Arm Burning Bounds for Uniformly Weighted Spiders* (v1.0.1, `10.5281/zenodo.25079331`), and switched page-1 link label to `Related record: 10.5281/zenodo.25064290`.
- Added `Open Questions`, `Acknowledgments`, populated PDF metadata (`\hypersetup`), and standardized `Use of AI Tools`.
- Extended `verification/verify.py` with explicit non-expansive retraction checks (`CHECKS=273`, `FAILURES=0`) and `--negative` (exit 1) / `--bogus` (exit 2) CLI gates.
