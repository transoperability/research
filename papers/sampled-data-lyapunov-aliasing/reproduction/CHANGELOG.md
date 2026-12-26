# Changelog

## 1.0.0 — 2026-12-24
- Initial release addressing Problem 1 of Liu, Banno, Funada, and Azuma (arXiv:2612.25567v1) for single fixed sampling periods ($n=1$ positive equivalence, $n \ge 2$ negative via aliasing and non-normal Stein gap).
- Exact benchmark audit for Section III-B ($\alpha(A) \in (-1.417781, -1.417780)$, exact leading principal minors for $P_1 = I_3$ and $P_2 = \mathrm{diag}(2,1,1)$).
- Companion pure-stdlib exact verifier (`20/20 ALL_PASS`), cross-check script, and pure-`Init` Lean 4 reference file.
