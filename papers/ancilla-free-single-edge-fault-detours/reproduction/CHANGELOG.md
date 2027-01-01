# Changelog

## Version 1.0.1 (January 2, 2027)
Previous public version: Version 1.0.0 (doi:10.5281/zenodo.25405728; Concept DOI doi:10.5281/zenodo.25405727).

- Scoped optimality claims in the abstract and Theorem 2 to swap words confined to the plaquette path P4; global optimality over general k-dimensional grids is stated as open.
- Fixed the Theorem 2 proof parenthetical to note inversion number 6 and that each of the three edges is used twice (replacing the incorrect unique-coset-representative remark).
- Added Remark 1 and independent exhaustive BFS on the 2x3 grid with the faulty edge (A, B) removed (3 layers / 5 swaps for idle tau_{A,B}; 4 layers / 6 swaps for lockstep tau_{A,B} tau_{C,D}).
- Scoped Corollary 1 formulas explicitly to d_a >= 2 (adding the d_a = 1 case), conditioned the n_k = 4 uniform-bound remark on mu(4, u) <= 1 (noting mu(4, 2) is not tabulated in Eq. (1)), and added the exchange argument proving descending axis order minimizes max_a Delta_D_max(a) across all axes (verified on all 120 multisets with d in {2..6}, k in {2, 3, 4}).
- Repaired the pure-integer verifier (removed the silent fallback returning 1 for untabulated edges, removed dead stubs and the unconditional routes counter, added 2x3 grid BFS and 120-multiset checks, and made unknown CLI flags fail closed with exit code 2).
- Updated Section 3 and Appendix A to state honestly what the verifier independently checks vs. replays from Eq. (1), and decoded Table 1 column labels in its caption.
- Added verified external citations (Bapat et al. 2023, Chiew et al. 2024) and the Zenodo DOI for the 2D fault-detour predecessor (doi:10.5281/zenodo.25696760).
- Reformatted to A4 (595.276 x 841.89 pts) with the exact AI-use disclosure before References.
