# Changelog

## 1.0.2 (2027-01-01)

Revisions addressing post-release review:

- **Self-contained STP2 proof & citations (must-fix 1):** Added Lemma 1 proving $\mathrm{STP}_2$ of $g_{\hat{a}}(d)$ directly via Vandermonde factorization and the Cauchy--Binet formula, and added a full bibliography citing Karlin (1968), Gessel--Viennot (1985), the companion $\mathrm{STP}_2$ record (`10.5281/zenodo.25435404`), and the concept record (`10.5281/zenodo.25435532`).
- **Single-term monotonicity direction fix (must-fix 2):** Corrected the Introduction from "strictly decreasing" to "strictly increasing" for $s>k\ge 2$, with exact values $W(3,\hat{a})/W(2,\hat{a})=3, 7/2, 4, 9/2$ at $\hat{a}=2,3,4,5$.
- **Abstract star precondition (must-fix 3):** Added the required hypothesis $k_0\ge 2$ (so $D_{\mathrm{block}}>0$) for star blow-ups in the abstract, and clarified that $K_3(1,2,5)$ has minimum ratio $39/16>1$.
- **PDF title metadata fix (must-fix 4):** Removed the leaked `"textbf"` command from `pdftitle` and restored `n_min=3` and `n_min^tree=4`.
- **Global $K_3$ uniqueness for all $\hat{a}\ge 2$ (must-fix 5):** Upgraded `verify_h107.py` with an exact integer Cauchy root bound on $\Delta(\hat{a})$ over all sorted $K_3$ triples with $N\le 9$, certifying globally for all $\hat{a}\ge 2$ that no $K_3$ blow-up with $N\le 7$ is non-monotone, $(1,2,5)$ ($N=8$) is uniquely minimal, and $(1,2,6)$ ($N=9$, $R(2)=9/4>R(3)=28/13<R(4)=263/123$) is the next witness.
- **Verifier & exposition improvements:** Added explicit `UB` and `F` definitions and $W(1,\hat{a})=0$, refined the Karlin variation-diminishing sign-change remark to `(-\lambda, 4, -\lambda, 1)`, explained `MIN_ORDER_CHECKS=623`, and added `--negative` (exit 1) and strict unknown-argument rejection (exit 2) to `verify_h107.py`.
- **House rules & packaging:** Added `T1`/`lmodern`, `Key idea` box, exact 4-line author block, `CITATION.cff` (`type: article`, `CC-BY-4.0`, version `1.0.2`), removed legacy secondary domain from `README.md`, and packaged flat ZIP root.

## 1.0.0 (2026-12-20)

- Initial release (`10.5281/zenodo.25435533`).
