# The Second Tritriacontic Level Modulo $3^{102}$

**Version:** 1.0.1  
**Author:** Henry Chan Jung (ORCID: 0009-0007-6512-3326)  
**Affiliations:** B2AGI · TRANSOPERABILITY (https://www.transoperability.com/, https://www.transoperability.org/)  
**Concept DOI:** https://doi.org/10.5281/zenodo.25541901 (previous version v1.0.0: https://doi.org/10.5281/zenodo.25541902)

Exact $3$-adic Hensel verification package for $M_Y = 3^{102}$ ($M_D = 3^{99}$) on the tested window $0 \le k \le 119$, together with the untruncated $39$-term check for $Q_9(\sigma)^{33} \bmod 9$.

## Contents
- `paper/main.tex` — LaTeX manuscript source (Version 1.0.1, 4 pages, A4)
- `paper/main.pdf` — Compiled manuscript PDF
- `paper/generate_fig.py` — Vector figure generator (`matplotlib`, `pathlib`)
- `paper/fig1_tritriacontic_3p102.pdf` — 2x2 valuation profile plot on the tested window
- `verification/verify_mod4638397686588101979328150167890591454318967698009_tritriacontic.py` — Read-only pure-stdlib exact verifier (77 checks, data mutations `--mutate {1,2,3}`, strict CLI exit 2)
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`

## Reproduction
```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error verification/verify_mod4638397686588101979328150167890591454318967698009_tritriacontic.py
python3 -I -S -B -O -W error verification/verify_mod4638397686588101979328150167890591454318967698009_tritriacontic.py
python3 -I -S -B -W error verification/verify_mod4638397686588101979328150167890591454318967698009_tritriacontic.py --mutate 2
python3 -I -B paper/generate_fig.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25623783
