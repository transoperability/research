# A Zero-Branch Mean-Free Dual-Floor Envelope for Bounded Third Central Moments

Version: 1.0.5 (26 December 2026)
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
Web: https://b2agi.com · https://www.transoperability.com · https://www.transoperability.org
ORCID: 0009-0007-6512-3326
Concept DOI: https://doi.org/10.5281/zenodo.25512946
Previous public versions: v1.0.4 (https://doi.org/10.5281/zenodo.25642785), v1.0.3 (https://doi.org/10.5281/zenodo.25641437), v1.0.2 (https://doi.org/10.5281/zenodo.25639510), v1.0.1 (https://doi.org/10.5281/zenodo.25636675)

## Contents
- `paper.pdf`: Standalone 2-page A4 manuscript PDF (byte-identical to the standalone release file).
- `paper.tex`: LaTeX source for the 2-page A4 manuscript.
- `fig1_floor_envelope.pdf`: Vector 2-panel figure showing the symmetric slice `(L,d)=(1/2, 11/120)` and the raw 1,230-entry winner split.
- `raw/make_fig1.py`: Script that generates `fig1_floor_envelope.pdf` (shipped for provenance, not executed by the verifier).
- `verify_floor_dual_envelope.py`: Read-only, standard-library-only exact rational interval verifier (`fractions.Fraction`, `math.isqrt`, `sys`; zero floats, zero asserts, rejects unknown CLI flags with exit 1).
- `CHANGELOG.md`: Version history.
- `CITATION.cff`: Machine-readable citation metadata.
- `RUN_RECORD.txt`: Verification run summary.
- `SHA256SUMS`: SHA-256 digests of all packaged payload files.

## Reproduction
```bash
python3 -I -S -B -W error verify_floor_dual_envelope.py
python3 -I -S -B -O -W error verify_floor_dual_envelope.py
python3 -I -S -B -W error verify_floor_dual_envelope.py --negative   # expected exit code 2
pdflatex -interaction=nonstopmode paper.tex
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25645093
