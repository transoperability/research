# The Complete Pseudo-Frobenius Spectrum and Multi-Period Invariance of the Master Gorenstein Wave

Author: Henry Chan Jung  
Affiliation: B2AGI · TRANSOPERABILITY  
ORCID: https://orcid.org/0009-0007-6512-3326  
Web: https://www.transoperability.com/ · https://www.transoperability.org/  
Version: 1.0.0  
Date: 2026-12-21

## Contents

- `paper/main.tex` — LaTeX source (3 pages, includes dual-waveform TikZ figure and exact tables)
- `paper/main.pdf` — Compiled PDF manuscript (3 pages, zero overfull boxes)
- `verification/verify_self_w2_p01_oq86.py` — Standalone pure-integer verifier (imports only `sys`, zero floats, zero division or modulo operators, zero `assert` statements)
- `SHA256SUMS.txt` — SHA-256 digests of the four package files above

## Reproducing the Verification

```bash
python3 -I -B verification/verify_self_w2_p01_oq86.py
python3 -I -B -O verification/verify_self_w2_p01_oq86.py
python3 -I -B verification/verify_self_w2_p01_oq86.py --negative
```

Expected results:
- Normal modes (`-I -B` and `-I -B -O`, identical output): `TOTAL_PASS: 889/889`, `RESULT: PASS`, exit code `0`
  - `GATE1_MULTI_PERIOD: 190/190`
  - `GATE2_PF0_SPECTRUM: 299/299`
  - `GATE3_TYPE_SAWTOOTH: 299/299`
  - `GATE4_DUAL_INVOLUTION: 101/101`
- Negative control (`--negative`): `TOTAL_PASS: 0/889`, `RESULT: FAIL`, exit code `1`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25469175
