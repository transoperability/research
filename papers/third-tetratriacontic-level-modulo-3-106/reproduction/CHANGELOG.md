# Changelog

## Version 1.0.1 — 24 December 2026
- Self-contained revision of Version 1.0.0 (`10.5281/zenodo.25542716`) under the Concept DOI (`10.5281/zenodo.25542715`).
- Defined the four-term operator notation ($A, B, C, D$), the $B_{22} = 3^{22}$ harmonic block engine, the $S$ defining quadratic, and the $\sigma$-polynomials ($Q_{27}, Q_{81}, Q_{243}, Q_{729}$) explicitly within the manuscript so the definitions stand on their own without cross-references.
- Corrected and sharpened the exact quartic factorization residuals and verified all four roots (`quartic_factor_res_w0`..`w3`), `S_defining_quadratic_exact`, `T_div27_all_k`, `c_35_exact_v3_103`, `y_minus_gamma_div27_all_k`, and direct partial-sum comparison against `d_exact` inside the standalone verifier (`99/99 PASS`, stdout SHA-256 `f6a71e402abbb5284f8483346fa0e8fb06488b1ea315b60909f3a7c9458af94f`).
- Hardened CLI validation in the verifier so unknown arguments exit with code `2` and mutation tests (`--mutate 1`, `2`, `3`) exit with code `1` (`PASSED=98 FAILED=1 | VERIFY_STATUS=FAIL`).
- Rewrote the Open Questions section in structured four-part form (`Settled`, `Open`, `Decisive step`, `Start here`) and expanded the manuscript from 3 to 4 pages (A4) with clean `pdflatex` compilation (zero errors, zero overfull `\hbox`).
- Clarified scope boundaries (`0 <= k <= 119` modulo $3^{106}$ / $3^{103}$) and removed minor typographical and formatting ambiguities.

## Version 1.0.0 — 22 December 2026
- Determined the third tetratriacontic level ($m \le 34$) modulo $M_Y = 3^{106}$ ($M_D = 3^{103}$) on $0 \le k \le 119$ under the $B_{22} = 3^{22} = 31381059609$ harmonic block engine.
- Certified simultaneous 100% septuple closure across all seven active layers $m = 28$--$34$ ($406/406$ entries, zero gaps remaining).
- Added standalone read-only pure-stdlib verifier with dual-mode determinism and 3 synthetic mutation checks (`91/91 PASS`).
