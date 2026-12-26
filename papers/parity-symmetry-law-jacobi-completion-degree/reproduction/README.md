# Parity–symmetry law for Jacobi completion and degree-one prolongation of rational-curve bracket tables (v1.0.3)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
Concept DOI: https://doi.org/10.5281/zenodo.25290611
Previous version (v1.0.2): https://doi.org/10.5281/zenodo.25487115
Baseline Concept DOI: https://doi.org/10.5281/zenodo.25066510

Version 1.0.3 incorporates corrections from a post-release review of v1.0.2; see `CHANGELOG.md` for details.

## Reproduction

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_jacobi_completion.py
python3 -I -B -O verification/verify_jacobi_completion.py
```

Expected output (identical in both modes):

```
JACOBI_COMPLETION_VERIFIED single=8 two_offdiag=10 two_diag=5 phi_e=12 neg_ctrl=2
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25554398
