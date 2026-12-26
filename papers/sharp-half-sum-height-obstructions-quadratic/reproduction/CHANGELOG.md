# Changelog

## Version 1.0.5 (December 2026)

Following post-release review of Version 1.0.4 (`doi:10.5281/zenodo.25573078`), Version 1.0.5 reconciles the reproduction archive metadata and standardizes the companion-series bibliography while leaving `fig_half_sum_sharp.pdf` and `verify_half_sum_sharp.py` unchanged:

- **Archive record and metadata alignment:** Reconciled all reported file byte sizes and SHA-256 hashes in `README.md` and `RUN_RECORD.md` with the packaged files, standardized the checksum manifest filename to `SHA256SUMS.txt` matching the `sha256sum -c SHA256SUMS.txt` command, added concept DOI `10.5281/zenodo.25467128` to `CITATION.cff`, restored both official URLs (`transoperability.com` and `transoperability.org`) on Page 1 of `main.tex`, and removed organization tags from `pdfkeywords`.
- **Bibliography and exposition:** Standardized all 16 companion-series self-citations (`[2]`–`[17]`) to explicitly labeled verified Zenodo concept DOIs, corrected the title of `[2]` (`Jung2026Multiblock`) to *Arithmetic Obstructions to Diagonal Cut Realizations of Multi-Block Lorentzian Matrices*, noted the Theorem 2(a) dependency of `[16]` in the Abstract, and clarified the Figure 1 caption and Acknowledgments.

## Version 1.0.4 (December 2026) — `doi:10.5281/zenodo.25573078`

- Corrected the concept DOI to `doi:10.5281/zenodo.25467128`, closed three existence steps in Theorem 2, qualified the sharpness scope in Section 1, added the Deza–Laurent DOI and `[17]`, and noted the Theorem 2(a) dependency of Theorem 3.

## Version 1.0.3 (December 2026) — `doi:10.5281/zenodo.25561255`

- Stated the full hypotheses of Theorem 3 in the front matter and Section 5.

## Version 1.0.2 (December 2026) — `doi:10.5281/zenodo.25544791`

- Restored the full hypotheses of Theorem 1(c), corrected the complement regimes in Open Question 3, and clarified the constructed-height verification scope.

## Version 1.0.1 (December 2026) — `doi:10.5281/zenodo.25507010`

- Refined the `d >= 4` extremal family citation, corrected the row-4 reduction entry in `M_I(m)`, and expanded Subcase O2 (`s = 3`) into three parity cases following review of Version 1.0.0 (`doi:10.5281/zenodo.25467129`).

## Version 1.0.0 (December 2026) — `doi:10.5281/zenodo.25467129`

- Initial release.
