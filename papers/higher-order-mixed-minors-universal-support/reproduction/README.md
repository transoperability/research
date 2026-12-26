# Higher-Order Mixed Minors and Universal Support Collapse in Signed Cycles of Stone's Conjecture

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Version:** `1.0.1` (Follow-up to Concept DOI `10.5281/zenodo.24807311`)
- **Websites:** https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex`, `paper/main.pdf`: Manuscript proving Tucker's complementary arc-minor law and universal support collapse for signed cycles of Stone's conjecture.
- `verification/verify.py`: Self-contained pure-integer Python 3 verifier (AST 7-Zero).

## Deterministic Replay
```bash
python3 -I -B verification/verify.py > v1.txt
python3 -I -B -O verification/verify.py > v2.txt
diff -u v1.txt v2.txt
```
```bash
cd paper
SOURCE_DATE_EPOCH=1797312000 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode main.tex
SOURCE_DATE_EPOCH=1797312000 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode main.tex
SOURCE_DATE_EPOCH=1797312000 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode main.tex
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25485590
