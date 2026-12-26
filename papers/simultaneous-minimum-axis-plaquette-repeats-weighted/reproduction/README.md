# Simultaneous Minimum Axis and Plaquette Repeats in Weighted Lockstep Fault Detours

Version 1.0.1 (26 December 2026)  
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
Web: https://www.transoperability.com/ · https://www.transoperability.org/  
Concept DOI: https://doi.org/10.5281/zenodo.25623953  
Previous version (1.0.0): https://doi.org/10.5281/zenodo.25623954

## Contents

- `simultaneous-minimum-axis-plaquette-repeats-weighted-1.0.1.pdf`: Compiled manuscript (4 pp., US Letter).
- `paper/main.tex`: LaTeX source (requires standard TeX Live packages including `tikz`, `amsmath`, `booktabs`, `hyperref`).
- `verification/verify_self_w2_p01_oq12.py`: Pure-integer standard-library verifier (`sys` only; zero floating-point values, zero divisions, zero `assert` statements).
- `out_norm.txt`, `out_opt.txt`, `out_neg.txt`: Captured outputs from standard, optimized, and negative-control runs.
- `RUN_RECORD.txt`: Version 1.0.1 replay record.
- `CITATION.cff`: Machine-readable citation metadata.
- `SHA256SUMS`: SHA-256 checksum manifest for all files in this archive.

## Reproduction

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_self_w2_p01_oq12.py
python3 -O -I -B verification/verify_self_w2_p01_oq12.py
python3 -I -B verification/verify_self_w2_p01_oq12.py --negative   # exits 1 (PASSED=14 FAILED=2)
python3 -I -B verification/verify_self_w2_p01_oq12.py --bogus      # exits 2
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25640427
