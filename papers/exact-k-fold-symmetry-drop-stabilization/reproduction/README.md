# Exact k-Fold Symmetry-Drop Stabilization, Two-Step Rigidity, and Uniform All-k Quadratic Realization for Numerical Semigroups

- **Author:** Henry Chan Jung (ORCID `0009-0007-6512-3326`)
- **Affiliation:** B2AGI · TRANSOPERABILITY (`www.transoperability.com` · `www.transoperability.org`)
- **Version:** `1.0.0` (December 2026)
- **DOI:** `10.5281/zenodo.25522072`
- **License:** CC-BY-4.0

## Summary

This package contains the complete LaTeX source, compiled A4 PDF (`kstabquad_1.0.0.pdf`, 10 pages, 458,675 bytes), vector figure (`fig_kstabquad.pdf`), citation metadata (`CITATION.cff`), build record (`RUN_RECORD.txt`), and standalone exact-rational verification script (`verify_kstabquad.py`) establishing:

1. **Truncated-L1 Variational Identity, Concavity, Stabilization, and Two-Step Rigidity (Theorem 2.2):** Exact identity `d_{k m_0}(S) = min_{C_0} sum_u min(|u|, k) N_{m_0}(C_0 + u m_0)`, monotonicity, discrete concavity, finite stabilization by `k = 2 h_max + 1` at the Apery L1-dispersion `d_{inf m_0}(S)`, and equivalence of `d_{2 m_0} = d_{m_0}`, all-k invariance, and tri-level fibers.
2. **Sharp Stabilization Threshold and Phase Transition (Theorem 3.1):** Exact formula `d_{k m_0}(S_{m_0, H}) = min(k, 2H)` for constant-height-H semigroups (`m_0 >= 2H + 3`), with residue phase transition from `r = 0` (`k < 2H`) to `r = m_0 - 1` (`k > 2H`).
3. **Uniform All-k, All-Parity Height-3 Quadratic Realization (Theorem 4.3 & Corollary 4.4):** Explicit shifted sum-free Sidon families `S_h^even` (`d = 2h + 2 >= 4`) and `S_h^odd` (`d = 2h + 3 >= 5`) satisfying `d_{k m_0} = d_{m_0} = d_{inf m_0}` for every `k >= 1` and achieving `t(S) - e(S) = (d^2 - 10d + 16)/8` (even) and `(d^2 - 12d + 19)/8` (odd), proving `lim inf T_max^(mult-k)(d)/d^2 >= 1/8` uniformly in `k >= 2` and at `k = inf`.

## Verification

Requires Python 3.9+ standard library only (zero third-party packages, zero floating-point arithmetic):

```bash
python3 -I -B verify_kstabquad.py
python3 -I -B -O verify_kstabquad.py
python3 -I -B verify_kstabquad.py --full
python3 -I -B verify_kstabquad.py --negative   # exits with code 2
```

## Deposited PDF Build Record

- File: `kstabquad_1.0.0.pdf` (10 pages, 458675 bytes)
- Producer: `pdfTeX-1.40.24`
- CreationDate: `Tue Dec 22 06:47:16 2026 UTC`
- SHA-256: `d811fa9b057d1d9fb11ba12e7dc39f1acba921f9409048c45b67f1d233694744`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25522072
