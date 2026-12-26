# Onset of the Cubic Perturbation Term at Mod 59049 and Identical Excess-5 Cancellation

Version 1.0.0 (19 December 2026) — Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)

## Contents
- `paper/main.tex`, `paper/main.pdf`, `paper/fig_cubic_onset.pdf`
- `verification/verify_mod59049_cubic.py` — standalone read-only Python 3.9+/3.12+ exact verifier (`29/29` checks, `0.106 s`, `DIFF=0`, 3 negative mutations exit `1`)
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`

## Quick Reproduction
```bash
python3 -I -B verification/verify_mod59049_cubic.py
python3 -I -B -O verification/verify_mod59049_cubic.py
```
Expected stdout SHA-256: `de25f435ff97c4dd7def67226f4b4bbcd8039501021e587f2da7b7ae5bab7798`.

## AI Disclosure
Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25409648
