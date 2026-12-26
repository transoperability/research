# Naked-Core Revival and Local-Star Immunity in Multi-Apex Wheel and Fan Hub Clusters under avg-EQ

- **Author:** Henry Chan Jung (ORCID: https://orcid.org/0009-0007-6512-3326), B2AGI · TRANSOPERABILITY
- **Web:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** 1.0.4 (2026-12-24)
- **Concept DOI:** `10.5281/zenodo.25313126`
- **Previous version (v1.0.3):** `doi:10.5281/zenodo.25581864`
- **Prior foundational record:** `doi:10.5281/zenodo.24984697` (v1.0.2); Concept DOI: `10.5281/zenodo.24763403`

## Contents
- `main.pdf` — Compiled manuscript (A4).
- `main.tex` — LaTeX source.
- `verify_multi_apex_wheel_fan_avg_eq.py` — Standalone pure-rational/integer verifier (`GRID_CHECKS=2292`, `FAN_RIM_CHECKS=714` including `595` unconditional-negativity checks for `k >= 2`, `R_F_STAR_CHECKS=8`, `INTERIOR_FAN_CHECKS=672`, `THRESHOLD_CHECKS=3`, `INSTANCE_CHECKS=7`, `NEG_CONTROLS=2`, `STATUS=PASS_ALL`).
- `CITATION.cff` — Citation metadata.
- `CHANGELOG.md` — Revision notes for v1.0.4.
- `SHA256SUMS` — Cryptographic checksums.

## Reproduction
```bash
python3 -I -B verify_multi_apex_wheel_fan_avg_eq.py
python3 -I -B -O verify_multi_apex_wheel_fan_avg_eq.py
python3 -I -B verify_multi_apex_wheel_fan_avg_eq.py --negative   # expects FAIL_FAN_LOCAL_STAR and exit code 1
```

Concept DOI: https://doi.org/10.5281/zenodo.25313126

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25615311
