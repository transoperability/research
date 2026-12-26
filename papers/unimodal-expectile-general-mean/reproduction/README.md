# Unimodal Bounded-Support Expectile Envelopes with Fixed Mode and General Mean (v1.0.3)

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID https://orcid.org/0009-0007-6512-3326
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
Previous public version DOI: https://doi.org/10.5281/zenodo.25510807

## Contents

- `paper/main.pdf`: 4-page A4 typeset article (v1.0.3, 22 December 2026).
- `paper/main.tex`: LaTeX source.
- `verification/verify_release.py`: Pure exact-rational verifier (`fractions.Fraction`, `sys`; zero floats, zero `assert`), byte-identical to Version 1.0.2.
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`: Citation metadata, changelog, verification record, and checksums.

## Reproduction

```bash
python3 -I -B verification/verify_release.py
python3 -I -B -O verification/verify_release.py
sha256sum -c SHA256SUMS
```

Both verifier runs print `UNIMODAL_EXPECTILE_GENMEAN_PASS` with byte-identical output (`DIFF_BYTES=0`).

## Use of AI tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Previous public version DOI: https://doi.org/10.5281/zenodo.25510807

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25546615
