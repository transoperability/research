# Changelog — Bounded-Support Mean-MAD-Variance Second-Order Shortfall Envelopes

## 1.0.2 (2026-12-23)
- **Abstract scope fix (post-release review):** Replaced the unrestricted claim in the first sentence with the exact regime-qualified supremum and infimum statements plus universal bounds matching Theorem 1, including the attainment law when U_SV = Ld/2 and d > 0.
- **Abstract side condition fix (post-release review):** Added the full conditions delta <= x_+^* < x_-^* <= L, x_+^* <= R, and d/(2 x_-^*) + d/(2 x_+^*) = 1 for the quadratic certificate parameter e >= 1 and exact attainment.
- **Metadata fix:** Corrected the cover Concept DOI from 10.5281/zenodo.24961794 (the prior paper cited in [1]) to 10.5281/zenodo.25314079 and added Previous public version DOI: doi:10.5281/zenodo.25314080.
- **House blocks & verifier hygiene:** Added four-part Open Questions (Settled., Open., Decisive step., Start here.), verbatim Acknowledgments and Use of AI tools., CITATION.cff (type: article, no date-released), and replaced AssertionError in verify_mmv_lpm2_envelopes.py with explicit failure counting. Wrapped the archive in a single top-level folder.
