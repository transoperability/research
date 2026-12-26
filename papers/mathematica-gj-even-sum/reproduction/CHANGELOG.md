# Changelog

## 1.0.4 (2026-12-25)
- Aligned abstract, Section 2, and Appendix A wording with verifier coverage: across the 41 leaves of the 9 provisional M=2 configurations, 39 leaves admit a local collision avoiding open fresh-path leaves and unassigned r-rows (certifying full-board colour exhaustion for those 39 leaves remains a separate step), and 2 close via the singleton-forcing split.
- Added strict zero-argument CLI checking (exit status 2 on unexpected arguments) and a scope note field to `verification/verify_local_to_global_v1.py`.
- Corrected PDF document metadata title and reordered keywords to place mathematical terms first.
- Added explicit `r`-block labelling and local reply vectors for the `tree_112` split pair in Section 2, concise count-boundary remarks for `M=0,1,3`, and updated Appendix A heading to `Replayed computations`.
- Updated `RUN_RECORD.md` to version 1.0.4 (preserving prior release records in a subsection) and documented prior-version check scripts in `README.md`.
- Updated author links to include both `www.transoperability.com` and `www.transoperability.org`, and standardized DOI display to plain formatted links referencing concept DOI `10.5281/zenodo.24706300` and prior release `10.5281/zenodo.25535122`.

## 1.0.3 (2026-12-13)
- Separated Wu and Peng's complete prior proof (Theorem 1.1) from the two-peg projection proof sketch.
- Added local-to-global lifting analysis in Section 2: identified the smallest obstruction to naive lifting (`E0_4_0` at `[2, 4, fresh, 0]` with explicit 8-row counterexample in `K_7 x K_5 x K_6`) and closed it (along with `tree_112` at `[0, 4, fresh, 1]`) via a two-way singleton-forcing split on row 5.
- Added self-contained integer-only verifier `verification/verify_local_to_global_v1.py`.
- Explicitly recorded remaining open steps (symmetry exhaustion of the 9 configurations and full prose closure of M=0, 1, 3).

## 1.0.2 (2026-12-09)
- Prior Zenodo release (`doi:10.5281/zenodo.24984683`).
