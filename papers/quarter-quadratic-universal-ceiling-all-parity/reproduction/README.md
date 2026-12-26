# A Quarter-Quadratic Universal Ceiling and All-Parity Realization for k-Fold Multiple Apery Reference Elements in Numerical Semigroups (Version 1.0.1)

**Author:** Henry Chan Jung (ORCID: 0009-0007-6512-3326)  
**Concept DOI:** `10.5281/zenodo.25523709`  
**Previous Version (1.0.0) DOI:** `10.5281/zenodo.25523710`

## Archive Contents

- `Jung_2026_quarter-quadratic-universal-ceiling-all-parity.pdf` (601523 bytes, SHA-256: `7afa9d453659454db34a70baf9737ccec672b0ce2fd057766e4ed2c38a1cb759`): Compiled paper PDF (byte-identical to the standalone release PDF).
- `main.tex`: Complete LaTeX source for Version 1.0.1.
- `fig_kfoldquad.pdf`: Vector figure included by `main.tex`.
- `verify_kfoldquad.py`: Standalone pure-integer and `fractions.Fraction` verifier (Python 3.9+ standard library only; zero floating-point arithmetic, zero `assert` statements).
- `CITATION.cff`: Machine-readable citation metadata.
- `CHANGELOG.md`: Summary of changes from Version 1.0.0.
- `REPRODUCE.md`: Step-by-step verification and deterministic PDF build instructions.
- `RUN_RECORD.txt`: Recorded verification outputs and deterministic build hashes.
- `manifest.json`: File inventory with exact byte sizes and SHA-256 digests.
- `SHA256SUMS.txt`: Checksums for all files in this archive.

## Quick Verification

```bash
python3 -I -S -B -W error verify_kfoldquad.py
python3 -I -S -B -O -W error verify_kfoldquad.py
python3 -I -S -B -W error verify_kfoldquad.py --full
python3 -I -S -B -W error verify_kfoldquad.py --negative   # exits with status 2
```

## AI Disclosure

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25637250
