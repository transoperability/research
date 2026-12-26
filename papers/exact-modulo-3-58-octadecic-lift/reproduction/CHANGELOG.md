# Changelog

## 1.0.1 — 2026-12-25
- Added full self-contained definitions in Section 1 and Section 3: Ferrari-type Hensel recursion (`hensel_S_mod`), canonical least-nonnegative representative convention `0 <= T_k < 3^58` prior to exact division by `27`, `Q(sigma)`, `Q_27(sigma)`, `y_k`, `gamma_k`, unit-block quantities `P_0, S_1, S_2, e_2, P_B^direct, P_B^quad`, and twin repunit index functions `k_1(m), k_2(m)`.
- Removed the erroneous v1.0.0 phrase "independently of k" for `q_k` (Table 1 confirms `q_k` depends on `k`).
- Resolved the Section 3 "first break" modulus wording to match the Abstract: `BS_1 == B^2 e_2` holds modulo `3^59` and fails for the first time modulo `3^60` with exact defect `2 * 3^59`.
- Explicitly cited Gessel (2016), Rosen (2013), and the two preceding levels in the pure-octadecic window (`10.5281/zenodo.25542239` and `10.5281/zenodo.25540397`) in body text and bibliography.
- Clarified the finite-certificate scope of Theorem 1 and the analytic valuation gate for all `m >= 19`.
- Upgraded the standalone verifier with explicit divisibility-by-27 checks (`95/95` checks total), strict `--mutate {1,2,3}` CLI implementing genuine data mutations (exit `1`), and exit code `2` rejection for unknown or out-of-range arguments.
- Updated `paper/generate_fig.py` to use `pathlib.Path`, added `v_3(c_19) = 55` to the Figure 1(a) caption, added the fourth Open Question on offsets `12395` and `71444`, updated `CITATION.cff` with the full subtitle, and standardized clickable DOI links on Page 1.

## 1.0.0 — 2026-12-21
- Initial release (`10.5281/zenodo.25541974`): exact modulo `3^58` octadecic lift, `93/93` checks, `31`-term stratified `Q_27^18 mod 27` support, `B = 3^12` defect `2 * 3^59 mod 3^60`, and twin repunit tower `31 <= m <= 46`.
