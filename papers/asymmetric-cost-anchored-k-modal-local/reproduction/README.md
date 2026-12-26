# Asymmetric-Cost Anchored $k$-Modal Local Minimax Bracketing on Finite Integer Grids (1.0.2)

- Concept DOI: `10.5281/zenodo.25314010`
- Previous version (v1.0.1): `10.5281/zenodo.25548115`
- Initial version (v1.0.0): `10.5281/zenodo.25314011`

This 1.0.2 revision addresses findings from post-release review (see `CHANGELOG.md`).

## Contents
- `Jung_2026_asymmetric-cost-bracketing_1.0.2.tex`: LaTeX manuscript (US Letter, 3 pages)
- `Jung_2026_asymmetric-cost-bracketing_1.0.2.pdf`: Compiled PDF
- `verification/verify_asymmetric_cost_bracketing_20261215.py`: Pure-integer verifier (85 cases, 2 built-in boundary controls, ignores CLI arguments, zero floats, dual-mode invariant)
- `CHANGELOG.md`: Summary of changes in 1.0.2
- `CITATION.cff`: Citation metadata
- `SHA256SUMS`: SHA-256 manifest

## Reproduction
```bash
python3 -I -S -B verification/verify_asymmetric_cost_bracketing_20261215.py
python3 -I -S -B -O verification/verify_asymmetric_cost_bracketing_20261215.py
sha256sum -c SHA256SUMS
```

Expected verifier output (exit status 0 in both modes):
```text
ASYMMETRIC_COST_BRACKETING_PASS total=85 T1=36 T2=45 T3=2 boundary=2
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25601988
