# Global Upper Variance Ceiling, Mirror-Symmetry Duality, and Complete Two-Sided Skewness Envelopes

- **Author**: Henry Chan Jung (ORCID: `0009-0007-6512-3326`)
- **Affiliation**: B2AGI · TRANSOPERABILITY · Seoul, Republic of Korea
- **Websites**: https://www.transoperability.com/ · https://www.transoperability.org/
- **Version**: `1.0.1`
- **Record DOI**: `10.5281/zenodo.25423357`

## Contents
- `SELF-24961794-H71_1.0.1.pdf`: Compiled PDF manuscript (2 pp. A4, byte-identical to standalone PDF).
- `paper.tex`: LaTeX source of the manuscript.
- `fig1_twosided.pdf`: Vector figure (feasibility region and legacy sweep breakdown).
- `verify_mmv_twosided.py`: Exact `fractions.Fraction` / `math.isqrt` verifier (stdlib only, zero floats, zero asserts, dual-mode identical).
- `CHANGELOG.md`: Revision history from v1.0.0 to v1.0.1.
- `CITATION.cff`: Machine-readable citation metadata.
- `RUN_RECORD.txt`: Dual-mode verifier output record.
- `SHA256SUMS`: SHA-256 checksums for all payload files.

## Verification
```bash
python3 -I -B verify_mmv_twosided.py
python3 -I -B -O verify_mmv_twosided.py
python3 -I -B verify_mmv_twosided.py --negative
sha256sum -c SHA256SUMS
```

Record DOI: https://doi.org/10.5281/zenodo.25423357

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25441377
