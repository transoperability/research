# Changelog

## Version 1.0.2 (December 2026)

Following review of Version 1.0.1 (`doi:10.5281/zenodo.25515765`), this release applies the following improvements:

1. **Self-contained proof of the one-step hole-birth identity (Lemma 1.1):** Added a complete elementary proof of the Apéry-sumset hole-birth identity for single-coordinate enlargements of palindromically complete positive syzygy boxes.
2. **Classical attributions and almost-symmetric connection:** Added full citations to Kunz (1970), Barucci–Dobbs–Fontana (1997), Barucci–Fröberg (1997), Nari (2013), and Ramírez Alfonsín (2005); clarified that our contribution is the Apéry-sumset multiplicity reading of these classical invariants; added Corollary 2.2 (single-evaluation genus readout for `m > g_F`), Remark 3.2 (almost symmetric semigroups and the lower type-defect sandwich bound), and Figure 2 (symmetry-defect pairing schematic for `a = (5, 6, 7)`).
3. **Proof and wording refinements:** Completed the three-case check (`z > g_F`, `z = g_F`, `z <= 0`) for `D(a) subset {1, ..., g_F - 1}`, added the explicit normalization step and `s = 2` Apéry set formula in Theorem 4.1(b), and replaced imprecise wording in Theorem 4.1(c) with exact empty-fiber vs. full-rank row-scaled Cauchy witness statements.
4. **Exact global complete-box maximum column in Table 1:** Added `(max_{V in C(a)} |H_{V+e_k}(a)|)_k` alongside `(max_{delta in S} mu_{a_k}(delta + a_k))_k`, certifying exact agreement on the first eight rows and a strict global separation `(2, 5, 5, 8) < (4, 5, 6, 8)` at `a = (6, 7, 9, 10)`.
5. **Verifier and package hardening:** Added a strict CLI flag guard to `verify_symholeburst.py` (unrecognized flags exit with status `2`), extended Suites 1–4 to cover Corollary 2.2, Remark 3.2, Lemma 1.1, and all global complete-box maxima in Table 1, and synchronized all byte sizes and SHA-256 checksums across the reproduction archive.

## Version 1.0.1 (December 2026)

- Corrected Table 1 final column for `a = (5, 6, 7)` to `(4, 3, 6)`, clarified the Table 1 caption, and extended Suite 4 (`doi:10.5281/zenodo.25515765`).

## Version 1.0.0 (December 2026)

- Initial release (`doi:10.5281/zenodo.25454905`).
