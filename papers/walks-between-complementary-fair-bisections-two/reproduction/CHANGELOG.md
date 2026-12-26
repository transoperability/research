# Changelog

## 1.0.1
- Revised attribution after post-release review: credited the prior public trureturing project record (8 December 2026) and prior internal records (25547557, 25577844) claiming general proofs of Conjecture 4.13, and updated Open Question (2) to state both parts of Question 4.11 of Alon et al. (`cut <= k+2` and `cut <= k+C`).
- Added complete proofs in Section 4 for the three structural steps underlying the `Theta(m^2)` lower bound: empty boundary lines (`v=1`, `u=m-1`) and unit-step coordinate Lipschitz (`Lemma lem:lipschitz`), the unique two-edge portal reduction between Sheet 1 and Sheet 0 (`Lemma lem:portal`), and the exact zigzag leg-sum inequality (`Lemma lem:zigzag`).
- Softened the "match the universal upper bound" phrasing in the abstract and introduction to state that the lower bounds exceed `m^2/24` and, together with the universal upper bound `m^2-m+1`, give `L_2(m) = Theta(m^2)`.
- Aligned the canonical `D_2`-orbit census wording with Table 3 of Alon et al., added the explicit derivation of the four Burnside fixed-point terms, and noted that monochromatic necklaces have `L_2 = m` (leaving `L_2(m) = 4, 6, 8, 12` unchanged).
- Clarified the EF1 corollary query model (`O(log m)` sign evaluations of `v(A)-v(B)` along the walk for fixed `k=2`), deduplicated Case 0 walks, restricted the `L_2(N)` minimum to finite-distance pairs, and noted that the exhaustive 2,718 checks exclude the 10 monochromatic necklaces.
- Updated package metadata to version 1.0.1 (Concept DOI `10.5281/zenodo.25581668`, previous v1.0.0 `10.5281/zenodo.25581669`).

## 1.0.0
- Initial public-ready package proving Conjecture 4.13 of Alon, Grabarz, Grytczuk, and Więcławska (arXiv:2612.09956v1) for all two-coloured necklaces (`k = 2`) with a deterministic `O(m^2)` algorithm and Hobby-Rice-free EF1 corollary.
- Added the explicit infinite family `N_m` (`m >= 46`) proving `L_2(m) = Theta(m^2)` via two exit-barrier slices (`M_1: s = m`, `M_2: s = m + L - 1`), with exact BFS equality checked for `46 <= m <= 93` (48 graphs, 65,752 vertices, gap `0/48`).
- Added the Burnside canonical `D_2`-orbit census for `m = 4, 5, 6, 7` (`39, 135, 543, 2079` orbits; worst-case lengths `4, 6, 8, 12`).
- Bundled four exact-integer Python 3 / ISO C99 verifiers and two pure-`Init` Lean 4 source files.
