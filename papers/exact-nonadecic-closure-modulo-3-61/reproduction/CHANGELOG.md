# Changelog

## 1.0.1 (2026-12-25)

- Added complete self-contained Section 1 definitions for the quartic Hensel factorization, `S(sigma)`, `T_k`, `q_k`, `Q(sigma)`, `Q_M(sigma)`, `gamma`, `y`, `P_0`, `S_1`, `e_2`, `P_B^{direct}`, `P_B^{quad}`, and `u_r`, plus the `h in {59, 60, 61}` precision-ladder explanation.
- Scoped the base-block and twin-repunit tower values in the abstract, Section 4, and Table 2 explicitly to the verifier's shifted-factorial extractor (sanity-checked against the direct series at `k in {70, 85, 119}`).
- Completed the Theorem 1 proof with `v_3(c_m) >= 60` for `m >= 21` and 3-adic integrality of `Q^m gamma^{1-2m}`, and explicitly scoped mismatch counts to the tested window `0 <= k < 120`.
- Added strict `--mutate {1,2,3}` CLI support (exit code `1`) and unknown-argument rejection (usage on `stderr`, exit code `2`) to the verifier, updated `RUN_RECORD.md` labels to match the actual `FAIL:` output format, and added an explicit check confirming all `Q_{27}(sigma)^{19} mod 27` coefficients in degrees `78..95` vanish identically (74 -> 75 checks).
- Clarified the abstract equipartition wording (`split (2, 0, 3), breaking the total split to (13, 11, 14)`).
- Added Concept DOI `10.5281/zenodo.25539532` to Page 1 and `CITATION.cff`, cited Hensel (1908), scoped Rosen (2013) to `p >= 5`, noted runtime cost in `README.md`, and aligned topical `pdfkeywords` and `pdftitle`.
- Removed an unnecessary page break before Open Questions (`pdflatex` compiles cleanly to 5 pages with zero warnings).

## 1.0.0 (2026-12-20)

- Initial reproduction archive (DOI `10.5281/zenodo.25539533`).
