# MOD328256967394537077627-TETRADECIC (Version 1.0.4)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
Keywords: 3-adic expansion, Catalan valuation, Wolstenholme shift, twin repunit tower

## Contents
- `paper/main.tex` — LaTeX source (4 pages, A4)
- `paper/main.pdf` — Compiled manuscript PDF
- `paper/fig_tetradecic_3p43.pdf` — Two-panel vector figure
- `verification/verify_mod328256967394537077627_tetradecic.py` — Pure stdlib read-only verifier (79/79 checks)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproduction
```bash
python3 -I -B verification/verify_mod328256967394537077627_tetradecic.py
python3 -I -B -O verification/verify_mod328256967394537077627_tetradecic.py
python3 -I -B verification/verify_mod328256967394537077627_tetradecic.py --negative
sha256sum -c SHA256SUMS
```
Both normal modes produce byte-identical stdout ending with `passed=79 failed=0` and exit code `0`. `--negative` mutates three expected values (`c14_u3`, `tridecic_only_mismatches`, `y_366`), prints `passed=76 failed=3`, and exits with code `1`. Any other argument prints usage to `stderr` and exits with code `2`.

Concept DOI: https://doi.org/10.5281/zenodo.25441546
Previous version DOI (v1.0.3): https://doi.org/10.5281/zenodo.25601665
Companion window DOI (h=42, v1.0.1): https://doi.org/10.5281/zenodo.25511280

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25628518
