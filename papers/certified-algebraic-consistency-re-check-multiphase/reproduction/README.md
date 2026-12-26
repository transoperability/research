# Certified Algebraic Consistency Re-Check of the Multiphase Hadean Tidal Equations in van Dijk et al. (2026)

- **Author**: Henry Chan Jung (B2AGI / TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)
- **Version**: 1.0.0 (December 2026)
- **Target Source**: M. R. van Dijk, M. Farhat, H. Nicholls, and T. Lichtenberg, *Multiphase tides in a solidifying Hadean Earth rapidly drive the Moon beyond 20 Earth radii*, `arXiv:2612.21882v1` [astro-ph.EP], 14 December 2026 (38 pp., PDF equation numbering).
- **Novelty Status**: `UNVERIFIED-NOVELTY` — this note is strictly a certified algebraic consistency re-check of the printed PDF equations; no physical open question of van Dijk et al. (2026) is addressed, and no literature novelty claim is made.

## Contents

- `main.tex` — LaTeX source for the 6-page A4 manuscript.
- `multiphase-tides-consistency-recheck-1.0.0.pdf` — Compiled 6-page A4 PDF (3-pass `pdflatex`, 0 warnings/overfull).
- `check_independent_multiphase_tides.py` — Independent Laurent-polynomial & exact rational checker (`PASS 9/9`, `--mutate 1..6` all FAIL).
- `verify_primary_multiphase_tides.py` — Primary pure-Fraction exact verifier (`PASS 8/8`, `--negative` and `--mutate 1` FAIL).
- `verify_secondary_multiphase_tides.py` — Secondary pure-Fraction exact verifier (`PASS 16/16`, `--negative` and `--mutate 1..4` FAIL).
- `RUN_RECORD.md` — Exact local commands, Python version, dual-mode diffs, mutation controls, and gate disclosures.
- `CITATION.cff` — Citation metadata (unminted DOI and release date omitted).
- `CHANGELOG.md` — Version history.
- `SHA256SUMS.txt` — SHA-256 manifest for all package files.

## Quick Verification

```bash
sha256sum -c SHA256SUMS.txt
python3 -I -B check_independent_multiphase_tides.py
python3 -I -B -O check_independent_multiphase_tides.py
python3 -I -B verify_primary_multiphase_tides.py
python3 -I -B -O verify_primary_multiphase_tides.py
python3 -I -B verify_secondary_multiphase_tides.py
python3 -I -B -O verify_secondary_multiphase_tides.py
```

## Use of AI Tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25615417
