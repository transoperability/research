# Changelog

## 1.0.3 — 2026-12-23
Post-release review update addressing all 5 required items and selected clarity recommendations from the post-release review of v1.0.2 (`DOI 10.5281/zenodo.25552334`):
- Section 1: Defined/cited `UB`, `F`, and the defect split; added a one-line proof of `D_block > 0 => D_twin > 0`; noted that the ratio inequalities depend only on the two sums and hold for all finite simple graphs; defined the paw graph on first use.
- Section 3: Restored the explicit `(d_u(k)-1)/(d_u-1) >= 1` factor in the local twin-to-block ratio inequality; added the weighted-sum local-to-global argument and strictness condition; added the equality classification step in Theorem 4; refined Theorem 3 rational/irrational separation and Theorem 5 tilted weighted-average step.
- Section 4 & Table 1: Aligned star-loop verification scope wording with `verify_h103.py` (`k in {2,3,4,5,6,8,12}` plus `K_{1,2}(20,1,1)` at `a_hat in {2,4}`); updated Table 1 caption to reflect independent exact rational recomputation.
- Section 5 & References: Listed former open questions as resolved and added four open questions for future work; added `References` section with Lovasz (1978), Brown--Nowakowski (2008), and the two 2026 companion records (`doi:10.5281/zenodo.25430991`, `doi:10.5281/zenodo.25431665`).
- Metadata & Abstract: Fixed version attribution between v1.0.1, v1.0.2, and v1.0.3 in the Abstract; fixed self-revision Record DOI in `README.md` and recorded Concept DOI `10.5281/zenodo.25432824`; updated `CITATION.cff` (`type: article`, placeholder DOI `10.5281/zenodo.25569735`, omitted `date-released`); updated Page 1 author block with both `transoperability.com` and `transoperability.org`.

## 1.0.2 — 2026-12-21
- Corrected inline Section 1 ratio for `K_3(1,2,2)` from `4` to `(a_hat + 4)/2` (`3` at `a_hat = 2`, `4` at `a_hat = 4`).
- Zenodo record: `10.5281/zenodo.25552334`.

## 1.0.1 — 2026-12-20
- Corrected overstated converse in Section 1 using triangle counterexample `K_3(3,2,1)` at `a_hat = 2`.
- Added Section 3 (Theorems 3--5 in current numbering) resolving all three open questions from v1.0.0.
- Added independent verifier `verify_h103_ratio_answers.py`.
- Zenodo record: `10.5281/zenodo.25440453`.

## 1.0.0 — 2026-12-20
- Initial release (`10.5281/zenodo.25432825`).
