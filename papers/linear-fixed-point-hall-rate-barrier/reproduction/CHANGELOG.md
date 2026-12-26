# Changelog

## Version 1.0.2 (December 2026)

Post-release audit revision to Version 1.0.1 (`doi:10.5281/zenodo.25547844`; Version 1.0.0 archived at `doi:10.5281/zenodo.25301410`; Concept DOI `doi:10.5281/zenodo.25301409`).

### Mathematical & Proof Refinements
1. **Removed unproved minimality claim for `M_12`:** Replaced "minimal" with "rate-5/12 separation witness on 12 vertices" in the Abstract, Section 1, Proposition 4.3, and `verify_hall_rate_barrier.py`.
2. **Series citations and self-contained grounding:** Added explicit citations to `doi:10.5281/zenodo.25314321` (codimension-`c` bound and `L_1, L_2`) and follow-ups `doi:10.5281/zenodo.25313004` and `doi:10.5281/zenodo.25313032`; added the concise Section 1 proof that `C = Fix(A)` satisfies `d_min(C) >= 3`, `1 not in C`, and `C in L_3`; anchored `k_max^{lin}(n) <= floor(n/2)` via Aracena (2008) and Gadouleau (2020).
3. **Expanded four compressed proof steps:** Clarified full-support inheritance of the codimension-`c` bound in Theorem 2.1; closed repeated-projection and multi-core cases in Theorem 3.2(2); replaced the "net loss" shortcut in Theorem 4.2(3) with an exact `s`-block / `2s`-bridge count and closed multi-bridge cross-block triples in Theorem 4.2(2); and explicitly stated the digon-free matching contradiction for `D_m, Gamma_t, M_12 not in L_4`.
4. **Explicit `Double` definition and `D_13^{\oplus t}` verification:** Defined `Double(C_0, c^(1..3))` explicitly in Proposition 4.1, verified the direct-sum parameters of `D_13^{\oplus t}`, and noted that `m = 3` in Table 1 lies outside the `m >= 5` scope of Theorem 3.2.

### Metadata & Packaging
- Added Concept DOI `doi:10.5281/zenodo.25301409`, aligned Figure 1 and `pdfkeywords`, structured Section 6 into Settled / Open / Decisive step / Start here, and harmonized `SHA256SUMS.txt` across all archive files.

## Version 1.0.1 (December 2026)

Post-release review update to Version 1.0.0 (`doi:10.5281/zenodo.25301410`).

### Mathematical Corrections
1. **Exact out-degree side condition:** Replaced `\Delta^+(A) <= 2` with `|N^+(v)| = 2` for every vertex `v` in the Abstract, Section 1, and the definition of `L_4`.
2. **Projective Collapse rate inequality:** Aligned Remark 2.2, Figure 1, Abstract, and Section 1 with the inequality established by Theorem 2.1.
3. **Open Question 6.2 upper endpoint:** Corrected the upper endpoint to `2/3` from Theorem 5.1(1).
4. **Scoped front-matter summary:** Scoped the Abstract and Section 1 to the proved `[1/2, 2/3]` interval.
5. **Verifier hardening:** Fixed the raw docstring escape for `-W error` cleanliness and added `--negative` failure-injection self-tests (exit code 2).
