# Twisted-Band Asymptotic Limit on T_{m,k} x_sigma C_{12} (v1.0.1)

Author: Henry Chan Jung / B2AGI · TRANSOPERABILITY (www.transoperability.com · www.transoperability.org, ORCID 0009-0007-6512-3326)
Concept DOI: 10.5281/zenodo.25614080 (previous version 1.0.0: 10.5281/zenodo.25614081)

This package individually verifies the 14 submitted lowest nontrivial sigma-character twisted-band witness modes (w_{z,base} -> infinity) corresponding to the w_{z,base} = 10^8 tracked survival set on T_{m,k} x_sigma C_{12} across (m,k) in {(6,4),(7,3),(7,4)} and variants `half_twist` and `point_inv`. It does not perform an exhaustive completeness enumeration across all dim V_{gamma_1} = 110 modes or higher bands (r >= 2, q >= 1).

## Contents
- `c12-twisted-band-limit-1.0.1.pdf` — Typeset A4 manuscript
- `c12-twisted-band-limit-1.0.1.tex` — LaTeX source
- `witnesses/c12_twisted_band_limit_witnesses.json` — 14 pure-integer witnesses (SHA-256 prefix `d1917e5ebbe33ae8`) and base weight tables `w_h`, `w_v`
- `evidence/verify.py` — Pure-stdlib integer witness verifier (zero floats, zero `/` or `//`, zero `assert`, zero writes, strict CLI flag rejection)
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproduction
```bash
python3 -I -S -B -W error evidence/verify.py
python3 -I -S -B -O -W error evidence/verify.py
sha256sum -c SHA256SUMS
```
Expected: `OVERALL=PASS`, `LIMIT_TOTALS half_twist=8 point_inv=4 collapsed_at_inf=2`, `WITNESS_TAMPER_REJECT=PASS`, zero stderr, byte-identical output across normal and `-O` modes.

Negative-control / tamper checks (both exit `1`; unknown flags exit `2`):
```bash
python3 -I -S -B -W error evidence/verify.py --negative
python3 -I -S -B -W error evidence/verify.py --tamper
```

Concept record: https://doi.org/10.5281/zenodo.25614080

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25618808
