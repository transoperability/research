# Changelog

## 1.0.2 (2026-12-26)

- Added explicit self-contained definitions of the Ferrari--Hensel recurrence generating `S_k`, `T_k`, `q_k`, and `y_k`, as well as `P_B(r)`, `S_1`, `S_2`, `e_2(B)`, base block `m=122`, and the inherited twin repunit tower coordinate provenance.
- Corrected Theorem 1 modulus statement to modulo `3^23` in `Delta` (equivalently `y = gamma + 27*Delta_{<=8}` modulo `3^26`), and aligned Section 3 verifier labels.
- Removed the unrelated finite-mixture citation and added Kummer (1852), Wolstenholme (1862), Lucas (1878), and Granville (1997).
- Tightened Section 4 constancy wording to the two verified obstruction terms (`BS_1 == B^2 e_2(B) == 0 mod 3^26`), and added Remark with `c_9 = 2*3^24 mod 3^25` and the closed-form identity for `binom(1/2, m)`.
- Added strict CLI and built-in `--negative` control (exit 1) plus unknown-flag rejection (exit 2) to `verification/verify_mod2541865828329_octic.py`; aligned verifier docstring with manuscript title.
- Updated `CITATION.cff` (concept DOI, CC-BY-4.0 license, clean mathematical keywords), added `.org` alongside `.com`, and removed own-version DOI line and plain-formatted links on Page 1.

## 1.0.1 (2026-12-22)

- Post-release review fix: corrected `t_7 mod 3` comparison counts in Section 3 and regenerated Figure 1(a) to `[18, 0, 15]` (total `33`; earliest `k = 15, None, 14`), replacing the erroneous `[17, 0, 16]`. Limited the parity difference statement to the class `k == 1 mod 3`.
- Defined `Q_3(sigma) = Q(sigma) mod 3 = sigma^2 + 2*sigma^3 + 2*sigma^4` in Theorem 1, clarified `q_k mod 3^23` in Section 1, and noted why `q_k = 0` for `k >= 27` and `v_3(c_m) >= 24` for `m >= 9`.
- Unchanged verifier (`53/53 PASS`, dual-mode stdout SHA-256 `7d3f1d54ddcddd8a5056b6c11ff527d48bcc5915a1a1b1ff200511a4d1b9c8aa`).

## 1.0.0 (2026-12-20)

- Initial release opening the two-level pure-octic window `3^26`–`3^27`.
- Verified dual activation `T_25 = 2 * 3^25` and `T_26 = 1 * 3^25` mod `3^26`, with `c_8 = 2 * 3^22` mod `3^23` and `c_9 = 0` mod `3^23`.
- Verified exact octic perturbation law (`0` mismatches for `0 <= k < 120`; `54` mismatches when `m=8` is omitted, earliest at `k=16`).
- Documented full residue-class occupancy of `t_8 mod 3` (`18, 21, 15` out of `40` each).
- Verified Wolstenholme constancy for `B = 3^10`, base block `m = 122`, and twin repunit tower `m = 4..14` mod `3^26`.
