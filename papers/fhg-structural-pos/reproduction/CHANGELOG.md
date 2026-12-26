# Changelog

## Version 1.1.1 (25 December 2026)

- **Concept DOI:** `10.5281/zenodo.25555399`
- **Previous version DOI:** `10.5281/zenodo.25617015` (Version 1.1.0); `10.5281/zenodo.25555400` (Version 1.0.0)
- **Theorem `nd_upper` retracted to proved bound (CRITICAL fix):** Replaced the unproved v1.1.0 formula `(d + sqrt(d^2 + 8d(n-1)))/2` with the proved v1.0.0 bound `d(floor(sqrt(2n)) + 1)` across the abstract, Table 1, Theorem `nd_upper`, and Open Questions. Supplied the complete proof including the `M=1` case and the dichotomy on `M`. Kept the stronger formula strictly as an open conjecture (noting `PoS <= dM` and `PoS <= 2dn/(M-1)` alone do not imply it).
- **Cograph theorem (`thm:cograph`) expanded:** Explicitly defined triangle `H={z,x,y}`, independent set `A` (`a=b+rm-1`), independent set `B` (`b=floor((2rm-2r+1)/(r-1))+1`), Claim 1 and Claim 2 leading to the unique grand coalition, `OPT >= m(r-1)`, `SW({V})=2|E|/n`, and the all-`m` proof of `td=5, tc=3, cvd=3` via deleting `H` and induced-subgraph monotonicity from `G_gen(1,2)`. Added the one-line algebraic proof that `f(r+1)-f(r) > 0` for all `r >= 7`, proving global optimality of `r=7` over all integers `r >= 2`.
- **2-tree theorem (`thm:2tree_740`) expanded:** Explicitly defined hubs `a,c,s,b`, sets `X,Y,Z`, path `W`, total size `n=37k+60`, all five forcing inequalities, the 2-degeneracy / forest cap `< 10` across all 15 hub partitions, `OPT >= k/2`, and both the upper (`{a,s}` deletion) and lower (two disjoint cycles) bounds for `fvs = 2`.
- **Bibliography fix:** Corrected `Kaklamanis2021` to Kaklamanis, Kanellopoulos, Papaioannou, and Patouchas, *Theor. Comput. Sci.* **855** (2021), 1–15, DOI: `10.1016/j.tcs.2020.11.012`.
- **Proof completions & scope hygiene:** Added explicit proof of `PoS(G) <= tau*(G)` (Prop. `tau_star`); justified `y >= 1` and `OPT <= 2(n_1+n_2)` in `nd <= 3` Cases 5–6; added optimality proof for `Delta(G) <= 2`; made `H'_k/G'_k` proof self-contained; fixed `check_independent_pos_bounds.py` docstring `n <= 6` to `n <= 5`; distinguished `q=1..50` vs. `q<=300` verification ranges; added Lean invocation command to `README.md`; clarified retained v1.0.0 Lean artifact names/comments; cleaned topical `pdfkeywords`; added all three project URLs.

## Version 1.1.0 (25 December 2026)

- **Concept DOI:** `10.5281/zenodo.25555399`
- **Previous version DOI:** `10.5281/zenodo.25555400` (Version 1.0.0)
- **Correction to v1.0.0:** Fixed the feedback vertex number of the 2-tree construction (and of Hanaka–Ikeyama–Ono Theorem 3.2) from `fvs = 3` to **`fvs = 2`** (deleting `{a, s}` leaves a tree). Updated open question band from `fvs in {1, 2}` to **`fvs = 1`**.
- **New results integrated (from verified LM-53 package):** Cograph family `G_gen(m, r)`, sharpened 2-tree `PoS > (n-60)/740`, fractional vertex cover bound `PoS <= tau*`, and `nd <= 3` deviation tables.
