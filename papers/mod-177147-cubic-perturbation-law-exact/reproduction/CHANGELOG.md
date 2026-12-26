# Changelog

## 1.0.4 (2026-12-25)
Post-release review revision of Version 1.0.3 (`10.5281/zenodo.25603522`):
- **Metadata & stdout SHA-256 sync (CRITICAL):** Updated stdout SHA-256 in `paper/main.tex`, `README.md`, and `RUN_RECORD.md` to `bfc45764db06dd1574c0e37ef0187dad3535af50d925878758d011a52f1b6544` (`37/37` checks). Restored full title in `README.md`, aligned `v3(y41920)` in `CITATION.cff`, added `www.transoperability.org` to Page 1 author block alongside `www.transoperability.com`, removed `\nolinkurl`, removed the v1.0.3 DOI from the v1.0.4 candidate header (listing v1.0.3 and v1.0.2 as previous public versions), and stripped internal keywords from `pdfkeywords` and `CITATION.cff`.
- **Series definition & citation (CRITICAL):** Cited companion record `10.5281/zenodo.25404958` for the quartic equation, recursion for `S_k`, and proof of `S_k in Z[1/2]`; clarified `q_k = T_k/54 mod 6561`; added the explicit `v_3(T_11) = 12` step to the Theorem 1 truncation proof.
- **Caption, scoping & quartic term:** Fixed Figure 1 caption locking rule (`d_3 = 0` AND `b_{floor(s/3)} != 0`; `s = 6, 15` vanish to `v_3 >= 11`); added an exact verifier check confirming no excess-5 block with `0 <= q' < 46` vanishes modulo `177147`; replaced `27^4 d^4 = 3^12 d^4` in Open Question 1 with the exact formal quartic term `-(5*3^12/8) Q(sigma)^4 gamma(sigma)^(-7)` in `y = gamma + 27d` and noted `Q` must be lifted beyond degree `10`.
- **Verifier CLI contract & assertions:** Added strict CLI parsing (`--negative`, `--mutate 1|2|3` exit `1`; unknown args exit `2`), asserted exact `S[10] = -1314268071/256`, exact `m=122` triple `(16497, 73629, 33507)`, `T_11 === T_12 === 531441 (mod 3^13)`, and `0 <= q' < 46` non-vanishing (`34/34` → `37/37`).
- **Proposition & §4 polish:** Added explicit `b_n = binom(2n,n) mod 3` and `gamma` power formulas citing Lucas and Granville; softened `"proving"` to `"giving, by the packaged exact evaluation,"`; removed the hard-coded `0.059 s` timing claim.

## 1.0.3 (2026-12-23)
- Following post-release review, moved the all-degree truncation argument ($S_k \in \mathbb{Z}[1/2] \implies v_3(T_k) \ge k-1 \ge 11$ for $k \ge 12$) directly into the proof of Theorem 1 so eq. (1) is justified at every coefficient, not only for $k < 120$.
- Updated Table 1 caption to explicitly note that rows $3^7$--$3^{10}$ are imported from prior notes and not reproved here, and that row $3^{11}$ is Proposition 1 verified for $0 \le s < 18$.
- Added a footnote in Section 2 distinguishing the quotient series $d(\sigma)$ from ternary-digit symbols $d_i$ and sister-paper conventions.
- Added four read-only negative-control mismatch counts printed directly by `verification/verify_mod177147_exc5.py` on every replay (`NEGATIVE_CONTROL_DROP_C9_MISMATCHES_0_119: 96`, `NEGATIVE_CONTROL_DROP_Q243_MISMATCHES_0_119: 116`, `NEGATIVE_CONTROL_ZERO_T10_MISMATCHES_0_119: 26`, `NEGATIVE_CONTROL_WRONG_D3_RULE_MISMATCHES_18: 4`) while preserving `CHECKS_PASSED: 34/34`.
- Updated title-page header with both https://www.transoperability.com/ and https://www.transoperability.org/, Concept DOI `10.5281/zenodo.25409616`, and previous version v1.0.2 (`10.5281/zenodo.25552926`).

## 1.0.2 (2026-12-22)
- Following post-release review, corrected the exponent typo in the definition of $q_{243}(\sigma)$ after eq. (2) of `paper/main.tex` from $Q_{243}(\sigma)^2\gamma(\sigma)^{-3}$ to $Q_{243}(\sigma)^2\gamma(\sigma)^{-2} \pmod{243}$, matching the derivation on the following page and the verifier implementation.
- Aligned the corresponding docstring line in `verification/verify_mod177147_exc5.py` (no code or computation logic changed).

## 1.0.1 (2026-12-22)
- Following post-release review, rewrote Table 1 "Locked Digit(s)" column as exact lower bounds (e.g., all q' >= 0: v_3 >= 6; d_0 = 1 => v_3 >= 7; row 3^11 conditioned on d_3 = 0 and b_{floor(s/3)} != 0 for s < 18), noting exact values v_3 = 6, 7, 8 occur at q' = 0, 4, 1 without being forced by the displayed digits.
- Fixed Open Question 1 modulus from 3^12 = 531441 to 3^13 = 1594323 for the first nonzero appearance of the quartic term 27^4 d^4 = 3^12 d^4 and T_11, T_12 (v_3 = 12).
- Added explicit definitions of y(sigma), b_n, d_i, Q_243, and Q_9, clarified why the cubic-law identity extends beyond k < 120, added standalone Acknowledgments before AI Disclosure, made Open Questions unnumbered, and updated author URLs to full https://www. form.

## 1.0.0 (2026-12-19)
- Lifted exact 3-adic cubic perturbation law to mod 177147 (3^11), with T_10 == 118098 and T_11, T_12, T_13 == 0.
- Confirmed zero quartic term mod 3^11 (since 3^12 == 0) using Q_6561, Q_243^2 mod 243, and Q_9^3 mod 9 (0 mismatches on 0 <= k < 120).
- Resolved exact valuation v_3(y_41920) = 10 (y_41920 == 118098 mod 177147) at the smallest triply-vanishing block q'=19, m=13973.
- Established fourth-digit splitting on q' = 27s+19 (0 <= s < 18, up to k = 1,045,753): only d_3 = 0 locks at v_3 = 10; d_3 in {1,2} vanish to v_3 >= 11 (first at q'=46, k=100969).
- Added standalone fast Granville-Lucas verifier (34/34 checks, 0.059 s, 3/3 negative mutations exit 1).
