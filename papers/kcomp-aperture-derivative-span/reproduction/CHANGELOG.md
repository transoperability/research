# Changelog

## 1.0.1 (2026-12-23)

Revisions addressing two post-release review findings on version 1.0.0 (doi:10.5281/zenodo.25288424):

1. **Coincident-source collapse (Theorem 1(3), proof, Abstract):** Added the indicator delta in {0, 1} accounting for a non-reference component coinciding with the reference origin (d_j = d_1 = 0), which still contributes its D (or D_aff) offset derivatives in the relative frame. Added exact Q(i) rank examples: (D=2, K=2, d_1=d_2=0) -> 3, (K=3, d_2=(1/4,0), d_3=0) -> 6, collinear (K=2, d_1=d_2=0) -> 2.
2. **Sharpness scope (Abstract, Section 3, Conclusion):** Restricted the sharpness statement to general bounds (all K,D,M >= 1) and affine-subspace bounds (1 <= D_aff <= D; rank 1 when D_aff = 0), added the generic-projection proof for 1 <= D_aff <= D, and changed "characterized" to "bounded" in the Conclusion.

Also standardized the Page 1 author block, Previous public version DOI label, four-part Open Questions, Acknowledgments, Use of AI tools. sentence, and CITATION.cff (type: article, doi: 10.5281/zenodo.25288424).
