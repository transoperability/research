# Changelog

## 1.0.0 (2026-12-26)
- Replaced Theorem 3 with the stronger weighted form of Mitsche, Prałat, and Roshanbin (2018, Theorem 7): `b_w(G_1 □ G_2) <= min{b_w(G_2) + rad(G_1), b_w(G_1) + rad(G_2)}`, deriving the layer bound `b_w(G_1 □ (W·G_2)) <= |V_2| + rad(G_1)` as a corollary; updated the abstract accordingly.
- Added prior-work credit before Theorem 4 citing Alon (1992), Mitsche, Prałat, and Roshanbin (2018, Theorem 9), and Abdoli Masinan et al. (2026, Theorem C.1).
- Added edge-length and vertex-delay literature attribution (Lieskovský–Sgall–Feldmann 2023; Lieskovský 2025; Abdoli Masinan et al. 2026; Bonato–Janssen–Roshanbin 2016) and updated the parent study citation to *Off-Head and Surviving-Arm Burning Bounds for Uniformly Weighted Spiders* (v1.0.1, doi:10.5281/zenodo.25079331; all versions doi:10.5281/zenodo.25064290) with `Related record:` header.
- Expanded `verification/verify.py` to verify the weighted product bound against the layer corollary, orthogonal metric decomposition (377 vertex pairs), hypercube tables for `W <= 8`, and `--negative`/`--bogus` modes (497 checks, 0 failures).
- Added Open Questions and Acknowledgments sections and clarified deterministic script verification in Use of AI Tools.
- Populated PDF metadata (`pdftitle`, `pdfauthor`, `pdfkeywords`) via `\hypersetup` and aligned the Use of AI Tools disclosure to the standard verbatim wording.
