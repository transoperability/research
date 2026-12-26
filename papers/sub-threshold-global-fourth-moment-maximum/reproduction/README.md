# Sub-Threshold Global Fourth-Moment Maximum and Complete Unpinned Envelope on [-L, M]

Version 1.0.0 (21 December 2026)
Author: Henry Chan Jung (ORCID 0009-0007-6512-3326)
Affiliation: B2AGI · TRANSOPERABILITY (https://www.transoperability.com/ · https://www.transoperability.org/)

## Contents

- `SELF-24961794-H108_v1.0.0.pdf`: compiled 2-page A4 manuscript.
- `paper.tex`: LaTeX source file.
- `fig1_complete_envelope.png`: 300 DPI dual-panel Figure 1.
- `raw/make_fig1.py`: reproducible figure generator (`pathlib.Path`, `numpy`, `matplotlib`).
- `verify_complete_envelope.py`: pure-stdlib exact rational verifier (`fractions.Fraction`, `sys`).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt`, `SHA256SUMS.txt`.

## Verification

```bash
python3 -I -B verify_complete_envelope.py
python3 -O verify_complete_envelope.py
python3 -I -B verify_complete_envelope.py --negative
```

The first two commands produce byte-identical output and exit with status 0 (`SUMMARY=6/6`). The third command executes the negative control (`S_int(5/2) > 0` outside `[-2, 2]`) and exits with status 1.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25466576
