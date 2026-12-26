# Changelog

## 1.0.1 (2026-12-24)

Post-release review corrections to `paper/main.tex` and metadata (previous version `1.0.0`, DOI `10.5281/zenodo.25584599`; Concept DOI `10.5281/zenodo.25584598`):

- Corrected Eq. (1) from `S(gamma, delta) = sqrt(1 - 2(gamma^2 - 1) delta)` to `S(gamma, delta) = sqrt(1 + (gamma^2 - 1) delta)` with `delta = 2 eps / v_esc^2 >= -1/(gamma^2 - 1)` (dissociation losses: `0 <= delta <= 1`), matching TCR26 eqs. (11)–(12) and the accompanying verification scripts.
- Corrected the Proof of Theorem 1 to use `delta = (S^2 - 1)/(gamma^2 - 1)`, fixing the denominator factor of 2 in the intermediate `d_+` and `d_-` displays, and noted that `d_-` (`gamma >= 7`) is a formal branch outside the physical range `1 < gamma < 3`.
- Restricted Proposition 2's sonic-point statement to `gamma > 5/3` (adding the `1 < gamma <= 5/3` subsonic result), defined `D`, added the normalized profile relation `C_gamma Phi_gamma(D) = rho^((3 gamma - 5)/2)` and `C_gamma Phi_gamma(D_s)` evaluation, and scoped the Mach-number law wording from "universal" to "closed-form".
- Fixed Section 1's third bullet attributing `2^(5/2)/7`: it is the `gamma = 4/3` sound-speed ratio without dissociation (`delta = 0`), with `~0.60` when dissociation (`delta ~ 0.46`) is included.
- Fixed Eq. (14) (`Q(gamma)`) exponent on `B(gamma)` from `(5 - 3 gamma)/(2(gamma - 1))` to `gamma - 1`, and cited TCR26 eqs. (17) and (22) for `P(gamma)` and `B(gamma)`.
- Added a complete proof of Proposition 4 (first-order `O(sigma)` response at `gamma = 5/3`), explicitly stating the exact mass-flux (`3`) and entropy (`2`) invariants, linearized momentum cancellation, boundary values at `rho = 1`, and the definition of `f_1_tilde`.
- Updated package version metadata (`README.md`, `CITATION.cff`, `RUN_RECORD.md`, `CHANGELOG.md`) and regenerated `SHA256SUMS`.

## 1.0.0 (2026-12-24)

- Initial release accompanying the 8-page A4 manuscript on exact algebraic structure, closed-form sonic points, exact asymptotic radius ratios, and the `gamma = 5/3` first-order (`O(sigma)`) response in the time-steady spherical standing accretion shock model of Thompson, Coughlin, and Raives (2026, `arXiv:2612.28961v1`).
- Explicit attribution of all prior results in `arXiv:2612.28961v1` and classical references (Landau & Lifshitz §89, Bondi 1952, Lidov 1957, Parker 1958, Chevalier 1989, Houck & Chevalier 1992, C. Thompson 2000, Blondin et al. 2003, Fernández & Thompson 2009a,b, Pejcha & Thompson 2012, Raives et al. 2018, Kundu & Coughlin 2022).
- Dual-mode byte-identical Python exact verifiers (`verify_shock_exact.py`, `verify_shock_extended.py`, `check_independent_shock.py`) with 13/13 negative/mutation controls exiting with code `1`.
- Core Lean 4 file (`StandingShockExact.lean`) explicitly scoped to polynomial identities and benchmark arithmetic only.
