# First Nonic Activation at Modulo 3^28

Preprint archive package (`1.0.2`) for *First Nonic Activation at Modulo 3^28: Frobenius Collapse Q_3^9 = sigma^18 + 2*sigma^27 + 2*sigma^36, Symmetric 17/17/17 Occupancy, and Exact m=15 Re-Convergence at 3^27*.

**Author:** Henry Chan Jung (ORCID: 0009-0007-6512-3326)  
**Concept DOI:** `10.5281/zenodo.25426977`  
**Baseline Archives:** v1.0.1 (`10.5281/zenodo.25510673`), v1.0.0 (`10.5281/zenodo.25426978`)  
**Website:** https://www.transoperability.com · https://www.transoperability.org

## Contents

- `paper/MOD22876792454961_NONIC_1.0.2.pdf` — Compiled A4 manuscript (v1.0.2).
- `paper/MOD22876792454961_NONIC_1.0.2.tex` — LaTeX source.
- `paper/fig_mod22876792454961_nonic.pdf` — Two-panel vector figure.
- `verification/verify_mod22876792454961_nonic.py` — Read-only pure standard-library exact verifier (`58/58` checks, strict CLI with `--negative` mutation controls).
- `SHA256SUMS` — SHA-256 digests of all package files.
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md` — Metadata and reproducibility records.

## Reproduction

```bash
python3 -I -B verification/verify_mod22876792454961_nonic.py
python3 -I -B -O verification/verify_mod22876792454961_nonic.py
python3 -I -B verification/verify_mod22876792454961_nonic.py --negative
```

Normal runs produce byte-identical stdout (`ALL CHECKS PASSED: 58/58`, exit `0`). `--negative` injects `M1_T28_flip`, `M2_Q3_9_flip`, and `M3_m15_flip` and exits `1` (`NEGATIVE_CONTROL failed=3/3`); invalid flags exit `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25640577
