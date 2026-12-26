# How far one entropy inequality reaches: CSS codes and the hashing rate of the depolarizing channel

**Version:** 1.0.4 (2026-12-26)  
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Concept DOI:** `doi:10.5281/zenodo.25546797`  
**Previous version (1.0.3):** `doi:10.5281/zenodo.25633284` · (1.0.2: `doi:10.5281/zenodo.25621749`)  
**Initial version (1.0.0):** `doi:10.5281/zenodo.25546798`

## Contents
- `paper.tex` — LaTeX source for the manuscript.
- `entropy-reach-depolarizing-1.0.4.pdf` — compiled PDF (A4, `pdflatex`).
- `verify_entropy_reach.py` — stdlib-only exact rational verifier (`python3 -I`, read-and-print only).
- `verify_entropy_reach.log` — recorded dual-mode, negative-control, and C99 verification log.
- `raw/verify_entropy_reach_floatfree.c` — float-free C99 verifier covering rank–nullity (128/128, 32/32) and ODE identities (500/500).
- `raw/EntropyReachIdentities.lean` — Lean 4 reference file formalizing 20 finite bracket, algebraic identity, and rank–nullity checks (does not formalize the main theorems; not re-compiled in this run).
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Reproducing the verification
```bash
python3 -I -B verify_entropy_reach.py
python3 -I -B -O verify_entropy_reach.py
python3 -I -B verify_entropy_reach.py --negative-check
```
The first two commands print `ENTROPY_REACH_PASS` with byte-identical output and exit code `0`. The third command tests $\pi = 4430/50000$ above $\pi_*$ and exits with status `1`.

Optional C99 verifier build:
```bash
gcc -std=c99 -O3 -Wall -Wextra -Werror raw/verify_entropy_reach_floatfree.c -o verify_entropy_reach_floatfree
./verify_entropy_reach_floatfree
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25645272
