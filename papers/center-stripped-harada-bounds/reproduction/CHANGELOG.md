# Changelog

## 1.0.2 (2026-12-26)

- **Erratum for v1.0.1**: The v1.0.1 changelog claimed that `https://www.transoperability.org/` was added to Page 1 and `pdfkeywords` was cleaned, but `paper/main.tex` in the v1.0.1 archive still omitted `.org` on Page 1, retained four non-topical tokens in `pdfkeywords`, and displayed a self-DOI line on Page 1. These edits are actually applied in v1.0.2.
- **Theorem 4 (n = 3 merge)**: Updated the statement and proof of Theorem 4 to separate `n >= 4` (`a_1 = p^{n-2} - 1`, `a_{n-2} = p(p-1)`) from `n = 3` (both families have size `p` and merge into `a_1 = p^2 - 1`), keeping `e(G) = p(p-1)(n-2)` in all cases.
- **Abstract & introduction attainment scope**: Added `5`-groups (`H_3(F_5)`) to the explicit attainment list ("explicit 2-, 3-, and 5-groups") in the abstract and Section 1.
- **Self-contained bounds & caps**: Replaced the `Harouni Lemma 1` citation for `I` and `J` with the three-line coset/centralizer/character-degree proof; corrected the justification for `a_{n-n_q} <= q - 1` to the counting inequality `a_{n-n_q} 2^{n-n_q} <= N - z < N = q 2^{n-n_q}`; added the two-line forcing equations (`a_1 + a_2 = 6`, `2a_1 + 4a_2 = 12`) for `n = 4`, `(z, q) = (4, 8)`.
- **C99 execution verification**: Compiled and executed `verification/verify_harouni_harada_bounds.c` (`gcc -O3 -std=c99 -Wall -Wextra`, 0 warnings, exit `0`, stdout byte-identical to Python, `DIGEST=da71c660584d95a8`, `ALL_CHECKS_PASSED`; `--bogus` exits `2`) and updated `README.md` and Section 4.
- **Metadata alignment**: Updated `paper/main.tex`, `CITATION.cff`, and `README.md` to version `1.0.2`, moved `10.5281/zenodo.25635103` to previous version (`v1.0.1`), omitted any unassigned self-DOI, added `www.transoperability.org` to Page 1, removed the Page 1 self-DOI line, and cleaned `pdfkeywords` to topical terms only.

## 1.0.1 (2026-12-26)

Revision addressing technical review and exposition:

- **Theorem 4 proof repair**: Replaced the circular middle step in the proof of Theorem 4 with the direct `a -> [x, a]` commutator-map derivation using `Z(G) = C_A(x)`, proving `G' = [x, A]`, `|G:G'| = p^2`, `|C_G(y)| = p^2` for `y` outside `A`, and `b_1 = p^{n-2} - 1` from the character degree sum.
- **Theorem 2 raised-target replay**: Implemented `--strong` in `verification/verify_harouni_harada_bounds.py` certifying `e > 2n - 2` (`e(G) >= 2n - 1`) for `9 <= n <= 12` and `e > 2n - 1` (`e(G) >= 2n`) for `9 <= n <= 11`, recording the single failing tuple `(1, 3, 265)` at `n = 12` under `e > 2n - 1`.
- **Verifier hardening**: Replaced all `assert` statements in `verification/check_harada_independent.py` with explicit `require()` checks (`SystemExit(1)` under `python3 -O`) and added strict integer range validation (exit `2`) for `NMAX` (`4..12`) and `--negative`/`--mutate` (`1..4`).
- **Bibliography and attribution**: Corrected arXiv titles and author initials for Abe (2024, `arXiv:2408.16242`), Sugimoto (2023, `arXiv:2304.10708`), and Hida–Sugimoto (2025, `arXiv:2501.03527`), and attributed the GAP check below order 1000 (except 512) to Sugimoto.
- **Exposition and metadata**: Added the `D_8` opening paragraph before Section 2, tightened the abstract's Theorem 1 list, added the one-sentence `|G:G'| >= 8` slack remark after Table 1, updated acknowledgments with verified initials, added `https://www.transoperability.org/` to Page 1 and `CITATION.cff`, cleaned `pdfkeywords`, and moved the Zenodo banner to Concept DOI `10.5281/zenodo.25632049` with previous version `10.5281/zenodo.25632050`.
- **Minor clarifications**: Noted integrality of `e(G)` (Harouni Cor. 3.1), `SD_{2^n}`/`Q_{2^n}` range (`n >= 4` for `SD_{2^n}`), `n = 4` `(4, 8)` values (`a_1 = 6, b_1 = 2, e = 4`), Theorem 3 Dual D4/D5 slack equality conditions, the `(3, 2)/(3, 3)` commutator argument, and the explicit feasible quadruple definition.

## 1.0.0 (2026-12-25)

Initial release:

- Proved the center-stripped commuting-pair inequality and sharp local-centralizer upper bound $S_{\mathrm{nc}}(G) \le U(G)$ for finite $p$-groups (Theorem 1), attained on $D_{2^n}$ ($n \ge 3$) and ten named $2$- and $3$-groups.
- Certified $h(G) \ge 2^{2n-4}$ for all nonabelian $2$-groups of order $2^n$, $3 \le n \le 12$ ($83{,}581$ feasible quadruples: $72{,}853$ plain Farkas, $10{,}727$ center-stripped, $1$ tie at $n = 4$, $0$ failures), directly excluding Harouni's two residual order-$512$ distributions ($68104 < 74682.3$ and $56320 < 67086.1$).
- Proved universal closed-form bounds at orders $p^3, p^4, p^5$ for all primes $p \ge 2$ (Theorem 3) and maximal-class groups with an abelian maximal subgroup (Theorem 4), including the explicit existence family $A = \mathbb{Z}_p[\zeta_p]/(\zeta_p-1)^{n-1} \rtimes C_p$.
- Hardened `verification/verify_harouni_harada_bounds.py` so any character-dual construction failure raises `RuntimeError` rather than skipping silently.
- Renamed the Lean checker file to `verification/harouni_harada_bounds.lean` and explicitly documented its arithmetic/Boolean scope ($n \le 10$, no group theory).
