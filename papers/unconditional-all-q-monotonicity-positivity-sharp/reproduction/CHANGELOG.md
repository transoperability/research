# Changelog

## Version 1.0.4 (December 26, 2026)

- Post-release review revision of v1.0.3 (`10.5281/zenodo.25627056`):
  - **Required 1 (partition lattice endpoint):** Added explicit block-merging reduction and 1-block endpoint ($S_2^{(1)}=0\le S_2^{(2)}$) in Theorem 2 proof.
  - **Required 2 (audit CLI & einsum label):** Added strict CLI rejection (`exit 2`) for unknown flags and `--mutate` values outside `{1,2,3,4}` in `verification/verify_renyi2_independent_audit.py`; updated `verification/einsum_crosscheck.py` output label to `over random+degenerate states:`.
  - **Recommended & optional:** Repeated `(unnormalized integer amplitudes)` in Section 4; added $n=1$ von Neumann limit note in Introduction; softened `lean/Renyi2MultiEntropy.lean` header (`Intended zero ...`); added `www.transoperability.org` to page 1 author block; added `pdfauthor={Henry Chan Jung}` and cleaned `pdfkeywords` to topical terms only.

## Version 1.0.3 (December 25, 2026)

- Post-release review revision of v1.0.2 (`10.5281/zenodo.25617849`) addressing all 6 required items:
  1. Corrected Table 1 audit row from `q=4, (2,2,2,3)` to `q=3, (2,2,3)` and fixed P4 comment `(d_A, d_C, d_D) = (2, 2, 3)` in `verification/verify_renyi2_independent_audit.py`.
  2. Updated `q=3, n>=3` Open Questions in `paper.tex` and `README.md` to reflect Eriksson's (2026-12-17) unaudited claims, and added the priority cross-reference in Settled.
  3. Corrected Gadde et al. Sec. 7 positivity attribution (question left open, not proved) across `README.md`, `lean/Renyi2MultiEntropy.lean`, and `verification/verify_renyi2_monotonicity.py`.
  4. Narrowed Abstract verification scope to exact `Q[i]` test cases (`q=3,4,5`) and restricted `verification/einsum_crosscheck.py` to `q=3` so it terminates cleanly.
  5. Completed the `Eriksson2026` bibliography entry with author initial, full title, and URL.
  6. Corrected `permutation matrix` to `partial isometry` (a permutation matrix when `d_C = d_D = d`) in the sharp-bound attainment proof.
- Softened Lean header phrasing to match packaging environment (`not compiled in the packaging environment`); added `https://www.transoperability.org/` alongside `.com` in the header; removed stale v1.0.2 self-DOI and updated Previous version to `v1.0.2 (25617849)`.
- Note for Zenodo deposit metadata: ensure live title reads `Rényi-2 Multi-Entropy` (do not drop `-2`).

## 1.0.2 (2026-12-25)

- Post-release review revision addressing three required items, four recommended items, and three optional items:
  1. Cited the earlier public record by Eriksson (AIRR.SCIENCE ARR-2026-1BE1YEH6BD84FS4Q, v1, December 17, 2026) in the abstract, introduction, acknowledgments, README, and references, and replaced the novelty claim with an explicit priority assessment note.
  2. Narrowed the Jansma disproof scope from "$n \ge 3$" to "$n \ge 3$ and $q \ge 4$" and noted that the tripartite case $q = 3$, $n \ge 3$ is not settled by that construction.
  3. Added Gadde, Jain, and Kulkarni (SciPost Phys. 20, 086, 2026; arXiv:2406.17447) to the introduction, acknowledgments, and references, separating what this note explicitly proves from attribution to prior work.
  4. Clarified the shift-equivalence wording in Section 2, simplified the sharp-attainment proof via the orthogonal projection $B = M^\dagger M$, promoted Czech et al. (2026) into the Open Questions body alongside $q = 3, n \ge 3$, scoped the Lean file header title to match the abstract, and marked `einsum_crosscheck.py` as an optional unrecorded script in README.
  5. Clarified in the abstract that the sharp gap bound is for the entropy gap, stated that $\log$ denotes the natural logarithm, corrected the Liu et al. PRB title spelling, updated topical PDF keywords, and bumped the manuscript to Version 1.0.2 (December 25, 2026).

## 1.0.1 (2026-12-24)

- Post-release review revision addressing six required items:
  1. Scoped the Lean 4 companion file claims in the abstract, Section 4, README, and Lean file header strictly to the abstract Gaussian-integer matrix lemmas (noting the replica-contraction bridge is proved in the text and removing unverified compilation claims).
  2. Removed the unsourced parenthetical remark about the antisymmetric three-qutrit state from Section 1.
  3. Corrected the Jansma reference for $h_{0,1}(n) = 2 - 2^{2n-3}$ from Eq. (25) to the display following Eq. (28) (in `paper.tex` and Lean comments).
  4. Removed the duplicate website line in the author block, added `www.transoperability.org`, and set the page-1 version line to `December 24, 2026  Version 1.0.1`.
  5. Narrowed "exact algebraic dichotomy" to "the involution marker at $n = 2$" in the abstract, Proposition 5, Section 4, README, and Lean header comments.
  6. Restored the full conjecture range ($n > 0, q > 1$) and added Penington, Walter, and Witteveen (JHEP 05 (2023) 008, arXiv:2211.16045) to the version history and references.
- Standardized the `Use of AI tools.` paragraph and updated package directory name to a public slug.

## 1.0.0 (2026-12-23)

- Initial release of the manuscript proving all-$q$ Rényi-2 multi-entropy positivity, monotonicity on $\Pi(q)$, exact Lagrange $2 \times 2$-minor gap formula, rank-one equality characterization, sharp Cauchy–Schwarz upper bound, and the $n = 2$ vs. $n \ge 3$ cyclic-shift Hermiticity dichotomy.
- Positioned explicitly as the all-$q$ extension at $n = 2$ of the $q = 3$ case proved by Liu, Zhang, Ohyama, Kusuki, and Ryu (Phys. Rev. B 112, 125160, 2025), contrasting with Jansma's disproof for $n \ge 3, q \ge 4$ (arXiv:2612.25622v1).
- Bundled two independent pure-rational $\mathbb{Q}[i]$ Python verification scripts (dual-mode `DIFF=0`, `AST_VIOLATIONS=0`, negative/mutation tests exit 1), a NumPy `einsum` cross-check script, and a companion pure-`Init` Lean 4 formalization source file.
