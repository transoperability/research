# Formalization Mapping — `CTLN_N6_CENSUS`

STATUS: COMPLETE

- `C1` -> `proof_files/CtlnN6Census.lean`:
  - `nonpos_poly_le_zero`: universal algebraic non-positivity exclusion over `beta = 2 + u >= 2`.
  - `geneson_family_strict_threshold_bracket`: exact sextic threshold bracket `u_* in (4/25, 1/6)` (`q*(6) in (29/25, 7/6)`).
  - `three_motifs_nonclique_and_nonisomorphic`: proves `M1` (`14638744592`), `M2` (`15712486416`), `M3` (`14638482704`) are nonclique (`11, 11, 12` non-edges) and pairwise non-isomorphic (`0` non-edge indegree vertex in `M2` vs none in `M1`).
  - `three_motifs_exact_positive_equilibria` & `hurwitz_2_3_strictly_pos_m12_m3`: positive integer fixed points (`10I+21N+200J` & `20I+41N+800J`) and strict positivity of Hurwitz minors `Delta_2, Delta_3`.
- `C2` -> `verification/verify_psyche_ctln_v1.py`, `witnesses/psyche_ctln_n6_witnesses.json`, `raw/psyche_ctln_n6.cpp`: exhaustive `1,540,944` canonical sieve (`v_elim=1,503,888`, `c_elim=34,030`, `surv=3,025`), exact Hurwitz filter (`h_fail=2,151`, `874` survivors), full exact polynomial/Z3 closure leaving strictly the `3` stable motifs and pinning `q*(6)` inside `(29/25, 7/6)`.
