# The two-node quartic and a three-node budget reversal under correlated shocks

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326
Web: https://www.transoperability.com/ · https://www.transoperability.org/
Concept DOI: https://doi.org/10.5281/zenodo.24784761 (previous public release v1.0.1: https://doi.org/10.5281/zenodo.24983382)

## Files

- `paper/main.pdf` — compiled paper (13 pages).
- `paper/main.tex` — LaTeX source.
- `DISCOVERY.md`
- `HANDOFF.md`
- `verification/CorrelatedShocksMonotonicity.lean`
- `verification/lean_scope.md`
- `verification/verify_correlated_shocks_20261203.py`
- `verification/verify_stieltjes_and_sensitivity.py`

## Replay

Run from this folder:

1. `sha256sum -c SHA256SUMS`
2. `python3 -I -B verification/verify_correlated_shocks_20261203.py` (and with `-O`)
3. `python3 -I -B verification/verify_stieltjes_and_sensitivity.py` (and with `-O`)
4. `"$HOME/.elan/bin/lean" -DwarningAsError=true verification/CorrelatedShocksMonotonicity.lean` (requires Lean 4.35.0)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25236982
