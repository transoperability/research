# Bounded-Support Mean--MAD--Variance Expected Shortfall Envelopes

- **Author**: Henry Chan Jung (ORCID: `0009-0007-6512-3326`)
- **Affiliation**: B2AGI · TRANSOPERABILITY · Seoul, Republic of Korea
- **Websites**: https://www.transoperability.com/ · https://www.transoperability.org/
- **Version**: `1.0.1`
- **Concept DOI**: `10.5281/zenodo.24961794`

## Contents
- `paper.tex`: LaTeX source of the manuscript (2 pp. A4).
- `paper.pdf`: Compiled PDF manuscript.
- `verify_mmv_cvar_es_envelopes.py`: Exact `fractions.Fraction` verifier (5-ZERO AST-clean, dual-mode `-I -B` vs `-I -B -O` identical).
- `SHA256SUMS`: SHA-256 checksums for all release files.

## Verification
```bash
python3 -I -B verify_mmv_cvar_es_envelopes.py
python3 -I -B -O verify_mmv_cvar_es_envelopes.py
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25323129
