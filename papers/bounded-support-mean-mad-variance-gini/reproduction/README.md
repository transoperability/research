# Bounded-Support Mean--MAD--Variance Gini Mean Difference Envelopes

- **Author**: Henry Chan Jung (ORCID: `0009-0007-6512-3326`)
- **Affiliation**: B2AGI · TRANSOPERABILITY · Seoul, Republic of Korea
- **Websites**: https://www.transoperability.com/ · https://www.transoperability.org/
- **Version**: `1.0.3`
- **Record DOI**: `10.5281/zenodo.25322834`

## Contents
- `SELF-24961794-H41_1.0.3.pdf`: Compiled PDF manuscript (2 pp. A4, byte-identical to standalone PDF).
- `paper.tex`: LaTeX source of the manuscript.
- `verify_mmv_gini_gmd_envelopes.py`: Exact `fractions.Fraction` verifier (stdlib only, zero floats, dual-mode `-I -B` vs `-I -B -O` identical).
- `CHANGELOG.md`: Revision history from v1.0.1 to v1.0.3.
- `CITATION.cff`: Machine-readable citation metadata.
- `RUN_RECORD.txt`: Dual-mode verifier output record.
- `SHA256SUMS`: SHA-256 checksums for all payload files.

## Verification
```bash
python3 -I -B verify_mmv_gini_gmd_envelopes.py
python3 -I -B -O verify_mmv_gini_gmd_envelopes.py
sha256sum -c SHA256SUMS
```

Record DOI: https://doi.org/10.5281/zenodo.25322834

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25438855

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25490366
