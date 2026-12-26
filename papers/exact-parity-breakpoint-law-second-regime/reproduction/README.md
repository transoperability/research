# The Exact Parity Breakpoint Law, Second-Regime Run Length, and Higher-Width Plateau Universality on w_R = 0

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: https://orcid.org/0009-0007-6512-3326
Web: https://www.transoperability.com/ · https://www.transoperability.org/
Version: 1.0.0
Date: December 21, 2026

## Contents
- `paper/main.pdf` — Compiled 3-page A4 manuscript
- `paper/main.tex` — LaTeX source
- `paper/fig_oq100.png` — Figure 1 (240 DPI quantized PNG)
- `verification/verify_self_w2_p01_oq100.py` — Standalone pure-integer verifier (`sys` only, zero float, zero div/mod, zero assert, `need = -inf`)
- `SHA256SUMS.txt` — SHA-256 digests of all package files

## Verification
Run from the package root:

```bash
python3 verification/verify_self_w2_p01_oq100.py
python3 verification/verify_self_w2_p01_oq100.py --negative
```

Expected results:
- Normal mode: `125/125 PASS` (exit code `0`)
  - `G1_wL3_breakpoint_and_run`: `37/37`
  - `G2_wL4_breakpoint_and_run`: `37/37`
  - `G3_higher_wL_plateau_cliff`: `51/51`
- Negative control (`--negative`): `0/125` passing checks (exit code `1`)

## Use of AI Tools
Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25472397
