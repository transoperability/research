# Sideband Identities, Delay Correction, and Gain Limits for a Main Cavity Under Digital I/Q PI Feedback (Version 1.0.0)

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`)
**ORCID:** https://orcid.org/0009-0007-6512-3326
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/

## Files

- `main.pdf` — compiled manuscript (Version 1.0.0, December 24, 2026)
- `main.tex` — LaTeX source
- `fig1_pi_sidebands.png` — Figure 1
- `PiFeedbackSidebands.lean` — Lean 4 core-only formalization over `Int`
- `pi_feedback_sideband_checks.py` — 16-gate exact rational checker (no `--negative` flag; gate `G14` is the built-in negative control)
- `pi_feedback_sideband_replay.py` — 8-check blind replay (`--negative` reports `7/8 FAIL`, exit code `1`)
- `check_independent_pi_feedback_sidebands.py` — independent stdlib-only checker (exact `Fraction` Parts A/B + full Eq. (13) float Part C)
- `CITATION.cff` — citation metadata
- `SHA256SUMS` — SHA-256 checksums for all payload files

## Reproduction

```bash
python3 -I -B pi_feedback_sideband_checks.py
python3 -I -B -O pi_feedback_sideband_checks.py

python3 -I -B pi_feedback_sideband_replay.py
python3 -I -B -O pi_feedback_sideband_replay.py
python3 -I -B pi_feedback_sideband_replay.py --negative   # exits 1 (7/8 FAIL)

python3 -I -B check_independent_pi_feedback_sidebands.py
python3 -I -B -O check_independent_pi_feedback_sidebands.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25586689
