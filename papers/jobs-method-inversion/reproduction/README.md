# Job's Method Parabolic Envelope, FWHM-to-K Conditioning, and m:n Peak Curvature (1.0.0)

- **Author:** Henry Chan Jung (ORCID: 0009-0007-6512-3326)
- **Affiliation:** B2AGI · TRANSOPERABILITY
- **Official Sites:** https://www.transoperability.com/ | https://www.transoperability.org/
- **Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, Job's method of continuous variations, stoichiometric peak invariance, parabolic envelope, FWHM-to-K inversion, relative condition number

## Contents
- `Jung_2026_jobs-method-parabolic-envelope-fwhm-inversion-1.0.0.pdf`: Compiled manuscript.
- `jobs_method_parabolic_envelope_fwhm_inversion.tex`: LaTeX source.
- `fig1_job_parabolic_envelope_and_fwhm_conditioning.pdf`: Figure 1 source PDF.
- `verification/verify_jobs_method_parabolic_envelope.py`: Pure-rational (`fractions.Fraction`) 8-gate Python 3.9+ verifier.
- `SHA256SUMS`: SHA-256 manifest for all archive files.

## Reproduction Commands
Run from the unpacked archive root:
```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_jobs_method_parabolic_envelope.py
python3 -I -B -O verification/verify_jobs_method_parabolic_envelope.py
```

Expected final summary lines in both modes:
```text
SUMMARY 8 8
ALL GATES PASSED: 8/8 (source checks passed)
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25141078
