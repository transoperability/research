# Pairing meal-delivery orders pays off, in a fixed-tour model, above one compatible order per six minutes

Author: Henry Chan Jung · Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper (version `1.0.3`, 6 pp.).
- `paper/main.tex` — LaTeX source for version `1.0.3`.
- `verification/verify_meal_delivery_batching.py` — exact `Fraction` verifier with CLI guard.
- `witnesses/verify_meal_delivery_batching.log` — verified run log.
- `raw/REPORT_DELIVERY_KO.md` — original Korean intake note.

## Replay

From this directory:
- `sha256sum -c SHA256SUMS` (single archive-root manifest covering all 9 other files)
- `python3 -I -B verification/verify_meal_delivery_batching.py`

Concept DOI: https://doi.org/10.5281/zenodo.25021820
Prior published archive (v1.0.2): https://doi.org/10.5281/zenodo.25622073
Websites: https://b2agi.com/ · https://www.transoperability.com/ · https://www.transoperability.org/

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25632845
