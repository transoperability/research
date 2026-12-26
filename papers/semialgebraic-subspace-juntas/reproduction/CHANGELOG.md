# Changelog

All notable changes to this reproduction package are documented in this file.

## [1.0.1] - 2026-12-24

Revisions following post-release review:

- **Attribution corrections**: Corrected the fourth author of the 1997 local-shattering reference from "Levi" to "Levy" (Avraham Levy, DOI `10.1162/neco.1997.9.4.771`) across the abstract, introduction, acknowledgments, and bibliography; updated the CKM (2019) JMLR title to *Tight lower bounds on the VC-dimension of geometric set systems* (`arXiv:1807.07924`); clarified the homogeneous vs. affine halfspace attribution to Aaronson–Lee–Li (2026), pp. 10–11, and stated the `sign(q) = 1 iff q > 0` convention explicitly.
- **Table 1 and linear-degree scope**: Added the non-constant / sensitive-vertex hypothesis on `b` to the caption of Table 1; split the linear-degree `l = 1, t > k` row into three explicit regimes (`t > k >= 2` with sensitive vertex, `k = 1, t >= 2` AND/OR, and `k = 1` XOR_t) and added the facet-based proof below Table 1; narrowed the abstract and Section 1 linear-degree `Theta(nt log t)` statements to `b in {AND_t, OR_t}`, `2 <= t <= k`, `n >= 4`.
- **Proof rigor and constants**: Replaced the Real Nullstellensatz citation in Step 3 of Theorem 2 with an explicit smooth-point relatively open piece argument on the truncated box `p_i + [-2,2]^k`; added the degree-`< l` linear independence check, explicit map definition `Phi_a(theta) = q_{i(a)}(Wx^{(a)})`, `z -> eps z` scaling, and sensitivity-vertex labeling finish in Step 4; expanded the `k = 1, l >= 2` construction (including the asymmetric odd-`l` AND/OR root placement); corrected the even-`l` cross lower bound from `8` to `2^l - 1 >= 3`; stated the `6/5` parameter-count tightness ratio explicitly.
- **Exposition and metadata**: Added the `W = C W_basis` rank-reduction factorization in Theorem 1, the analytic proof that the Grassmannian reduction ratio is `< 3`, and sharpened the low-sensitivity open question. Updated `CITATION.cff` and `README.md` to v1.0.1 with the concept DOI and `ℓ` symbol.
- **Verification**: Underlying integer, C99, and exact-rational verification scripts are unchanged and re-executed cleanly. Lean 4 binary remains absent in the packaging sandbox, so Lean replay was not re-executed.
