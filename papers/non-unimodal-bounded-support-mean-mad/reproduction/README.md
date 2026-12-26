# Non-Unimodal Bounded-Support Mean--MAD--Variance Risk Envelopes and the Unimodality Gap

- **Version:** 1.0.2 (19 December 2026)
- **Companion to Concept DOI:** `10.5281/zenodo.24961794`
- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Websites:** <https://www.transoperability.com/> · <https://www.transoperability.org/>

## Contents

- `paper/main.tex` — LaTeX source of the 3-page manuscript.
- `paper/main.pdf` — Compiled 3-page A4 manuscript PDF.
- `verification/verify_release.py` — Pure rational/integer verifier checking the exact non-unimodal MMV feasibility interval $[2\sigma^2, d_{\max}^{\mathrm{gen}}]$, Regime 1 & Regime 2 stop-loss/expectile formulas, the exact unimodality gap against the asymmetric-mode unimodal envelope, and 3 negative controls.
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS` — SHA-256 manifest for all release files.

## Verification

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_release.py
python3 -I -B -O verification/verify_release.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25397608
