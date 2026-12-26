# Exact Deficit Laws from Optimal Operating Points in Rotary Catalysis, Slip-Coupled Bioenergetics, and Heterogeneous Cristae Envelopes

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID: `0009-0007-6512-3326`)  
**Version:** `1.0.1` (December 26, 2026)  
**Concept DOI:** https://doi.org/10.5281/zenodo.25621089  
**Previous Version:** v1.0.0 (https://doi.org/10.5281/zenodo.25621090)  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex` — LaTeX source for the two-column manuscript.
- `paper/Jung_2026_bioenergetic-rotary-pump-bounds_1.0.1.pdf` — Compiled PDF.
- `verification/verify.py` — Pure-rational (`fractions.Fraction`) 7-gate regression suite with embedded AST purity audit, strict CLI argument guard (`--bogus` exits `2`), and `--mutate` negative control (exits `1`).
- `verification/expected.txt` — Reference output under `python3 -I -B verification/verify.py`.
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`.

## Reproduction Commands
```bash
python3 -I -B verification/verify.py
python3 -I -B -O verification/verify.py
python3 -I -B verification/verify.py --mutate   # exits 1 (negative control)
python3 -I -B verification/verify.py --bogus    # exits 2 (unknown flag rejected)
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25639401
