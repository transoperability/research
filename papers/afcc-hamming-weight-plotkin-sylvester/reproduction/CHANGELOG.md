# Changelog

## Version 1.0.2 — December 24, 2026
- Post-release review repair (supersedes v1.0.1, DOI `10.5281/zenodo.25577961`; Concept DOI `10.5281/zenodo.25577960`):
  - **CRITICAL (Origin formula):** Explicitly stated Hareesh--Rajan's refined Plotkin lower bound (`r_w >= ceil(4S/(M^2-1))` for odd `M`, `ceil(4S/M^2)` for even `M`, `2 <= M <= min(k+1,t+1)`) in Section 2 before Corollary 2.
  - **CRITICAL (Claim scope):** Replaced "+50%" with asymptotic coefficient `2 -> 3` (pointing to Table 1 for finite `t`), scoped the general `2t` baseline to `k >= 2` (noting `r_w(1,t_1,t_0) <= t` for `k=1`), scoped the `[3,4]` asymptotic range to `k >= 2t` using `liminf`/`limsup` (not asserting limit existence), and distinguished explicit `<= 5t` Construction 3 novelty from the `O(t)` GV/constant-weight existence bounds of `arXiv:2612.37558v1`.
  - **Refinements:** Replaced `+ O(1)` in Corollary 2(3) with the explicit lower bound `3t + 11/3 - (4*sqrt(6)/3)*sqrt(t+1) - 2/(3*(M+1))`; added the sharpness remark for `5` (`r_Syl(65537) = 5t - 5`); clarified Table 1 `Opt. M*` ties; made the integrality step `qm < 5t + 1 => qm <= 5t` explicit; added the Plotkin window argument to `Decisive step`; added `https://www.transoperability.org/` to the author block.
  - Verification scripts (`verification/*.py`, `verification/*.c`) and companion Lean 4 file (`proof_files/*.lean`) are byte-identical to Version 1.0.1.

## Version 1.0.1 — December 24, 2026
- Fixed misattributed bibliography entry `zhang2025` (now `rajput2025`: C. Rajput, B. S. Rajan, R. Freij-Hollanti, and C. Hollanti, *Proc. IEEE ITW*, pp. 851-856, 2025, `doi:10.1109/ITW62417.2025.11240404`) and updated in-text citation and Acknowledgements accordingly.
- Added DOIs to `lenz2023` (`doi:10.1109/TIT.2023.3279768`) and `premlal2025` (`doi:10.1109/TIT.2025.3575300`).
- Resolved two minor overfull hboxes in `paper/main.tex` for a clean `pdflatex` log. Verification scripts and Lean 4 file are byte-identical to Version 1.0.0.

## Version 1.0.0 — December 24, 2026
- Initial manuscript proving the exact closed form of `S(M, t)` for all `M >= 2` and `t >= M - 1` (with complete hand proof of the 1D cut integral and imbalance cancellation), the asymptotic lower bound `3t - (4*sqrt(6)/3)*sqrt(t+1) + O(1)` whenever `k + 1 >= M`, and the explicit `<= 5t` Sylvester-Hadamard Construction 3 AFCC parity family (crediting Construction 2 / Remark 6 of `arXiv:2612.37558v1`).
- Included dual-mode pure-integer Python 3 and ISO C99 verifiers (`TOTAL_FNV1A_64=9c0e760f11db7de0`, `CROSS_LANG_XDIFF=0`, 3 negative controls) and companion Lean 4 file.
