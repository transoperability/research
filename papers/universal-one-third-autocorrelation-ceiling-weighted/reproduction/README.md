# Universal One-Third Autocorrelation Ceiling and Weighted Word-Counting Generating Functions

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, https://www.transoperability.com)  
Version: 1.0.0 (January 1, 2027)

## Contents
- `paper.pdf` — Compiled manuscript (A4).
- `paper.tex` — LaTeX source.
- `verify_word_games.py` — Pure standard-library exact integer verifier (`sys` only).
- `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`.

## Reproduction
```bash
python3 -I -B verify_word_games.py
python3 -I -B -O verify_word_games.py
python3 -I -B verify_word_games.py --negative 1
pdflatex paper.tex && pdflatex paper.tex
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25858923
