# Changelog

## Version 1.0.3 (December 25, 2026) — Post-release review revision
Following post-release review of Version 1.0.2 (`doi:10.5281/zenodo.25614958`):
- **Must-Fix 1 (Theorem 1):** Added the complete Aczel-Belousov-Hosszu generalized associativity normalization proof on `M(K4)` with explicit quasigroup equations, bijections, coordinate relabeling, and citation (`zaslavsky2006`). Renamed theorem to "diagonal-pair forcing on M(K4)".
- **Must-Fix 2 (Theorem 2, F7*):** Completed the Csiszar-Korner double-Markov proof with explicit citation (`csiszarkorner1981`), the 7 circuit-hyperplanes of `F7*`, derivation of `H(T)=1` and uniformity on 7 values, and the conditional 7-tuple entropy check on singletons, pairs, and triples. Removed the invalid prior deduction.
- **Must-Fix 3 (Proposition 3, T8):** Replaced the single-matrix check with the full entry-forcing proof over an arbitrary field (`[I4 | A]`, zero diagonal, nonzero off-diagonal, six 2x2 minor conditions forcing common `t != 0`, `det A = -3 t^2`, `char F = 3`).
- **Must-Fix 4 (Attribution):** Corrected Kalantari-Khazaei attribution in Abstract and Introduction (they leave open for which integers `q` every `q`-entropic matroid is representable over a field; the next prime case is `q=7`).
- **Must-Fix 5 (Verifier PART 6):** Implemented PART 6 in `verify_non7_entropic.py` (nonlinear mate `g` orthogonality, non-affine check, 128/128 `M(K4)+e` subset ranks, `u+v-2y` sweep 49/49, `F7*` leg ranks and 7 circuit-hyperplanes, `T8` `det A = -3 t^2` check) plus `--negative-check-part6`, and updated the verifier docstring.
- **Recommendations 1–5 & Optional cleanups:** Removed orphan Cauchy lemma from main proof chain; clarified non-Desargues nondegeneracy and `{s_12,s_13,s_23}={p,q,r}`; added explicit `U_{2,5}` coordinates `(x,y,x+y,x+2y,x+3y)`; clarified `U_{2,6}` contraction simplification and undefined sketch symbols in Conjecture 4; added Beimel-Chor attribution for `q=2,3`; defined `not perp Z7` in Table 1 caption; refreshed metadata, `CITATION.cff`, and `SHA256SUMS`.

## Version 1.0.2 (December 24, 2026) — Post-release review revision
Version 1.0.1 was skipped during internal revision consolidation. Following post-release review of Version 1.0.0 (`doi:10.5281/zenodo.25547430`), Version 1.0.2 introduced diagonal-pair forcing, the nonlinear orthogonal-mate counterexample, narrowed non-Desargues/`T8` statements, downgraded non-Pappus to a conjecture/proof sketch, and removed undefined `M(i)`/`M(phi)`.
