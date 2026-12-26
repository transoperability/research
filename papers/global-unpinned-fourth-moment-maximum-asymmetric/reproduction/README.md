# Global Unpinned Fourth-Moment Maximum on Asymmetric Supports [-L, M]

Version 1.0.4 (25 December 2026)
Author: Henry Chan Jung (ORCID https://orcid.org/0009-0007-6512-3326)
Affiliation: B2AGI · TRANSOPERABILITY (https://b2agi.com · https://www.transoperability.com · https://www.transoperability.org)

## Contents

- `LIVING-1371-25466565_1.0.4.pdf`: compiled 3-page A4 manuscript.
- `paper.tex`: LaTeX source file.
- `fig1_global_asym_max.png`: 300 DPI dual-panel Figure 1.
- `raw/make_fig1.py`: reproducible figure generator (`pathlib.Path`, `numpy`, `matplotlib`).
- `verify_global_asym_max.py`: pure-stdlib exact rational verifier (`fractions.Fraction`, `sys`, byte-identical to v1.0.3).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt`, `SHA256SUMS`.

## Verification

```bash
python3 -I -S -B -W error verify_global_asym_max.py
python3 -O -I -S -B -W error verify_global_asym_max.py
python3 -I -S -B -W error verify_global_asym_max.py --negative
```

The first two commands produce byte-identical output and exit with status 0 (`SUMMARY=7/7`). The third command executes the negative control (`S_max(5/2) > 0` outside `[-1, 2]`) and exits with status 1.

Previous public version DOI: https://doi.org/10.5281/zenodo.25558514
Prior public version DOIs: https://doi.org/10.5281/zenodo.25546657, https://doi.org/10.5281/zenodo.25511043, https://doi.org/10.5281/zenodo.25466565
Concept DOI: https://doi.org/10.5281/zenodo.25466564

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25618424
