# Changelog

## 1.0.5 — 2026-12-26
- **Must-Fix 1 (actual `paper/main.tex` header & metadata sync)**: Added `www.transoperability.org` alongside `www.transoperability.com` on Page 1; removed `B2AGI, Transoperability, Theory of Transoperability, ToT` from `pdfkeywords` (verified via `pdfinfo`); removed `\nolinkurl` and the own-version DOI line from Page 1 (keeping prior versions v1.0.4 `10.5281/zenodo.25632162`, v1.0.3 `10.5281/zenodo.25603547`, v1.0.2 `10.5281/zenodo.25553233`, and concept DOI `10.5281/zenodo.25405105`).
- **Must-Fix 2 (DOI consistency & last shorthand)**: Removed `(v1.0.4 archival DOI pending)` from Page 1 and `README.md`, referencing `10.5281/zenodo.25632162` as previous version `1.0.4`. Updated Open Question 3 from `"failure of the Kummer law"` to `"failure of the empirical Kummer-type law"`. Added a correction note to the `1.0.0` changelog entry below.
- **Recommended 1 (excess-3 observation range)**: Expanded Open Question 1 and Remark 4 to include the reviewer-verified excess-3 cases `m = 2201, 2282, 2444, 2525, 2930, 3011, 3173, 3254` alongside `m = 14, 95, 257, 338, 743, 824, 986, 1067`.
- **Metadata & verification**: Bumped version/date to `1.0.5` (`26 December 2026`) in `paper/main.tex`, `README.md`, `CITATION.cff`, and `RUN_RECORD.md`. Verifier `verification/verify_mod81_refute.py` and figure `paper/fig_mod81_refute.pdf` are unchanged (byte-identical to v1.0.4; `430/430` checks PASS, dual-mode `-I -S -B -W error` vs `-O` identical, `--negative` exits `rc=1` catching `3/3`, `--bogus` exits `rc=2`).

