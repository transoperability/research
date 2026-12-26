# Rational Operator Shifts in Krylov-Quotient Factorizations (1.0.2)

Studies rational operator transforms $R(T)=f(T)h(T)^{-1}$ and resolvent/M\"obius transforms of Krylov annihilators (vector annihilators $p_{T,v}$ as in `10.5281/zenodo.24898140`) over arbitrary fields $F$.

- Concept DOI: `10.5281/zenodo.25313984`
- Previous version (v1.0.1): `10.5281/zenodo.25548086`
- Initial version (v1.0.0): `10.5281/zenodo.25313985`

This 1.0.2 revision addresses findings from post-release review (see `CHANGELOG.md`).

## Contents
- `Jung_2026_rational-shift-krylov_1.0.2.tex`: LaTeX manuscript (US Letter, 3 pages)
- `Jung_2026_rational-shift-krylov_1.0.2.pdf`: Compiled PDF
- `verification/verify_rational_shift_krylov_20261215.py`: Pure-integer finite-field verifier (38 cases, 2/2 negative/boundary controls caught, zero floats, dual-mode invariant)
- `CHANGELOG.md`: Summary of changes in 1.0.2
- `CITATION.cff`: Citation metadata
- `SHA256SUMS`: SHA-256 manifest

## Reproduction
```bash
python3 -I -S -B verification/verify_rational_shift_krylov_20261215.py
python3 -I -S -B -O verification/verify_rational_shift_krylov_20261215.py
sha256sum -c SHA256SUMS
```

Expected verifier output (exit status 0 in both modes):
```text
RATIONAL_SHIFT_KRYLOV_PASS total=38 T1=19 T2=14 T3=3 boundary=2
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25601932
