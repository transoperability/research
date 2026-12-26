# Changelog

## Version 1.0.1 — 2026-12-24
- **Previous version:** `10.5281/zenodo.25579295` (v1.0.0) | **Concept DOI:** `10.5281/zenodo.25579294`
- Added explicit discrete Racah definition, involution identity, and Farkas dual criterion proof sketch in Section 2.
- Added explicit prior-art comparison with Xiang (Zenodo 25005424, 9 Dec 2026) in Abstract and Section 1.
- Added explicit integer `alpha` coefficient table, `P_K` / `-Q_K` polynomial definitions, and Taylor upper bound in Section 3 (clarifying `8` subintervals per certificate, `24` total).
- Scoped the hexagonal-lattice `A_2` barrier result in Section 3 to exact rational ordering `K < c_K < (2*sqrt(3)/pi)*K`.
- Added all four explicit finite-`n` integer dual vectors `h` in Section 4 (clarifying equality with `K*(t+1)^2-1`).
- Aligned Lean 4 comments (`proof_files/pi_quantum_delsarte_proof.lean`) and Python verifier comments (`verification/verify_pi_quantum_delsarte.py`) with single-length non-monotonicity caveats.
- Added bibliography entries for Xiang (2026), Ouyang (2014), Pollatsek–Ruskai (2004), and Aydin–Alekseyev–Barg.


- Fixed `Overfull \hbox` margin overflow on page 3 (and minor abstract line overflow on page 1) by inserting `\allowbreak` points in `verification/verify_pi_quantum_delsarte.py` and adjusting abstract reference phrasing; added `doi:10.1016/j.laa.2004.06.014` to the Pollatsek--Ruskai (2004) reference.

## Version 1.0.0 — 2026-12-24
- Initial release (`10.5281/zenodo.25579295`).
