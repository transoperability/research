# Path-Depth Immunity and Neighbor-Cancellation Vanishing in Average-Degree-Equalized Coalition Games

Author: Henry Chan Jung  
Affiliation: B2AGI · TRANSOPERABILITY  
ORCID: 0009-0007-6512-3326  
Website: https://www.transoperability.com  
Version: 1.0.1  
Concept DOI: 10.5281/zenodo.25466318  
Prior Version DOI: 10.5281/zenodo.25466319 (v1.0.0)  
License: CC-BY-4.0  
Date: 2027-01-01  

## Contents

- `main.pdf` — Compiled manuscript (4 pp., A4 `595.276 x 841.89 pts`, `98763` bytes, SHA-256 `1c74630399bc898be2cb0d49b9350ebf1eedd54e5b2b1d641e5f954efdf7029c`).
- `main.tex` — LaTeX source of the manuscript (SHA-256 `7c102c4167f8f43e6b1b056d9a3cfced276bb60b17b324dd995e4b9bcb783ddd`).
- `verify_path_depth_avg_eq.py` — Standalone exact rational verifier (`11745` bytes, SHA-256 `e42d6c87a5568957569f182b88cd407a4c98b845369a67bd3e5b929e5fd14d21`; zero floating-point operations).
- `out_norm.txt` — Expected stdout from running the verifier with no arguments (SHA-256 `341697a6052a9a8f392339cfa3a883711e10fc39d11c11a8aea3f70ded66f647`).
- `CITATION.cff` — Standard citation metadata (`type: article`).
- `CHANGELOG.md` — Summary of changes in version 1.0.1.
- `RUN_RECORD.md` — Build and dual-mode verification log.
- `README.md` — Reproduction instructions and archive manifest.
- `SHA256SUMS` — SHA-256 checksums of all files in this archive.

## Reproduction

Run the verifier with no arguments from the top directory of the unpacked archive:

```bash
python3 -I -S -B verify_path_depth_avg_eq.py
python3 -I -B -O verify_path_depth_avg_eq.py
```

Both invocations exit with status `0` and produce byte-identical output ending with `TOTAL_CHECKS=104` and `STATUS=PASS_ALL`.

Negative controls (`--negative 1` and `--negative 2`) exit with status `1`, and invalid CLI flags exit with status `2`:

```bash
python3 -I -S -B verify_path_depth_avg_eq.py --negative 1
python3 -I -S -B verify_path_depth_avg_eq.py --negative 2
```

Verify archive integrity:

```bash
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25852584
