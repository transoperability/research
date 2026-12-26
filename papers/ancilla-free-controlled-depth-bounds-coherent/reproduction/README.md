# Ancilla-Free Controlled-Depth Bounds for Coherent Move_m Transversals on Hypercube Routing Graphs

**Version:** 1.0.1 (December 22, 2026)  
**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)

## Contents
- `paper/main.tex` — LaTeX manuscript source.
- `paper/main.pdf` — Compiled PDF (US Letter).
- `verification/verify_self_w2_p01_oq1.py` — Pure-integer verifier for `m = 2^d` (`d = 1..5`) and doubling lower bound (`m = 2..32`).
- `verification/verify_self_w2_p01_oq1_allm.py` — Pure-integer verifier for trimmed hypercube spanning trees (`m = 2..64`).
- `SHA256SUMS.txt` — SHA-256 checksums for package contents.

## Changelog
### Version 1.0.1 (post-release review)
- Fixed the naive adjacent-expansion depth formula in the Abstract (third statement), `Answer in one sentence`, and Remark 1: stated `2^{d+1} - 2 - d` with `d = ceil(log_2 m)` for general `m >= 2`, and `2(m - 1) - d` specifically when `m = 2^d`.
- Scoped "answers that question completely" in the Introduction to "resolves that question ... within the registered routing model".
- Updated title-page header to `December 22, 2026 · Version 1.0.1` and removed release-candidate tags from the manuscript.

## Verification
```bash
python3 -I -B -W error verification/verify_self_w2_p01_oq1.py
python3 -I -B -O -W error verification/verify_self_w2_p01_oq1.py
python3 -I -B -W error verification/verify_self_w2_p01_oq1.py --negative
python3 -I -B -W error verification/verify_self_w2_p01_oq1_allm.py
python3 -I -B -O -W error verification/verify_self_w2_p01_oq1_allm.py
python3 -I -B -W error verification/verify_self_w2_p01_oq1_allm.py --negative
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25502065
