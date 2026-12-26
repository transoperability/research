# Changelog

## 1.0.1 (2026-12-25)
- Narrowed the exact worst-case equilibrium ratio claim in the Abstract and Theorem 3.1 to n = 4, 5, 6 (LP dual upper-bound certificates + tight witnesses), keeping n = 4,...,16 explicitly labeled as certified lower-bound witnesses (n >= 7 upper bound marked open).
- Added exact n = 5 PNE-existence enumeration (`D2_EXIST_ALL_n5_a19/20`, 37 types, 749,398 multisets, 0 without PNE) to `verification/check_independent_metricpoa.py` using Hall's theorem on 3 candidates and replaced floating-point `math.atan2` ray sorting with exact half-plane + cross-product ordering (47/47 ALL_PASS).
- Corrected Chen, Gong, Fang, and Nong citation from Theorem 7 to Theorem 4.3 in Sections 1 and 2, added Kempe (AAAI 2020, arXiv:1911.08129) to distinguish truthful distortion from strategic PNE PoA, and refined Feldman et al. (EC 2016, R^d) and Anshelevich-Postl bibliographic notes.
- Added explicit witness instance (Remark 3.1), explicit (m,n) = (4,4) and (5,5) instances, metric realizability line for n = 7, 9, 37-type completeness argument, OPT > 0 and conditional ratio definitions, missing Table 1 rows (n = 11, 13, 14, 15), definitions in the n = m = 3 remark, and alpha-choice discussion.
- Tightened `C_M5_N5_WORSE_THAN_RD` to assert exact equality `r == 3239/1200`, rejected unsupported CLI flags with exit status 2, and regenerated `check_independent_metricpoa_mutations.out` cleanly from actual runs.
- Metadata hygiene: topical `pdfkeywords`, removed blank author-block line, added all three affiliation URLs, cited concept DOI `10.5281/zenodo.25618164` and previous v1.0.0 DOI `10.5281/zenodo.25618165`, updated `CITATION.cff` type to `article`, and applied verbatim `Use of AI tools.` disclosure lead-in.

## 1.0.0 (2026-12-25)
- Initial release establishing equilibrium ratios and failure modes for hybrid randomized voting with three candidates.
