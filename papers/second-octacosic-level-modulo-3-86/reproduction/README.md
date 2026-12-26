# Octacosic Expansion Modulo 3^86

Exact second octacosic (`m <= 28`) expansion modulo `M_Y = 3^86 = 107752636643058178097424660240453423951129` (`M_D = 3^83 = 3990838394187339929534246675572349035227`), using the `B = 3^18` block-shift engine.

## Contents
- `paper/main.tex` — LaTeX manuscript source.
- `paper/main.pdf` — Compiled PDF manuscript.
- `paper/generate_fig.py` — Figure 1 generator (`paper/fig1_octacosic_3p86.pdf`).
- `paper/fig1_octacosic_3p86.pdf` — Exact profiles for `Q_9(sigma)^28 mod 9` and `Q_243(sigma)^27 mod 243`.
- `verification/verify_mod107752636643058178097424660240453423951129_octacosic.py` — Pure stdlib (`fractions`, `math`, `sys`) dual-mode verifier.
- `README.md`, `CHANGELOG.md`, `RUN_RECORD.md`, `CITATION.cff`, `SHA256SUMS`.

## Reproduction
```bash
python3 -I -B verification/verify_mod107752636643058178097424660240453423951129_octacosic.py
python3 -I -B -O verification/verify_mod107752636643058178097424660240453423951129_octacosic.py
python3 paper/generate_fig.py
cd paper && pdflatex main.tex && pdflatex main.tex
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25489588
