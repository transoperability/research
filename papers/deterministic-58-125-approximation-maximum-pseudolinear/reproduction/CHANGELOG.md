## v1.0.3 (2027-01-01)
- Section 2.1, proof of Theorem 1: corrected the closing parenthetical on $K_1+C_4$ following post-release review so it accurately states that the bound $8$ is attained (at most $4$ spoke--rim crossings, each weighted by $\deg_F(u)=2$, giving $2\cdot 4=8$), while on $K_4$ the bound is $3$ and the observed maximum is $2\cdot 1=2<3$.
- Rebuilt `main.pdf` and refreshed `README.md` and `SHA256SUMS`. Verifier `verify_convex_crossing_approx.py` unchanged.

# Changelog — Version 1.0.2 (from 1.0.0)

Concept DOI: `10.5281/zenodo.25848941` (prior version 1.0.0: `10.5281/zenodo.25848942`).

## Summary of Repairs

1. **Affine minorant bound replacing Jensen step (Theorem 3):** Removed the invalid `h_GW` definition and Jensen step. Replaced with positive-slope affine minorants `L_j <= g` on `[0,1]` where `g(rho) = (1/pi) arccos(1 - 2*rho)`, explicitly stating why `L_j <= g` holds across both `[0,1/2]` (concave) and `[1/2,1]` (convex) from certified endpoints `0` and `1`.
2. **Bald §6 setup and explicit `R` derivation (Theorem 2, Table 1):** Added the hub threshold rule (`7m/8`, else `delta*m`), the exact definition of `b_1` (vertex-disjoint edge pairs with exactly one end in `H`), the crossing upper bound `C <= b_1 + sum_i c_i + (y + p/2)M + zm`, `c_i <= min(x_i M, kappa*p^2)`, term-by-term correspondence table for `R`, error absorption into `max pcr(G) >= 0.0207*m^2`, and `p = 0` / single-hub handling.
3. **Explicit `c_{h,i}` and odd-cycle triangle contraction `p_{2o}` (Theorem 3):** Defined Tier 2 `c_{h,0}, c_{h,2}` and Tier 3 `c_{h,1}, c_{h,2}, c_{h,>=3}`, and explicitly defined odd-cycle contraction (even cycle of length `L` -> `L` edges of `p_0`; odd cycle of length `L` -> `L-3` edges of `p_0` and `3` edges of `p_{2o}`, contributing `p_0 + (2/3)p_{2o}` to both `M` and `q`).
4. **Monotonicity and `s`-elimination identity (Theorem 2):** Replaced the invalid claim about `Delta` with the correct independence of the cap term `M(X_0 + s*t_0)`. Added the `s`-elimination identity `b_1^(2)(s, X_0) >= max(0, x(x - t_0))` for `x = X_0 + s*t_0`, proving monotonicity in `kappa`, `M`, and `q`.
5. **Calibrated claims and attributions (Title, Abstract, §1, §5):** Added `(1 - epsilon)` to the title and abstract; accurately credited Bald (2026) with conditional-expectation derandomization and Proposition 6.1 (`1/2` existential factor); marked table thresholds as numerical (not box-certified); scoped `0.475928` to the zero-hub regime with Goemans--Williamson alone.
6. **Derandomization pinpoint (§2.4):** Cited Mahajan--Ramesh (1999) Section 3 for the linearized pessimistic estimator per minorant `L_j` with `epsilon/4` SDP tolerance, moved Sivakumar (2002) to supplementary context, and described Step 3 exact conditional expectations.
7. **Verifier CLI, equality examples, and bibliography (§2.1, §4, References):** Patched `verify_convex_crossing_approx.py` to exit `2` on unknown/invalid arguments; noted `-O` strips assertions and `L_0` relies on Goemans--Williamson (1995); weakened Theorem 1 hypothesis to `deg_F(u) >= d` for `u in U_h` and corrected the `K_1+C_4` and `K_4` remarks; completed bibliographic entries for BJL (2016), Chimani et al. (2018), and Sivakumar (2002).
8. **Metadata alignment:** Ordered `B2AGI`, `Transoperability`, `Theory of Transoperability`, `ToT` first in both `pdfkeywords` and `CITATION.cff`, and removed the unminted top-level `doi:` field from `CITATION.cff`.
