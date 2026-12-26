# Bounded-Support Expectile Envelopes, Exact Three-Regime Stop-Loss Inversion, and the Unimodality Gap

- **Version:** 1.0.2 (23 December 2026)
- **Previous public version DOI:** `10.5281/zenodo.25316099` (v1.0.1); v1.0.0: `10.5281/zenodo.25303274`
- **Companion to Concept DOI:** `10.5281/zenodo.24961794`
- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Websites:** <https://www.transoperability.com/> · <https://www.transoperability.org/>

## Contents

- `paper/main.tex` — LaTeX source of the manuscript.
- `paper/main.pdf` — Compiled A4 manuscript PDF.
- `verification/verify_release.py` — Pure stdlib rational/integer verifier checking all three stop-loss/expectile regimes, reflection duality, symmetric envelope & symmetry gap, unimodality gap against the fixed-mode unimodal bound, and 3 negative controls.
- `RUN_RECORD.md` — Verification run commands, output digest, page count, and TeX engine record.
- `CHANGELOG.md` — Revision notes from post-release review.
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS` — SHA-256 manifest for all release files.

## Verification

```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error verification/verify_release.py
python3 -I -S -B -O -W error verification/verify_release.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25548416
