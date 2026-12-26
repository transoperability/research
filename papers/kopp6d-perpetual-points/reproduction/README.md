# Perpetual Points of Kopp's 6D Hyperchaotic System: Global Completeness for a >= 1/4 and Off-Axis Bifurcation Below a Threshold

**Author:** Henry Chan Jung (ORCID: `0009-0007-6512-3326`)  
**Affiliation:** B2AGI · TRANSOPERABILITY (`https://www.transoperability.com/` · `https://www.transoperability.org/`)  
**Version:** `1.0.0` (December 2026)  
**DOI:** `10.5281/zenodo.25554940` (placeholder pending archival minting)

## Contents
- `paper/main.tex` — LaTeX manuscript source.
- `paper/main.pdf` — Compiled PDF manuscript.
- `verification/verify_kopp6d_perpetual_points.py` — Pure-stdlib Python 3.9+ exact `Fraction` verifier (zero floats, zero asserts) certifying structural invariants, the sum-of-squares floor `416*P_1(v, 1/4+d) >= 17`, and Taylor-interval IVT root brackets at `(k,a) = (20, 1/10)`, `(5, 1/10)`, and `(20, 3/20)`.
- `verification/Kopp6DPerpetualPoints.lean` — Pure-`Init` Lean 4 formalization of the rational sum-of-squares floor, vertex monotonicity, `H(v)` derivative factorization, and `S`-equivariance.
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS.txt` — Metadata, version history, verification log, and file checksums.

## Quick Verification
```bash
sha256sum -c SHA256SUMS.txt
python3 -I -S -B -W error verification/verify_kopp6d_perpetual_points.py
python3 -O -I -S -B -W error verification/verify_kopp6d_perpetual_points.py
python3 -I -S -B -W error verification/verify_kopp6d_perpetual_points.py --negative
```
Expected normal stdout (exit code `0`):
```text
KOPP6D_VERIFIER_PASS struct=26 sos_grid=150 ivt_roots=(k20_a10:4->8pts,k5_a10:4->8pts,k20_a15:2->4pts)
```
Expected `--negative` exit code: `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25554940
