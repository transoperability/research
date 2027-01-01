# Changelog

## 1.0.0 (January 1, 2027)
- Post-release review numerical correction: updated the exact $2^{16}$-word finite-length ($m = 16$) ratio $\lVert S_{16}(t)\rVert_1/\lVert S_{15}(t)\rVert_1$ from $0.740979$ to $0.740978$ at $t = 695/1000$ and from $0.741018$ to $0.741015$ at $t = 69/100$ in the Abstract, Key idea, Theorem 5, Table 1, and the Lean 4 certificate literals/comments (exact inequalities remain valid; Python and ISO C99 verifiers are unchanged from `1.0.0`).

## 1.0.0 (January 1, 2027)
- Post-release review repairs: replaced all raw label names of `arXiv:2612.50189v1` with printed theorem/equation numbers; corrected the attribution of Corollary 1.5(i) ($O(1.48208^n)$, stronger than our closed-form $O(1.58^n)$) and Theorem 1.2 ($O(n(0.74104)^n)$).
- Restated Theorem 2(a) as a Toeplitz upper bound ($0 < s < 1$) with an induction proof; replaced the unproved dominant-singularity paragraph in Theorem 3 with a complete Pringsheim proof covering all $t > t_{\mathrm{crit}}$.
- Corrected Theorem 5's repair-replacement threshold ($484/625 = 0.7744$ proved; $\rho_2(3/10)^2 \approx 0.7528$ numerical, above $0.74104$) and updated reference [3] to Cullina and Kiyavash (2016), `IEEE Trans. Inform. Theory 62, 4454--4465 (arXiv:1405.1464)`. Verifier scripts are unchanged from `1.0.0`.

## 1.0.0 (January 1, 2027)
- Renamed the pure-Python verifier script to `verify_chee_vu_vu_2612_50189_vt.py` and cleaned verifier stdout banners, header comments, and the Lean 4 namespace (`VTOptimalityBounds`) to remove internal labels.
- Replaced earlier phrasing in the title, Theorem 1, abstract, and metadata with "closed-form"; removed HTTP status codes from the Scope of novelty note; added DOI `10.1109/TIT.2014.2317698` to Cullina and Kiyavash (2014).

## 1.0.0 (January 1, 2027)
- Initial release candidate extending Chee, Vu, and Vu (arXiv:2612.50189v1, submitted December 31, 2026) with Theorems 1--5, exact rational Python and ISO C99 verifiers, and a bundled Lean 4 certificate file (not re-compiled on this host).
- Separates analytical equations from truncated numerical evaluations ($R = 15, M = 40$), labels $t_{\mathrm{crit}}$ as necessary (not sufficient for all words), downgrades the $m = 16$ scan ratio $0.740979$ to finite-length numerical evidence, and labels $n = 7..11$ LP coincidences as HiGHS solver evidence.
