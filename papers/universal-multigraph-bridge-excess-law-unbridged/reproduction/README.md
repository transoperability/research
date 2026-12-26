# The Universal Multigraph Bridge-Excess Law and Unbridged Irregularity Immunity

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, Seoul, South Korea)
- **ORCID:** 0009-0007-6512-3326
- **Concept DOI:** https://doi.org/10.5281/zenodo.24763403
- **Version:** 1.0.0
- **Date:** 19 December 2026
- **Keywords:** coalition games, average-degree-equalized payoff, irregular module, multigraph, bridge excess, B2AGI, Transoperability, Theory of Transoperability, ToT
- **Homepages:** https://www.transoperability.com/ · https://www.transoperability.org/

## Contents

- `main.tex` — LaTeX source (3 pages A4)
- `main.pdf` — Compiled PDF
- `verify_irregular_excess.py` — Pure Python standard-library exact rational verifier (`fractions.Fraction`, zero floats, zero `assert`s)
- `CITATION.cff` — Citation metadata
- `SHA256SUMS` — SHA-256 checksums for the release files

## Reproducibility

```bash
python3 -I -S -B verify_irregular_excess.py
python3 -I -B -O verify_irregular_excess.py
```

Expected output (byte-identical across both modes, exit codes 0/0):

```text
CASES=8 STAR_LEAF_CHECKS=15
IRREGULAR_EXCESS_CHECKS=163 STATUS=PASS_ALL
```

## Use of AI tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25623290
