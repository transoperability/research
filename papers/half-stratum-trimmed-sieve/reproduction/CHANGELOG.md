# Changelog

## Version 1.0.2 (December 2026)

- Added page-1 **Correction** notice and Section 1 (Theorem 1.1) refuting Version 1.0.1 Theorems 1.1, 1.2, and 1.3 via the explicit `[263, 247, 3]` counterexample at `r = 16` (`A_3(C) = 10,795 >= 263`, proving `n_0(16) >= 264 > 164`) and binary Hamming codes (`n_0(r) = 2^r` for all `r >= 3`).
- Removed all unconditional `n_0(2m)` bounds from the title, abstract, theorems, tables, and Figure 1 (deleting the former Panel (b) frontier graphic) and restated Sections 2--6 strictly as conditional sieve inequalities and exact-integer polynomial positivity certificates.
- Upgraded `verification/verify_half_stratum_trimmed_sieve.py` to construct and certify the `[263, 247, 3]` counterexample and Hamming-code checks, enforce the counterexample in `--negative` mode (exit code `2`), reject unknown flags with exit code `2`, and eliminate all augmented assignments and bitwise-OR operators.
- Retained the explicit positivity hypothesis `X > 0` in Lemma 2.1 (Eq. (3)), bundled a byte-identical copy of the PDF inside the reproduction archive, and standardized the AI disclosure and `SHA256SUMS.txt` manifest.

## Version 1.0.1 (December 2026, doi:10.5281/zenodo.25549070, superseded)

- Tightened the informal column-savings gloss in Abstract item 2 and Theorem 1.2 and added `--negative` control at `m = 13`.

## Version 1.0.0 (December 2026, doi:10.5281/zenodo.25314352, superseded)

- Initial release.
