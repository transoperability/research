# MOD16423203268260658146231467800709255289-PENTACOSIC

Exact 3-adic certification of the first level of the pentacosic window ($m = 25$) modulo $3^{78} = 16423203268260658146231467800709255289$ (reduced modulus $M_D = 3^{75}$), including full closure of $Q_{81}(\sigma)^{24}\bmod 81$ ($52/52$ contiguous support, gap cascade $36\to 2\to 1\to 0$) and the nine-level alternating coincidence ($h = 70\text{--}78$) in the twin repunit tower.

## Contents

- `paper/main.tex`, `paper/main.pdf`: Manuscript source and compiled 4-page PDF.
- `paper/generate_fig.py`, `paper/fig1_pentacosic_3p78.pdf`: Reproducible Figure 1 generator and vector plot.
- `verification/verify_mod16423203268260658146231467800709255289_pentacosic.py`: Read-only pure-stdlib exact verifier (`fractions`, `math`, `sys`).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`: Package metadata and integrity manifest.

## Reproducing

```bash
python3 -I -B verification/verify_mod16423203268260658146231467800709255289_pentacosic.py
python3 -I -B -O verification/verify_mod16423203268260658146231467800709255289_pentacosic.py
python3 -I -B paper/generate_fig.py
(cd paper && pdflatex main.tex && pdflatex main.tex)
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25540463
