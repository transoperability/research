# The Universal Local Bridge-Excess Law and Indirect-Loading Veto on Regular Modules

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, Seoul, South Korea)
- **ORCID:** 0009-0007-6512-3326
- **Concept DOI:** https://doi.org/10.5281/zenodo.24763403
- **Version:** 1.0.0
- **Date:** 19 December 2026
- **Keywords:** coalition games, average-degree-equalized payoff, irregular bridge, multigraph, indirect veto, B2AGI, Transoperability, Theory of Transoperability, ToT
- **Homepages:** https://www.transoperability.com/ · https://www.transoperability.org/

## Contents

- `main.tex` — LaTeX source (3 pages A4)
- `main.pdf` — Compiled PDF
- `verify_universal_excess.py` — Pure Python standard-library exact rational verifier (`fractions.Fraction`, zero floats, zero `assert`s)
- `CITATION.cff` — Citation metadata
- `SHA256SUMS` — SHA-256 checksums for the release files

## Reproducibility

```bash
python3 -I -S -B verify_universal_excess.py
python3 -I -B -O verify_universal_excess.py
```

Expected output (byte-identical across both modes, exit codes 0/0):

```text
TEST_CASES=10 SWEEP_PROFILES=63
UNIVERSAL_EXCESS_CHECKS=330 STATUS=PASS_ALL
```

## Use of AI tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25403277
