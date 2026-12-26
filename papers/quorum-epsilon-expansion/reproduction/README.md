# Quorum Rules and the Spread of Misalignment in Agent Teams under epsilon-Expansion

Version 1.0.1 (reproduction archive)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
Concept DOI: https://doi.org/10.5281/zenodo.25547769 (prior version 1.0.0: https://doi.org/10.5281/zenodo.25547770)

This release studies k-of-n quorum rules inside the epsilon-expansion framework of Balcan and Blum, "Can Misalignment Spiral out of Control in AI Agent Teams?", arXiv:2612.31309v1 (18 Dec 2026), and in our own concrete correlated uniform-noise instantiation inspired by the noisy-observation setting of their Theorem 3.3.

## Contents

- `paper/main.tex` — LaTeX source
- `paper/main.pdf` — compiled A4 PDF
- `verification/verify.py` — standalone stdlib-only exact rational verifier (run with `python3 -I -S -B -W error verification/verify.py`)
- `raw/verify_quorum.c` — accompanying ISO C99 exact integer verifier (compiles cleanly with `gcc -std=c99 -O2 -Wall -Wextra`; prints unreduced fractions)
- `CITATION.cff` — citation metadata
- `CHANGELOG.md` — version history
- `RUN_RECORD.md` — local build and verification log
- `SHA256SUMS` — SHA-256 checksums for all files excluding itself

## Reproducing the Exact Rational Verifier

```bash
python3 -I -S -B -W error verification/verify.py
python3 -I -S -B -O -W error verification/verify.py
python3 -I -S -B -W error verification/verify.py --negative   # expects exit code 1
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25617314
