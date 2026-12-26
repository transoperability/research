# Initial Nearly Gorenstein Plateaus, the Exact Right Cliff, and the +4p_L Countdown Slope Jump on w_R = 0

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: https://orcid.org/0009-0007-6512-3326
Web: https://www.transoperability.com/ · https://www.transoperability.org/
Version: 1.0.0
Date: December 21, 2026

## Contents
- `paper/main.pdf` — Compiled 3-page A4 manuscript
- `paper/main.tex` — LaTeX source
- `paper/fig_oq99.png` — Figure 1 (240 DPI quantized PNG)
- `verification/verify_self_w2_p01_oq99.py` — Standalone pure-integer verifier (`sys` only, zero float, zero div/mod, zero assert, `need = -inf`)
- `SHA256SUMS.txt` — SHA-256 digests of all package files

## Verification
Run from the package root:

```bash
python3 verification/verify_self_w2_p01_oq99.py
python3 verification/verify_self_w2_p01_oq99.py --negative
```

Expected results:
- Normal mode: `139/139 PASS` (exit code `0`)
  - `G1_plateau_exact`: `78/78`
  - `G2_right_cliff_exact`: `15/15`
  - `G3_wL3_two_regime_slope`: `23/23`
  - `G4_wL4_two_regime_slope`: `23/23`
- Negative control (`--negative`): `0/139` passing checks (exit code `1`)

## Use of AI Tools
Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25472217
