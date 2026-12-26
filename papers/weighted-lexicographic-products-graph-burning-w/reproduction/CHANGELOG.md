# Changelog

## 1.0.0 (2026-12-26)
- Added prior-work credit after Theorem 3 citing Mitsche, Prałat, and Roshanbin (2018) for the unweighted lexicographic product distances and `b(G) <= b(G ∘ H) <= b(G) + 1`.
- Strengthened Theorem 4(1) from `b_w(W·G) + 2W·δ_max(G)` to the neighbor-relay bound `b_w(W·G) + W·δ_max(G)` with a direct neighbor-relay proof; updated title, abstract, and section heading accordingly.
- Replaced "isometric subgraph" monotonicity arguments in Theorems 3 and 4 with the explicit non-expansive retraction map `(u, x) -> (u, x_0)`.
- Added edge-length and vertex-delay literature attribution (Lieskovský–Sgall–Feldmann 2023; Lieskovský 2025; Abdoli Masinan et al. 2026; Bonato–Janssen–Roshanbin 2016) and updated the parent study citation to *Off-Head and Surviving-Arm Burning Bounds for Uniformly Weighted Spiders* (v1.0.1, doi:10.5281/zenodo.25079331; all versions doi:10.5281/zenodo.25064290) with `Related record:` header.
- Updated `verification/verify.py` to test the stronger neighbor-relay bound, retraction monotonicity, and `--negative`/`--bogus` CLI modes (`CHECKS=149`, `FAILURES=0`).
- Populated PDF metadata via `\hypersetup`, added Open Questions and Acknowledgments sections, and aligned Use of AI Tools to standard verbatim wording.
