# Sparse spikes break the Gilbreath property at linear scale

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY; ORCID `0009-0007-6512-3326`)
- **Websites:** `https://www.transoperability.com` · `https://www.transoperability.org`
- **Version:** 1.0.1 (December 2026)
- **Concept DOI (all versions):** `https://doi.org/10.5281/zenodo.25614214`
- **Previous version (1.0.0) DOI:** `https://doi.org/10.5281/zenodo.25614215`

## Contents
- `paper/Jung_2026_gilbreath-linear-growth_1.0.1.pdf`: Compiled 6-page manuscript (356887 bytes, SHA-256 `75ed943759227e6a2670a720866498e72bb81a24e167f229e6aca6da2de5a7bf`).
- `paper/main.tex`: LaTeX source (SHA-256 `9cdc5acfc098462c3d2894b4a520568392855eaaa2d70e3d21d3f319baf8647a`; `pdflatex`, 3 passes, 0 warnings/overfulls).
- `verification/verify_gilbreath_linear_growth.py`: Pure integer and exact `Fraction` verifier (Python 3 standard library only, SHA-256 `b39662e3417763b8ad4b4dd6febe6765134f161a84651e32fe70e4a5a08bfb0f`).
- `verification/expected-output.txt`: Recorded output for `--mode selfcheck`, `--mode full`, and `--negative`.
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS.txt`.

## Verification
```bash
sha256sum -c SHA256SUMS.txt
python3 -I -S -B -W error verification/verify_gilbreath_linear_growth.py --mode selfcheck
python3 -I -S -B -W error verification/verify_gilbreath_linear_growth.py --mode full
python3 -O -I -S -B -W error verification/verify_gilbreath_linear_growth.py --mode full
python3 -I -S -B -W error verification/verify_gilbreath_linear_growth.py --negative
```
The `--negative` command tests four adversarial mutations and exits with status `1` (`NEGATIVE_CONTROL_CAUGHT mutations=4/4`). Unknown flags (e.g., `--bogus`) exit with status `2`. These checks verify finite cases only and do not replace the asymptotic proofs in the manuscript.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25648028
