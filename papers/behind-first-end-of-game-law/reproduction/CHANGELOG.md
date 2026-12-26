# Changelog

## 1.0.2 — 2026-12-26

- Fixed Theorem 2(2) proof (Must-fix 1): replaced the false inequality `r_{n,p}(k)/r_{n,p}(k-1) <= (k/(k-1))^{p-1}` (counterexample `n=2,p=4,k=2`: `35/3 > 8`) with the exact integral comparison `r_{n,p}(k)/r_{n,p}(k-1) <= ((k-a)/(k-1-a))^{p-1} <= exp((p-1)/(k-2))` (`a = 1 - 1/n`, `k >= 3`), which is `< 1 + 8/n^4 < rho_n` for `k >= R_0 + 1`. Clarified that the spread-ratio bound holds automatically on `[r_1+1, R-R_0-1]` for pure polynomial profiles `v_k = (1-k/M)^p`, while for general profiles lock entry is a genuine assumption.
- Fixed Theorem 2(1) proof (Must-fix 2): started directly from the locked round `r_1` in the hypothesis (removing the redundant catch-up re-derivation), proved `S_{r_1+1} <= K_n delta_{r_1}` via convexity of `Q(S)`, and wrote the spread-ratio hypotheses multiplicatively as `delta_{r-1} <= rho_n delta_r` on `[r_1+1, R-1]` (and `[r_1+1, R-R_0-1]` in Part (2)).
- Upgraded Theorem 3, Table 1, and `independent_check_behind_first.py` section `[A]` with exact witnesses for `p=5,6,7` (`n=2`, `R in [50,160]`) and `p=5,6` (`n=3`, `R in [50,120]`), raising the refuted threshold from `C < 883/15` to `C < 38588879/127` (`38588879/127 approx 303849.4409` at `p=7, n=2, R=137`).
- Added minor clarifications: `r_1 = 1` entry is free (`S_1 <= sqrt(n)/2 delta_0 <= K_n delta_0` for `n >= 2`); contradiction step in Theorem 1(2); exact equality `D_{R_m-1} = delta_{R_m-2}` and `delta_{R_m-1} > 0` in Theorem 4(b); noted `C(2,3) = 326` and `C(2,4) = 20774/3` in Remark 1; noted small-`R` witnesses `(3,2,11) -> 47/7` and `(4,2,5) -> 883/15`; clarified `Delta^*_{BF}` in Section 1 and polynomial-tail lock hypothesis in Section 7.
- Fixed empty `\url{}` on page 1 (now displaying both `www.transoperability.com` and `www.transoperability.org`), removed unminted own-version DOI line on page 1 and `CITATION.cff` (retaining Concept DOI `10.5281/zenodo.25634622` and previous version 1.0.1 DOI `10.5281/zenodo.25637814`), and removed internal terms from `pdfkeywords`.
- Unchanged from 1.0.1: `verify_behind_first_law.py`, `verify_behind_first_law.c`, `verify_behind_first_law.lean`.

## 1.0.1 — 2026-12-26

- Fixed Theorem 2(1) and Theorem 2(2): replaced the insufficient final-window hypothesis on `[\lfloor R/2 \rfloor, R-1]` with the locked-window spread-ratio hypothesis on `[r_1, R-1]` (resp. `[r_1, R - R_0 - 1]`) after catch-up has locked at `r_1`, and added the explicit `n=2` counterexample showing why lock entry is necessary.
- Narrowed the Theorem 3 claim from "no profile-independent constant" to "no constant C < 883/15 (in particular not Lopez Diaz's observed C = 4/3)"; noted that unboundedness as `p -> \infty` is open.
- Added the two missing short proofs in Theorem 4(b): non-convexity/non-concavity via sign change of `\chi''` on `(0,1)`, and flatness to all orders at `x = 1` via `c_m 2^{mk} -> 0`.
- Hardened `independent_check_behind_first.py`: strict failure counts, `SUMMARY failures=0`, exit status `2` on unknown flags, `--negative` exiting `1` with `NEGATIVE_CONTROL_CAUGHT`.
