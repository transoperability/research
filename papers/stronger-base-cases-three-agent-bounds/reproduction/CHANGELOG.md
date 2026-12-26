# Changelog

## 1.0.0
- Initial public manuscript and verification suite covering:
  - Cut-grid realization theorem and universal inclusion-order pigeonhole bound $M(n) \le n M(n-1) + 1$ ($M(3) = 4$ exact).
  - Explicit $66$-edge cut ordering yielding four singleton $12$-partitions covering $K_{12}$ (with independent fraction-arithmetic orientation check) and the resulting dyadic half-band improvement over Theorem 4.14 of Bei, Hummel, and Suksompong (arXiv:2612.14111v1).
  - Exact determination $\operatorname{MMSRank}(K_5, 3) = 5$ allowing arbitrary connected pieces, settling the next case after Proposition 4.13 of arXiv:2612.14111v1.
  - Linear three-agent lower bound $\operatorname{MMSRank}(K_m, 3) \ge \lfloor 2m/3 \rfloor + 2$ for $m \ge 6$, separation threshold $m^*(3) = 6$, vertex-only pigeonhole upper bound, and tight $K_6$--$K_9$ constructions.

### Revision Addendum (General-n Two-Edge Flip)
- Added Lemma (Monotone Index Fixed-Point Lemma), Theorem (General-n Two-Edge Flip Lower Bound: `MMSRank(K_m, n) >= floor((n-1)m/n) + 2` for all `n >= 3, m >= n`), Corollary and Table of singleton separation thresholds (`m=5,22,107` above `M(n)`; `m=6,23,108` above `M(n)+1`).
- Added `code/verify_general_n_two_edge.{py,c}` and `lean/GeneralNTwoEdgeFlip.lean`.
- Standardized verbatim `Acknowledgments.` and `Use of AI tools.` house statements.

## 1.0.1 (2026-12-23)
- Released as 1.0.1: version 1.0.0 was already published (10.5281/zenodo.25553997); this revision publishes the updated manuscript under the next version number.
- Added Section 4 (Sparse-Graph Phase Transition) after the complete-graph results: Theorem 12 (universal edge-count upper bound), Theorem 13 (clique with a pendant path of $m-r$ vertices, $M = \binom{r}{2} + (m-r)$, matching Theorem 12 up to factors depending on $n$), Theorem 14 (treewidth and feedback vertex set barriers), and Theorem 15 (anchor-star complete $n$-partite family $B_n(m)$).
- Added sanitized `code/verify_sparse_phase_transition.{py,c}` and `lean/SparsePhaseTransition.lean`.
- Updated Abstract, Table 4, and Open Questions.

## 1.0.2 (2026-12-23)
- Downgraded the unconditional claim $\operatorname{MMSRank}(K_5,3)=5$ and $m^*(3)=6$ exactness to proved $\operatorname{MMSRank}(K_5,3)\ge 5$ and $m^*(3)\le 6$, retaining the canonical finite-model enumeration (Gates 2--4) as upper-bound evidence pending a bridge lemma for arbitrary connected pieces.
- Fixed Theorem 13 (clique-tail lower bound) from the refuted $\Theta_n(\sqrt{M})$ all-regimes claim to $\Omega_n(\sqrt{M-m})$ (matching Theorem 12 up to $n$-dependent factors in the regime $M \ge 2m$).
- Reframed Theorem 14 as known barriers with explicit attribution to Bei, Hummel, and Suksompong (Theorem 4.16 and Lemma 4.17) and Elkind, Segal-Halevi, and Suksompong (IJCAI 2021), noting $(n-1)(\operatorname{tw}(G)+1)+1 = (n-1)\operatorname{tw}(G)+n$.
- Corrected the direction of the $\operatorname{MMSRank}(G,n)$ definition in the Introduction to match Bei, Hummel, and Suksompong (Proposition 4.1), replaced the Section 3.2 proof outline with the direct $n=3$ specialization of Theorem 9, and added $(via\ \operatorname{fvs}(K_m)=m-2)$ for the $m-2$ upper bound.
- Corrected the `ESS2021` bibliography entry title (`arXiv:2105.04755`) to *Graphical cake cutting via maximin share* (IJCAI 2021, pp. 161--167).
- Added minor proof-completeness polish to Theorem 2 (initial subinterval), Theorem 9 (multi-vertex piece edge-interval convention), Theorem 12 (Phase 1 identical-piece case, round agent removal, $n=2$ comparison), Theorem 15 (cases (a)--(c) and cross-block monotonicity), and Lean scope disclosure.
- Aligned version strings across PDF header, `README.md`, `CITATION.cff`, and package filename; replaced legacy stdout label in `code/verify_k12_cover.py` without changing any computation or FNV-1a hash.
## 1.0.3 (2026-12-26)
- Completed the $B_n(m)$ proof (Theorem 15) by explicitly stating representative-vertex monotonicity away from flipped edges $e_{01}, e_{02}$ and verifying the Lemma `lem:tarski` hypothesis ($b(i)=j\ne i \Rightarrow b(j)\ne j$).
- Tightened Phase 1 of the universal edge-count upper bound (Theorem 12) by noting connectedness and disjointness at the two boundary endpoints of $P$ in $e$ to justify the "at most 2" count.
- Updated the Verification section and `README.md` to note that the orientation check is Python-only and added the `-fsanitize=undefined` C99 build command.
- Streamlined the $K_5$ lower-bound proof by promoting Theorem 9 ($n=3, m=5$) to the primary argument while retaining the 64-triple check as corroboration.
- Added strict unknown-CLI-flag rejection (non-zero exit) across `verify_k12_cover.{py,c}`, `verify_k5_three_agents.{py,c}`, `verify_km_three_agents.{py,c}`, `verify_general_n_two_edge.{py,c}`, and `check_k12_orientation.py`.
- Added the explicit clique-tail lower bound $\operatorname{MMSRank}(G_{m,r}, n) > \frac{n-1}{n}\sqrt{2(M-m)} + 1$ alongside $\Omega_n(\sqrt{M-m})$ in Theorem 13.
- Clarified "asymptotic edge density $(n-1)/n$" in Theorem 15 and added the two-line restriction-plus-doubling derivation in Corollary 4 (`cor:dyadic`).
- Clarified the abstract result count and scope beyond three agents, removed the redundant $3 \le n \le 8$ bound note in Corollary 10, cleaned `pdfkeywords`, and aligned version metadata to `1.0.3` (omitting the prior version's `doi` field from `CITATION.cff`).