## 1.0.4 — 2026-12-25
- **Must-Fix 1 (attribution sweep)**: Narrowed README summary, verifier docstring, Abstract, Theorem 2 conclusion, Section 4 prose, Table 1 header (`Empirical exc.`), and Verification summary to the *empirical Kummer-type valuation law* (not Kummer's 1852 theorem). Corrected Suleymanov's title to *Generic Identification of Finite Luce Mixtures from Menu Variation* (`arXiv:2612.24954v1`) and clarified that $W_*(v) = v\,r(1/v)^2$ was constructed in our prior note motivated by Suleymanov (2026).
- **Must-Fix 2 (hypotheses & DOI)**: Added an explicit inherited-definitions paragraph in Section 1 stating $r(t)=r^{(a)}(t)+\sqrt{6}\,r^{(b)}(t)$, $y(\sigma)=r^{(b)}(3\sigma)$, the quartic $Q(X,t)=X^4+(4t-20)X^3+(2t^2+16t+4)X^2-4t^2(t+1)X+t^4$, and Hensel recursion constants $P(0)=20, R(0)=4$. Narrowed Theorem 1 and verifier docstring from "unconditionally" to assuming (2) and $y \equiv \gamma \pmod{27}$. Replaced `HenselHalf` "archival DOI pending" with `doi:10.5281/zenodo.25404958`.
- **Must-Fix 3 (CLI & mutation controls)**: Added strict argv parsing to `verification/verify_mod81_refute.py` (`--negative` runs 3 built-in mutation controls and exits `rc=1`; unknown flags exit `rc=2`).
- **Must-Fix 4 (record consistency)**: Fixed v1.0.3 `.org` changelog note, added `www.transoperability.org` to Page 1, removed `\nolinkurl`, cleaned `pdfkeywords`/`CITATION.cff` keywords, updated `RUN_RECORD.md` header to `1.0.4` and merged duplicate `Release build` sections, and labeled README DOI lines clearly.
- **Recommended 1 & 3**: Separated $m = 338$ ($k = 1014$) outside $0 \le k < 1000$ in Remark 4, added the base-3 digit non-overlap sentence in Theorem 2's proof, and recorded verified excess-3 checks at $m \in \{14, 95, 257, 338, 743, 824, 986, 1067\}$ in Open Question 1.

## 1.0.3 — 2026-12-24
- **CRITICAL (attribution)**: Narrowed the title, PDF title, Abstract, Section 3 heading, Figure 1 caption, README, and CITATION.cff to state that what is refuted is the *empirical Kummer-type valuation law* from our prior note — not Kummer's 1852 theorem, which Theorem 2 explicitly uses.
- **Corollary 3 (`cor:min`)**: Explicitly marked `0 <= k <= 122` minimality as computationally certified by the verifier's exhaustive mod-`3^10` Hensel scan over `0 <= k < 200` (no analytic proof claimed).
- **References**: Added classical citations `Kummer1852` (J. Reine Angew. Math. 44, 93–146) and `Lucas1878` (Amer. J. Math. 1, 184–240), cited them inside Theorem 2's proof, and honestly labeled the three prior internal notes as archival DOI pending (no unverified DOIs invented).
- Added `https://www.transoperability.org/` to README (Page 1 kept `www.transoperability.com` in v1.0.3; added to Page 1 in v1.0.4) and updated version/date metadata to 1.0.3 (24 December 2026). Verifier `verification/verify_mod81_refute.py` and figure `paper/fig_mod81_refute.pdf` are unchanged (byte-identical to v1.0.2).

## 1.0.2 — 2026-12-22
- Post-release review fix: corrected Open Questions item 3 to state that among the nine discrepancy blocks below `1000`, all satisfy `v_3(y_{3m}) != v_3(y_{3m+1})`, while endpoints agree for `m = 41, 68, 122, 203, 284, 311` and differ for `m = 123, 149, 230` (`(5,4,4)`, `(7,5,6)`, `(6,5,9)`).
- Regenerated `paper/fig_mod81_refute.pdf` changing the panel (b) title from "All counterexample blocks in 0 <= k < 1000" to "All Theorem 2 blocks in 0 <= k < 1000".
- Minor proof typo fix in Theorem 1 (`4 ≡ 1 (mod 3)`).

## 1.0.1 — 2026-12-22
- Post-release review fix: corrected the `0 <= k < 1000` discrepancy count across the Abstract, Section 4, Table 1 caption, and Figure 1(b) caption. In addition to the 6 drops from excess `>= 4` to `3` predicted by Theorem 2 (`k = 123, 125, 366, 368, 852, 854`), a full mod-`3^14` Hensel recursion reveals 12 further discrepancies invisible modulo 81: 2 drops from excess `5` to `4` at `m = 203` (`k = 609, 611`) and 10 rises above the Kummer excess (`k = 204, 206, 367, 369, 447, 449, 690, 692, 933, 935`; e.g., `m = 68` gives `(5, 4, 5)` vs `(4, 4, 4)`), for 18 total failures below 1000 (8 drops, 10 rises) and 0 excess-3 cancellations.
- Clarified Table 1 and Figure 1(b) captions to refer to counterexample blocks of the family of Theorem 2 and noted that verifier check (4) scans drops to 3 only.
- Extended `verification/verify_mod81_refute.py` with check (5) running the full mod-`3^14` Hensel recursion across `0 <= k < 1000` (`430/430` checks, dual-mode `-I -B` vs `-I -B -O` identical).
- Added standalone `Open Questions` and verbatim `Acknowledgments` sections before `AI Disclosure`; updated `CITATION.cff` and `RUN_RECORD.md`.

## 1.0.0 — 2026-12-19
- Initial release.
- Proved exact all-order mod-81 square-root and Frobenius closed form (Theorem 1).
- Refuted the all-order Kummer 3-adic valuation law and length-3 block constancy via the infinite family `m = 81*q' + 41` (Theorem 2). *(Correction note, v1.0.3–v1.0.5: narrowed to the empirical Kummer-type valuation law from our prior note, not Kummer's 1852 theorem.)*
- Certified exact minimality at `k = 123` (`m = 41`, `[3, 4, 3]` vs `[4, 4, 4]`) and zero excess-3 cancellations on `0 <= k < 1000` (Corollary 3).
- Added standalone read-only verifier `verification/verify_mod81_refute.py` (`423/423` checks, 4-way clean-room identical).
