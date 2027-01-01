# Box-Cap Frobenius Windows on Glued Complete-Intersection Numerical Semigroups

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, https://www.transoperability.com)  
**Version:** 1.0.3  
**Concept DOI:** `10.5281/zenodo.25446690` (previous v1.0.2 DOI: `10.5281/zenodo.25870431`; v1.0.1 DOI: `10.5281/zenodo.25846095`; v1.0.0 DOI: `10.5281/zenodo.25446691`)  
**License:** CC-BY-4.0

## Contents

- `gluetree_frob_boundary_1.0.3.pdf` — Compiled manuscript (PDF).
- `main.tex` — LaTeX source of the manuscript.
- `fig_gluetree_frob.pdf` — Two-panel vector figure illustrating recursive gluing width flow and uniform-cap hole curves `H_C(V)`.
- `verify_gluetree_frob.py` — Standalone exact integer/rational Python verification script (`fractions` and `sys` only; zero floats, zero `assert` statements).
- `CITATION.cff` — Citation metadata.
- `CHANGELOG.md` — Summary of post-release review revisions through v1.0.3.
- `RUN_RECORD.md` — Deterministic build and verification record.
- `SHA256SUMS` — SHA-256 checksums for all bundled files.

## Verification

```bash
python3 -I -S -B -W error verify_gluetree_frob.py
python3 -I -S -B -O -W error verify_gluetree_frob.py
python3 -I -S -B -W error verify_gluetree_frob.py --negative   # exits with code 2
python3 -I -S -B -W error verify_gluetree_frob.py --bogus      # exits with code 2
```

## Build Parity

From the extracted top folder, the candidate manuscript PDF reproduces bit-for-bit with three passes of `pdflatex` under:

```bash
SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 TZ=UTC pdflatex -interaction=nonstopmode main.tex
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25876023
