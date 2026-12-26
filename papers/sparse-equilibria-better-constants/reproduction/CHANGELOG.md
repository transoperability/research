# Changelog

## Version 1.0.1 (2026-12-25)

- Corrected Theorem 2 (round bound) to use the summed-gain hypothesis of eq. (16) in arXiv:2612.12219v1, value-bin coloring, padding elements, and Chen et al.'s tower convention $\mathrm{twr}_1(x)=x$.
- Added the $\varepsilon/20$ primal/dual LP accuracy derivation for $\delta=0.9\varepsilon$, unified Table 2 on round height ($6\lceil 8/\varepsilon\rceil+1$ and $6\lceil 16/\varepsilon\rceil+1$), and disclosed $(r,m)$ optimization.
- Corrected $i_{\max}=\lceil 1/\gamma\rceil+1$ in Theorem 3 (NFCCE), supplied full telescoping, binary-search invariant, and mixing-algebra proofs, and scoped the theorem strictly to exact saddle points.
- Completed Lemma 1 ($B^*(r)$) and Proposition 1 (averaging LP) proof steps.
- Tightened five prior-work attributions (including Proposition 4.4's $(1-c)/T+\varepsilon(1-c)/2$, footnote 4, and Theorem 6 non-comparability) and updated open question 3 for general-game NFCCE existence.
- Added `Changes from Version 1.0.0` section, updated `README.md` and `CITATION.cff`, and cleaned PDF metadata keywords.

## Version 1.0.0 (2026-12-25)

- Initial release of *Better Constants for Sparse Correlated and Coarse Correlated Equilibria* (8 pp., A4).
- Tightens Proposition 4.6 of arXiv:2612.12219v1 using the truncated-square region $P(r,m)$ and $B^*(r) = \min_m 2m/|P(r,m)|$, explicitly stating that the bound remains a tower of height $\Theta(1/\varepsilon)$.
- Proves exact optimality of $B^*(r)$ for the averaging linear program at fixed $r$ (via symmetrization and layer-cake representation).
- Presents $2(\lfloor 1/\varepsilon\rfloor+1)$-sparse bimatrix $\varepsilon$-NFCCE via consecutive reciprocal weights $c=1/i$ and $c'=1/(i+1)$, with exact-saddle checks on 144 game/$\varepsilon$ pairs.
- Archives primary checker `check_independent_sparseeq.py`, companion verifier `verify_sparseeq.py`/`.c`, and Lean 4 arithmetic lemmas `SparseEqLemmas.lean` verbatim with `SHA256SUMS`.
