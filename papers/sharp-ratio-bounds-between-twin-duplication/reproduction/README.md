# Sharp Ratio Bounds Between Twin-Duplication and Shared-Block Defects (v1.0.3)

- **Concept DOI**: `10.5281/zenodo.25432824`
- **Current version (v1.0.3)**: Pending release (placeholder `doi:10.5281/zenodo.25569735` in `CITATION.cff`)
- **Previous version (v1.0.2)**: `DOI 10.5281/zenodo.25552334` (revises v1.0.1, `DOI 10.5281/zenodo.25440453`, and v1.0.0, `DOI 10.5281/zenodo.25432825`)
- **Author**: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
- **ORCID**: https://orcid.org/0009-0007-6512-3326
- **Date**: December 23, 2026

## What changed in 1.0.3

Addresses post-release review of v1.0.2 (`DOI 10.5281/zenodo.25552334`):
1. **Added definitions, companion citations, and References**: Identified `UB`, `F`, and the defect split in Section 1 via the neighborhood-supported weighting and `C4`-free collapse-law companion papers, and added a 4-entry `References` section (Lovasz 1978, Brown--Nowakowski 2008, Jung 2026a, Jung 2026b).
2. **Completed local-to-global and equality arguments in Section 3**: Restored the explicit factor `(d_u(k)-1)/(d_u-1) >= 1` in the local twin-to-block ratio bound, added the weighted-sum local-to-global argument with strictness condition, added the explicit equality classification step at the end of the Theorem 4 proof, clarified the rational vs. real/irrational cap separation in Theorem 3, and made the tilted weighted-average step explicit in Theorem 5.
3. **Corrected verification scope wording and Table 1 caption**: Narrowed the star-loop description in Section 4 to `k in {2,3,4,5,6,8,12}` plus `K_{1,2}(20,1,1)` at `a_hat in {2,4}` to match `verify_h103.py` verbatim, and updated the Table 1 caption to reflect independent exact rational recomputation.
4. **Fixed version attribution and metadata**: Separated v1.0.1, v1.0.2, and v1.0.3 changes in the Abstract; fixed the self-revision Record DOI line in this `README.md` and recorded Concept DOI `10.5281/zenodo.25432824`; updated `CITATION.cff` (`type: article`, placeholder DOI, no `date-released`); updated Page 1 author block to include both `transoperability.com` and `transoperability.org`.
5. **Minor clarity improvements**: Added a one-line proof of `D_block > 0 => D_twin > 0`, noted that the ratio bounds depend only on the two sums in (1) and hold for every finite simple graph (`C4`-freeness identifies their sum with `D`), defined the paw graph on first use, replaced "two-line binomial factorization" with "binomial factorization", and added four open questions for future work in Section 5.

## Verification

Both bundled verifiers are preserved byte-identical to v1.0.2:

```bash
python3 -I -S -B verify_h103.py
python3 -I -B -O verify_h103.py
python3 -I -S -B verify_h103_ratio_answers.py
python3 -I -B -O verify_h103_ratio_answers.py
python3 -I -B verify_h103_ratio_answers.py --negative  # expected exit 1
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25569735
