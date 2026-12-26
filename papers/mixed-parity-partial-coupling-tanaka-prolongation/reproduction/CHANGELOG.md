# Changelog

## Version 1.0.2 (2026-12-24)

Revisions addressing a post-release review of version 1.0.1 (`doi:10.5281/zenodo.25548325`):

- **External attribution & baseline reference (References, Section 1)**: Added Tanaka (1970, *J. Math. Kyoto Univ.* 10, 1--82), Zelenko (2009, *SIGMA* 5, 094, `doi:10.3842/SIGMA.2009.094`), and Doubrov--Radko (2010, *J. Lie Theory* 20, 525--541, `doi:10.5802/jolt.608`). Added a Section 1 paragraph grounding the definitions of $\mathfrak{g}_0$ and $\mathfrak{g}_1$ in Tanaka (1970) and Zelenko (2009) and situating the construction alongside Doubrov--Radko (2010). Corrected the baseline reference (`10.5281/zenodo.25066510`, v1.0.1 `10.5281/zenodo.25079032`) to match the actual deposit metadata (`H. C. Jung`, *Jacobi obstructions for four candidate weighted bracket tables*, 2026).
- **Jacobi identity and fundamentality proof (Section 1)**: Added a complete proof that the brackets (1) satisfy the Jacobi identity for every valid configuration $(\mathbf{a},C)$ and that $\mathfrak{m}(\mathbf{a},C)$ is fundamental ($\mathfrak{g}_{-1}$ bracket-generates and $\mathfrak{z}(\mathfrak{m})\cap\mathfrak{g}_{-1}=0$).
- **Theorem 1 sufficiency (Section 2)**: Completed the sufficiency proof by explicitly verifying preservation of cross-chain brackets $[c_{i,k},c_{j,l}]=0$ ($i\ne j$) and central brackets $[e,w_i]=[v_j,w_i]=0$. Added a one-line remark explaining sharpness of the $m\ge 2$ hypothesis.
- **Base field, Theorem 2 details, and presentation**: Specified the base field explicitly as $\mathbb{R}$. Expanded Theorem 2's proof to verify $(e,w_i)$, $(v_i,c_{i,a_i})$, and remaining pairs explicitly. Moved revision history out of the Abstract into this changelog. Expanded subject keywords and added `https://www.transoperability.org/` to the Page 1 author block.
- **Verification reporting (`verify_mixed_parity_prolongation_20261215.py`, Section 3, `README.md`)**: Renamed the six-category static AST check token from `AST_SEVEN_ZERO` to `AST_SIX_ZERO` to match the six counted categories (`floats`, `asserts`, `div`, `floordiv`, `try`, `eval_exec`) and noted that all three negative controls run automatically without a `--negative` CLI flag.

## Version 1.0.1 (2026-12-23)

Revisions addressing a post-release review of version 1.0.0 (`doi:10.5281/zenodo.25311163`):

- **Theorem 1, eq. (2), Abstract, and Table 1**: Removed the unproved assumption `D(e) = alpha e` and included the general action `D(e) = alpha e + sum_{j in U} beta_j v_j`, `D(v_i) = gamma_i e + sum_j M_{ij} v_j`. Proved `gamma_i = 0` from `[v_i, v_k] = 0` (`m >= 2`), `beta_i = 0` for `i in C` from `[e, c_{i,a_i}] = 0`, and that `beta_j` (`j in U`) are unconstrained. Corrected the closed-form dimension formula to `dim g_0(a, C) = 1 + m + |U| + |{(i, j): i != j, j in U, a_i >= a_j}|` and updated the three representative witnesses (`(2,3), C={2}`: `4 -> 5`; `(2,3,4), C={2}`: `6 -> 8`; `(3,4,5), C={1,3}`: `5 -> 6`). Clarified in the proof why `D([v_i, c_{j,a_j}]) = 0` for `j in U` (via `M_{ji} = 0` for `i in C`).
- **Theorem 2 proof**: Added the missing `k + l = a_i + 1` cancellation check showing `[phi_e(c_{i,k}), c_{i,l}] + [c_{i,k}, phi_e(c_{i,l})] = kl((-1)^{k-1} + (-1)^k) w_i = 0`.
- **Theorem 3 (`r = 1`)**: Replaced the reference to skew-symmetry of `[v_i, c_{i,2}]` with the exact Jacobi obstruction on `(e, c_{i,r-1}, c_{i,r})` with `c_{i,0} := v_i` for all even `a_i = 2r >= 2`.
- **Verification and reporting**: Updated the count phrasing to `23 checks on 13 configurations`. Upgraded `verify_mixed_parity_prolongation_20261215.py` to solve for degree-0 derivations directly from the full Lie bracket table over all degree-preserving variables (including `beta_j` and `gamma_i`), verify `D_e` and `phi_e` directly on all basis pairs, and print the exact failing Jacobi triple for each negative control.
- **Formatting**: Added the four-part Open Questions section and standardized author metadata, Acknowledgments, and Use of AI tools sections.

## Version 1.0.0 (2026-12-15)

Initial release (`doi:10.5281/zenodo.25311163`).
