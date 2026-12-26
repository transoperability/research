# CHANGELOG

## 1.0.3 (23 December 2026)
Revisions addressing post-release review findings on public version 1.0.2 (`doi:10.5281/zenodo.25484140`):
- **Theorem 3 proof, graph case `k=2`, Subcase `(ii.c)` (p. 5):** Replaced the cyclic-shift matching `Q` with the explicit single-path construction `q_1={1,4}`, `q_i={2i+1,2i+2}` (`2 <= i <= j-1`), `q_j={3,2j+1}` so that `Q` and `P` are disjoint and `P U Q` is the single path `1-4-5-...-(2j+1)-3-2`, which splits uniquely into matchings of `V \ e_1` and `V \ e_2` and forces `c_P = 0`.
- **Abstract and Open Questions (pp. 1, 9):** Corrected the claim that `E_pi(j) <= E_full(j)` for `m >= 3` was open; stated that `E_pi(j) <= E_red(j) <= E_full(j)` holds for every `m` by Theorem 6 (with `E_pi(j) = E_red(j)` at `m=2`), while whether `E_pi(j) < E_red(j)` can occur for `m >= 3` remains open.
- **Theorem 3 proof, set-up and Case `(i)` (p. 4):** Tightened the justification for `p_t not in B` and Case `(i)` isolation using `B_tilde^(t)` directly.
- **House metadata:** Updated page 1 author block with both URLs, version/date (`Version 1.0.3, 23 December 2026`), labeled pending Zenodo DOI placeholder and previous public version (`doi:10.5281/zenodo.25484140`) + Concept DOI (`doi:10.5281/zenodo.25328095`), four-part Open Questions section, separate Acknowledgments and standard Use of AI tools statement, and `CITATION.cff`.

## 1.0.2 (December 21, 2026)
- Added hypothesis `Q cap B = empty` to Lemma 1 and corresponding remark in Theorem 3 proof following post-release review.
