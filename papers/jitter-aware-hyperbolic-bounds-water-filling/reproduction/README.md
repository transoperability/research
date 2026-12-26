# Jitter-Aware Hyperbolic Bounds, Water-Filling Per-Vector Thresholds, and the Single-Jitter Phase Transition under Rate-Monotonic Scheduling

Version: 1.0.0 (December 2026)
Author: Henry Chan Jung (B2AGI / TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)

## Contents
- `jitter_hyperbolic_rms_v1.0.0.pdf`: 6-page A4 manuscript.
- `main.tex`, `fig_jitter_bounds.pdf`: LaTeX source and 2-panel vector figure.
- `verify_deppert_jansen_loose_pirotton_schiller_2612_35888_jitter_hyperbolic.py` (`verify_python.out`): exact integer/rational Python 3 verification suite (Suites A-D, `--negative` control).
- `verify_deppert_jansen_loose_pirotton_schiller_2612_35888_jitter_hyperbolic.c` (`verify_c99.out`): float-free ISO C99 verification suite matching Python bit-identically (`TOTAL_FNV1A_64=c4c1c6a2d82ea3e8`, `--negative` control).
- `rta.py`: independent exact response-time analysis (RTA) checker on 29,413 random integer task sets.
- `DeppertJansenLoosePirottonSchiller261235888JitterHyperbolic.lean`: archival Lean 4.35.0 core certificate (12 theorems, zero imports, no `sorry`, no `native_decide`).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS.txt`.

## Reproducibility
```bash
python3 -I -B verify_deppert_jansen_loose_pirotton_schiller_2612_35888_jitter_hyperbolic.py
python3 -I -B -O verify_deppert_jansen_loose_pirotton_schiller_2612_35888_jitter_hyperbolic.py
gcc -O2 -Wall -Wextra -o verify_c verify_deppert_jansen_loose_pirotton_schiller_2612_35888_jitter_hyperbolic.c -lm && ./verify_c
python3 -I -B rta.py
sha256sum -c SHA256SUMS.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25615817
