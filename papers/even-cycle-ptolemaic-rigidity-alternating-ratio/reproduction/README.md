# Even-Cycle Ptolemaic Rigidity: Alternating-Ratio Barriers, Ellipsoid Universality, and Universal Parallelotope Escape in All Even Dimensions (Version 1.0.6)

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.6 (Previous version: `doi:10.5281/zenodo.25614503` (v1.0.5); Concept DOI: `doi:10.5281/zenodo.25404607`; License: CC-BY-4.0)

## Changes from Version 1.0.5

- **Section 7 stratification display:** Defined $\mathcal{E}_{2k}$ explicitly, removed undefined symbols $\mathcal{B}_{2k}$ and $\mathcal{Z}_{2k}^{\mathrm{par}}$, and replaced the erroneous general parallelotope lower bound with the exact limit statement for $\{P(Z_{2k}(\varepsilon)) : 0 < \varepsilon \ll 1\}$.
- **Proof clarifications & bibliography:** Expanded the equality-propagation step in Theorem 5.1 and the slack-vanishing step in Theorem 3.1; added the Zenodo DOI `10.5281/zenodo.25404637` for `Jung26Odd` and the 1938 primary reference in `Sch40`.
- **Metadata & manifest hygiene:** Cleaned `pdfkeywords`, unified the checksum manifest as `SHA256SUMS.txt`, and corrected the inertia tuple ordering `(n_+, n_0, n_-) = (2, 0, 4)` in `RUN_RECORD.md`.

## Contents

- `evencycle_rigidity_1.0.6.pdf` — Compiled A4 manuscript PDF.
- `main.tex` — Complete LaTeX source.
- `verify_evencycle_rigidity.py` — Standalone exact rational verifier (`fractions`, `sys` only; zero floats; zero `assert` statements; Suites 1–11 + `--negative` mode).
- `CITATION.cff` — Machine-readable citation metadata.
- `CHANGELOG.md` — Version history.
- `RUN_RECORD.md` — Clean-room verification record.
- `SHA256SUMS.txt` — SHA-256 checksums for all other files in this package.

## Verification

Unpack into an empty directory and run:

```bash
sha256sum -c SHA256SUMS.txt
python3 -I -S -B -W error verify_evencycle_rigidity.py
python3 -O -I -S -B -W error verify_evencycle_rigidity.py
python3 -I -S -B -W error verify_evencycle_rigidity.py --negative   # expected exit code 2
```

Normal and `-O` runs must produce byte-identical stdout, empty stderr, exit code `0`, and final line `ALL CHECKS PASSED.`.

## Use of AI tools
AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25650109
