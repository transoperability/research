# Changelog

## 1.0.1 — 2026-12-24
- **Abstract & §2 (CRITICAL 1)**: Removed the false parenthetical `(independent of k)` from the description of $q_k = ((T_k/27)\cdot 2^{-1}) \bmod 3^{53}$ and noted explicitly that $q_k$ varies with $k$ (e.g., $q_{51} \neq q_{52}$).
- **Metadata note (CRITICAL 2)**: Confirmed the manuscript title remains *Exact Modulo $3^{56}$ Octadecic Lift of the Generating Series $y(\sigma)$*; the live v1.0.0 Zenodo metadata subtitle (`": First Octadecic Level, Zero-Gap Q9(σ)^(18), and B = 3^(11) Stability"`) is absent from and contradicted by this manuscript and must be stripped on repository update.
- **§1 & §2 (CRITICAL 3)**: Added explicit definitions for $\sigma$, the quartic Hensel lift ($c_3, c_2, c_1, c_0$, initial values $P(0)=20, R(0)=4, S(0)=6$, $\rho^2 = R$, $S=(P+2\rho)/4$), canonical representatives $T_k \in \{0,\ldots,3^{56}-1\}$, $q_k$, $Q(\sigma)$, $\gamma(\sigma)$, $y(\sigma)$, and $P_0(B), S_1(B), S_2(B), e_2(B)$, and clarified that the closure check is a self-consistency comparison against $d_k^{\mathrm{dir}}$ extracted from the same $q$-series.
- **Verifier (Must-Fix 4 & 5)**: Added reproducible CLI mutation flags (`--mutate {1,2,3}` and `--negative`, exiting `1` with `passed=87 failed=1`; unknown arguments exit `2`) and explicit exact-divisibility checks before every floor division (`T[k] % 27 == 0`, `(y[k] - gamma[k]) % 27 == 0`, `cw[k] % 3**vd0 == 0`, `total % 3**vden == 0`). Total checks increased from `85` to `88`.
- **§3 (Must-Fix 6)**: Replaced the vacuous base-block statement (`"agree with their 3^{55} reductions modulo 3^{55}"`) with their exact $3$-adic valuations $(3, 6, 3)$.
- **Bibliography (Must-Fix 7)**: Replaced the misattributed `Stanley` and `Rosen (2013)` citations with Kummer (1852) (for $3$-adic valuation of binomial coefficients / Catalan numbers) and Morita (1975) (for the $p$-adic Gamma function underlying factorial block decomposition).
- **House formatting**: Added `https://www.transoperability.org/` alongside `https://www.transoperability.com/`, Concept DOI `10.5281/zenodo.25542239`, prior release DOI `10.5281/zenodo.25542240`, and structured 4-part Open Questions (`Settled`, `Open`, `Decisive step`, `Start here`).

## 1.0.0 — 2026-12-21
- Initial release opening the three-level pure-octadecic window $3^{56}$–$3^{58}$ at `MOD_Y = 3^56 = 523347633027360537213511521` (`MOD_D = 3^53 = 19383245667680019896796723`).
- Verified newly active weight `c_18 mod 3^53 = 12922163778453346597864482` (`v_3 = 52`, `u_3 = u_9 = u_27 = 2`) and vanishing `c_19, c_20, c_21 mod 3^53 = 0`.
- Verified octadecic closure `0/120` and heptadecic-only ablation `39/120` (first `k = 36`, exact symmetric split `(13, 13, 13)`).
- Verified Frobenius-sparse `Q_3(sigma)^18 mod 3 = [(36,1), (45,1), (54,2), (63,2), (72,1)]` (5 terms, all multiples of 9, max shift `72`).
- Verified `B = 3^12 = 531,441` quadratic shift balance and direct-product congruence at `M_chk = 3^58`.
- Verified base block `k = 366, 367, 368` (`v_3 = 3, 6, 3`) and twin repunit tower `31 <= m <= 44` (coincidence at `3^55` at `m = 43`, vanishing at `m = 44`).
