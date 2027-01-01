# Changelog

## 1.0.3 (2027-01-01)

- **Theorem 5(2) (`c_*` infimum fix):** Following post-release review, replaced the incorrect identification of `c_*` with Bernstein's limit `0.2801...` by the infimum `c_* := inf_{k>=1} k E_k(|u|;[-1,1]) > 0` (positive since `|u|` is not a polynomial and `k E_k(|u|;[-1,1]) -> 0.2801...`), keeping the `Omega(B)` degree bound valid for all `k >= 1`. Also replaced two occurrences of `novel` with `new` and `archive root` with `unpacked folder`.

Post-release review revision over version 1.0.2 (`doi:10.5281/zenodo.25838207`):

- **Theorem 3 proof (unbiased tuple estimator)**: Replaced the erroneous repeated-coordinate estimator statement (`z_j/q` per factor) with the distinct-coordinate tuple estimator `z_{j_1}...z_{j_m} / q^{|{j_1,...,j_m}|}`, dividing by `q` once per distinct coordinate so repeated coordinates are not overcounted; the second-moment bound remains valid unchanged.
- **Verifier & Table 1 (`ExLB` column)**: Replaced `ex_lb = nu0 * 73/100` (threshold `1/4`) in `verify_logistic_erasures.py` with `ex_lb = 2 * nu0 * 4731813637/14648437500` (3-term JS series lower bound at `t_0 > 19/25`, threshold `1/6`). Updated Table 1 `floor(10^4 ExLB)` entries for `K=1..4` to `2772, 2568, 2472, 2414` and documented the definition and JS lower bound in the caption.
- **Theorem 2 proof sketch (quantifiers & conditioning TV bound)**: Fixed absolute constants `c_q <= 1/20` (ensuring `1 + 2K <= d` for `d >= 3`) and `c = 1/4` (`E||W||_2^2 <= 1/16`, yielding `Pr[E^c] = e^{-Omega(K)}`), and simplified conditioning absorption via the triangle inequality to `TV(Q_0, Q_1) <= TV(Q_tilde_0, Q_tilde_1) + 2 Pr[E^c]`.
- **Theorem 4 item (2) statement & proof**: Updated Bernstein constant notation to `c_*` with `k >= 1` and explicit threshold `B > 4(eps + 7/10)` since `E_0(|u|;[-1,1]) = 1/2`.
- **Proposition 1 notation & metadata**: Clarified normalized atom `nu_0(0) = nu_1(0) >= 30/107 > 1/4` distinct from unnormalized `w_0 = 1/t_0`; bumped version to `1.0.3` (`2027-01-01`), removed unminted own-version DOI, and listed `10.5281/zenodo.25838207` (1.0.2) under previous public versions (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

## 1.0.2 (2026-12-31)

Post-release review revision over version 1.0.1 (`doi:10.5281/zenodo.25832159`; `verify_logistic_erasures.py` unchanged):

- **Theorem 2 proof sketch (quantifiers, definitions, conditioning, erasure of coordinate 1, Le Cam)**: Defined `K = max{1, floor(c_q min{d, sqrt(B)})}` with `c_q <= 1/2` (`1+2K <= d`, `48K^2/B < 1/4`), `c in (0, 1/2)`, and `B >= B_0(q) >= 5` (`||w_i||_2 = sqrt(16 + B^2/4) <= B`). Explicitly defined `Q_i`, `mu_{i,y}`, `a_A`, `V_A`, noted that the constant first coordinate `1/2` carries no erasure information, added conditioning absorption (`Pr[E] = 1 - e^{-Omega(K)}`), and added the Le Cam two-point step transitioning from TV distance to `N >= Omega(eps^-1) exp(Omega_q(min{d, sqrt(B)}))` with `delta < 1/4`.
- **Theorem 2 proof sketch (`JS > 0.32` derivation)**: Added the 3-term series lower bound `JS = sum_{k>=1} t_0^{2k}/(2k(2k-1)) > 4731813637/14648437500 = 0.32302... > 0.32` at `t_0 > 19/25` and noted the sharper constant `0.18113...` from `nu_0 > 30/107`.
- **Theorem 3 (proof added)**: Added a full proof covering convexity and uniform error `(B^2/8)(2 eta_r + eta_r^2)`, Bernstein ellipse degree choice `r = O(max(1,B) log(max(2,B^2)/eps))`, monomial-basis coefficient norm (`|T_k(i)| < 3^k`), unbiased erased-monomial SGD variance `q^{-D}` citing Kou--Wang--Meka Section 3, and confidence boosting.
- **Theorem 4 (general `B` cap proof and Bernstein constant)**: Added the moment-matching risk-transfer proof for general `B > 0` (`|L_0(w)-L_1(w)| <= 2E_K`, Bayes-risk sum `<= 4E_K`) and specified Bernstein's constant `c_0 = 0.2801... > 0` and `eps in (0, 1]` in part (2).
- **Proposition 1 proof (closed-form product formulas)**: Inserted the Euler product `Pi_1(K) < sinh(pi/2) = 2.30129... < e` (sharpening the `r=1` row-sum term to `0.08278... < 1/10`), confirmed the diagonal `m=r` factor `0.5*(1+Pi_r) <= Pi_r`, and derived the `Pi_{k+1}(K) <= 2e^{5k^2}` tail bound with total row sum `< 0.083 < 1/10`.
- **Theorem 1, Table 1 caption, bibliography `[issue394]`**: Added held-out validation accounting line in Theorem 1; noted rational stand-ins (`t_0=19/25, eps_1=9/250, eps_2=10^-6`) and why `K=5,6` show `--` in Table 1 caption; added title and URL (`https://github.com/the-omega-institute/trureturing-research/issues/394`) to `[issue394]`.
- **Metadata**: Bumped version to `1.0.2` (candidate `1.0.2`), moved `10.5281/zenodo.25832159` to previous public versions alongside `10.5281/zenodo.25826155`, omitted unminted own-version DOI, and refreshed `README.md`, `CITATION.cff`, `RUN_RECORD.md`, and root-relative `SHA256SUMS`.

## 1.0.1 (2026-12-31)

- Post-release review revision over version 1.0.0 (`doi:10.5281/zenodo.25826155`), released as `doi:10.5281/zenodo.25832159`.

## 1.0.0 (2026-12-31)

- Initial public version (`10.5281/zenodo.25826155`).
