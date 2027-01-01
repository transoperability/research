# Changelog

## 1.0.3 (2027-01-01)

Revisions addressing post-release review:

- **Factorization derivation:** Inserted the explicit identity $c_r(d) = \frac{d}{r(r-1)}\binom{d-2}{r-2} = \frac{1}{d-1}\binom{d}{r}$ and the Vandermonde derivation removing the $r=1$ term $d$ before equation (1).
- **Non-symmetry remark:** Retained the correction removing the false $(d, \hat{a})$ symmetry claim and added explicit counterexamples $g_3(2)=2\neq 3/2=g_2(3)$, $\Delta(3,2;4,3)=3/2\neq 1=\Delta(4,3;3,2)$, and $\Delta(4,2;3,2)=4/3\neq 3/2=\Delta(3,2;4,2)$.
- **Higher-order total positivity upgrade:** Added Theorem 3 proving $\mathrm{STP}_\infty$ via the Cauchy--Binet formula and Gessel--Viennot (1985), closing the former open question on order $r\ge 3$.
- **Degree-difference invariance:** Replaced the former rational-degree question with the exact invariance $\deg(\text{den})-\deg(\text{num})=k-s$ under common-factor cancellation.
- **Corollary 2 proof:** Added the one-line proof of the $k\to\infty$ decay rate $\Theta(k^{1-\hat{a}})$.
- **Notation clarity:** Specified centre weight $k$ and leaf weight $1$ in $K_{1,s}(k,1,\dots,1)$ and defined $d_v(\mathbf{k})$ and $d_u$.
- **Bibliography:** Added Karlin (1968), Gessel and Viennot (1985), and the series concept record (`10.5281/zenodo.25435403`).
- **Verifier (`verify_h104.py`):** Removed `float()` formatting from failure output, added explicit checks for $c_r(d)=\binom{d}{r}/(d-1)$, non-symmetry counterexamples, all $1{,}225$ order-3 minors ($2\le d,\hat{a}\le 8$, minimum $1/6$), and the base order-4 minor ($1/24$); added `--negative` mutation check (exit 1) and strict rejection of unknown CLI arguments (exit 2). Documented consecutive-budget scope $\hat{a}_2=\hat{a}_1+1$ in Section 3.
- **Metadata & packaging:** Updated `CITATION.cff` (`type: article`, `license: "CC-BY-4.0"`, version `1.0.3`), added `Key idea` box, removed legacy secondary domain from `README.md`, and packaged flat ZIP root.

## 1.0.1 (2026-12-21)

- Removed false $(d,\hat{a})$ symmetry claim following post-release review; replaced `"symmetric duality"` with `"two-sided decay"` in abstract.

## 1.0.0 (2026-12-20)

- Initial release (`10.5281/zenodo.25435404`).
