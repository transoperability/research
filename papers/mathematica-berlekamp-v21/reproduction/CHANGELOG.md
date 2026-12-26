## 1.0.2 — 2026-12-15
- Added an explicit role-separation analysis and summary table in Section 2 distinguishing the order-140 Goethals–Seidel matrix truncation ($H_{140}\to A$, which sets the parity $\sigma$, quadratic budget $K(T)$, and excludes $T\ge 1{,}617$), the integer Farkas LP certificate (excluding $T=1{,}611$ and $T=1{,}615$), the independent forced-column argument ($T=1{,}613$), and the non-optimality boundary ($1{,}473 \le M(A) \le 1{,}609$, $G_{137} \le 1{,}609$ upper bound only).
- Added pure-integer companion verifier `verification/verify_n137_role_separation_v2.py` (`15/15` checks in `-I -B` and `-I -B -O`), cleaned internal control-case abbreviations across `proof_files/mapping_berlekamp_v21.md`, `verification/verify_berlekamp_v21.py`, and `verification/verify_dense_tail.py`, and updated `arXiv:2610.27175` reference to `v3` (13 December 2026), aligned `README.md` author metadata, and updated PDF metadata and `CITATION.cff`.

# Changelog

## 1.0.1 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-03
- First public release.
