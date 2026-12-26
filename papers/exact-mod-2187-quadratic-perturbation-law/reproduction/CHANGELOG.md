# Changelog

## 1.0.0 — 2026-12-19
- Initial exact mod-2187 quadratic lift of the odd-cycle Luce-mixture Laurent tower.
- Proved `S_7 = 566193/32` vanishes mod 2187 and established the exact quadratic perturbation law `Q_81 = [0, 0, 10, 47, 47, 51, 54]`.
- Proved unconditionally that `quad_{3m+1} == 1 (mod 3)` for every `m == 2 (mod 3)` via `B(x)^2 == (1-x)^(-1) (mod 3)`.
- Certified `y_{3m+1} == 729*(1 + b_{floor(q'/3)}) (mod 2187)` across all 12 excess-5 blocks `q' <= 31`, refuting uniform `v_3(y_{3m+1}) = 6` at `q' = 3, m = 2309`.
- Aligned reference [1] title verbatim to *Generic Identification of Finite Luce Mixtures from Menu Variation* (arXiv:2612.24954v1).
- Added standalone 73/73 pure-Python exact verifier and two-panel vector figure.
