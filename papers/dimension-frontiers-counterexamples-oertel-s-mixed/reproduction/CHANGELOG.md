# Changelog

## 1.0.4 (2026-12-25)

Post-release review remediation addressing all four required items (including both proof gaps) and header alignment:

1. **Convex-body realization lemma (`lem:convexbody`):** Added explicit definitions of `T_j` and `U_j` (`d >= 3`), completed the nonzero-slice non-enlargement proof via the same-cube vertex argument (Cheng–Kerger Lemma 4), and completed the depth bound across origin, tail, and anchor candidates using `g_j <= 0` on `T_l` (`l != j`), `U_l` being a `d`-simplex, and vertex tilting (Cheng–Kerger Lemma 3).
2. **`d <= 3` barrier scope and symmetry (`thm:nogo`):** Narrowed statements in the abstract, Section 3, Theorem, Remark, and Open Questions to state that the two-inequality certificate (positive surplus and halfspace cut) cannot hold for `d <= 3`, leaving open whether a sharper depth estimate could still yield a counterexample in the family. Added the `WLOG a >= b` symmetry (`x_2 <-> x_3`, `lambda <-> 1/lambda`).
3. **Convexity hypotheses and dummy-coordinate lifting (`lem:convexity`, `lem:lifting`):** Added explicit `d_0 >= 3`, `tau_w`, `m = MT/37`, and `m' = m` hypotheses to `lem:convexity`; extracted `lem:lifting` as a standalone general-`d` lemma using an `epsilon -> 0+` approximation (avoiding assuming infimum attainment).
4. **Bibliography and method attribution:** Corrected `ChengBasu2026` to `H. Cheng and A. Basu, A centerpoint theorem for three planar convex bodies, arXiv:2609.32953, 2026`; added GitHub URL to `CKRepo`; attributed the `1/d` convexity method (`lem:convexity`) and `e*Gamma_d` bound (`lem:ebound`) to Cheng–Kerger Lemma 5 and Theorem 2.
5. **Metadata and header alignment:** Replaced misleading `"Sharp Dimension Frontier (n >= 12, d >= 4)"` header text in the Python, C99, and Lean files with `"Covered Region (d = 4 with n >= 16; n >= 12 with d >= 5), d <= 3 Certificate Barrier"`. Clarified abstract certificate description (`seven rows at n=12, plus an eighth tail row at n=13`). Updated `RUN_RECORD.md` with exact `pdflatex` PDF byte size and SHA-256.


## 1.0.3 (December 24, 2026)
- Post-release review revisions in `paper/main.tex` and `scripts/check_geometry_independent.py`:
  - Restored Oertel's conjecture statement to convex bodies `C subset R^n x R^d` (`S = C cap (Z^n x R^d)`), replaced `Delta_d(R) subset R^{d+1}` with `B = conv(0, e_1, ..., e_d) subset R^d`, removed the discretization paragraph, and added Lemma `lem:convexbody` (general convex-body realization of the weighted skewed-cut construction with no-enlargement proof and depth upper bound).
  - Corrected Cheng and Kerger (`arXiv:2612.36253v1`) scope and attribution throughout: Theorem 1 `(13,5)`, Theorem 2 all `n >= 13, d >= 5`, repository counterexample `(12,5)`, and `2^-n/e` refutation for `n >= 13, d >= 10^6` (removed `(14,5)` and `(209,1178)`). Noted `n=13, d >= 296` is redundant as a sharp frontier and retained strictly for Theorem `thm:1e`.
  - Fixed Lemma `lem:tauw` sign definitions and proof (`-e_1` for `S=2c-1, a_1=a_2=1`; `+e_2` for `S=c, a_1=1, a_2=0`; `+e_3` for `S=c, a_1=0, a_2=1`), stated the balanced construction family to which Theorem `thm:nogo` applies, added `A > 21, L < MT` to Lemma `lem:convexity`, removed the unnecessary small-perturbation step at `h(x*)=0`, and clarified the sufficient-condition derivation in Theorem `thm:1e`.
  - Added concept DOI `10.5281/zenodo.25578004` alongside previous version `10.5281/zenodo.25578005`, cleaned `pdfkeywords`, and added `CKRepo`, `BasuOertel2017`, and `ChengBasu2026` references.
  - Updated `scripts/check_geometry_independent.py` to exit nonzero on failure, enforce strict tail cut `193(75+L) < 71A`, check `A > 21, L < MT`, and note `float()` is display-only.

## 1.0.2-rc1 (2026-12-24)
- Earlier delta review fixes (Lemma 7 continuity proof, Theorem 4 `a < b` and `d=1` fixes, Remark 1 dummy-coordinate lifting, standardized AI statement).

## 1.0.1-rc1 (2026-12-24)
- Corrected `Oertel2014` bibliographic entry and replaced `__import__('math').factorial(k)` in `scripts/check_geometry_independent.py`.

## 1.0.0-rc1 (2026-12-24)
- Initial release candidate.
