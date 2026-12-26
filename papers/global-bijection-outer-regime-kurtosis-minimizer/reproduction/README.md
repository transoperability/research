# Global Bijection of the Outer-Regime Kurtosis Minimizer onto the Entire Positive-Skewness Moment Cone

Version: 1.0.0 (21 December 2026)
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper.tex` — LaTeX source for the 2-page A4 manuscript
- `SELF-24961794-H96_v1.0.0.pdf` — Compiled PDF (byte-identical to standalone PDF)
- `fig1_kurt_outer_bijection.pdf` — Vector illustration for Figure 1
- `verify_kurt_outer_bijection.py` — Pure standard-library (`fractions`, `sys`) exact rational verifier
- `raw/make_fig1.py` — Figure generator (`pathlib.Path`, `numpy`, `matplotlib`)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt`, `SHA256SUMS.txt`

## Reproduction
```bash
python3 -I -B verify_kurt_outer_bijection.py
python3 -O verify_kurt_outer_bijection.py
python3 -I -B verify_kurt_outer_bijection.py --negative
```

## AI Disclosure
AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

## Acknowledgements
The author thanks the authors of the works cited here, whose results this paper builds on.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25466732
