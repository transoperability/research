# Changelog

## Version 1.0.1 (December 24, 2026)

- **Scope & Rigor Narrowing (CRITICAL):**
  - Defined the linearized composite objective minimum `Phi(x_0)` explicitly and separated the unconditionally proved algebraic integrating-factor and switching identities (`Proposition 2`) from the non-convex `gamma*L > 1` upper-bound closure.
  - Reframed the two-regime large-step PGD bound as `Conjecture 1` (candidate bound) rather than a proved theorem, spelling out the Regime 1 weights `(alpha*D - C, C)` and Regime 2 `||v_1||` comparison and disclosing that Lean's `thm04`/`thm05` assume core inequalities `hI1`/`hI3` as hypotheses.
  - Narrowed GD middle-regime `H(u)` results to what is rigorously proved for general `L` (`Proposition 3`: strict concavity on `(0, 2L]`, exact unique maximizer `u*`, constrained maximum `max(2*mu, u*)`, and exact `u = 2*mu` improvement over CK Theorem 3.1). Moved general-`d` validity `F_1/F_0 <= H(u)` to `Remark 2` (open).
  - Corrected Cortild and Ketels (arXiv:2612.26582v1) citation from `Remark 3.2` to `Remark 3.3` throughout, and noted CK's `m in [-L, L]` range (tight for `m >= -mu`).
  - Fixed 1D GD proof WLOG (`g_0 = 0` trivial case separated; `g_0 > 0` by reflection) and cited Hong and Ling (arXiv:2611.06713v1, Proposition 3.3) for the `sqrt(f - f_star)` integration lineage.
- **Grid Alignment & Table Fix:**
  - Unified the step-`0.01` grid between PDF and `check_independent_pl_rates.py` (extended `m = 1` upper endpoint from `1.72` to `1.73`, since `1.73^2 = 2.9929 < 3`): `m = 0 -> 441/450` (9 ties at `s = 1.50`), `m = 1 -> 657/657`. Also reported the coarser step-`0.07` grid counts (`63/72` and `99/99`).
  - Fixed Table 1 row 4 (`(1/2, 1/2, 6/5)`): marked Kong and Gain columns as `--- (no Kong bound at m=1/2)` and `---` rather than comparing `m = 1/2` against Kong's `m = L` bound.
- **Metadata & DOI:**
  - Added concept DOI `10.5281/zenodo.25573157` alongside prior version v1.0.0 (`10.5281/zenodo.25573158`) in `main.tex`, `README.md`, and `CITATION.cff`; removed `"Zenodo DOI pending"`; replaced affiliation terms in `pdfkeywords` with topic keywords.
  - Added Lean scope disclosure (`thm04`/`thm05` hypotheses) directly in the Abstract.

## Version 1.0.0 (December 23, 2026)

- Initial private preprint package (`pl-rates-pgd-gd-1.0.0`, DOI `10.5281/zenodo.25573158`).
