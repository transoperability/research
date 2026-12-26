# Parity-Free Impossibility of Stable Coexistence in Permuted M-Matrix Ecologies

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`)
- **ORCID:** https://orcid.org/0009-0007-6512-3326
- **Links:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** 1.0.1 (23 December 2026) — Concept DOI: https://doi.org/10.5281/zenodo.25554119 · Previous version (v1.0.0): https://doi.org/10.5281/zenodo.25554120
- **Primary references:**
  - T. Ö. Çelik, V. A. Isoldi, I. Portakal, and G. Zucal, *Stable Coexistence in Ecologies and Games*, arXiv:2609.09286v1 (8 Sep 2026).
  - Y. Meng, S. Horvát, C. D. Modes, and P. A. Haas, *Impossible ecologies: Interaction networks and stability of coexistence in ecological communities*, arXiv:2309.16261v1 (28 Sep 2023); *Cell Systems* 16, 101297 (2025).

## Contents

- `paper/main.tex` — LaTeX source of the manuscript.
- `paper/main.pdf` — Compiled A4 PDF.
- `proof_files/ParityFreeEcoMMatrixTrace.lean` — Pure `Init` Lean 4.35.0 formalization (zero Mathlib, zero `sorryAx`).
- `verification/verify_parity_free_eco_6zero.py` — Stdlib-only exact rational (`Fraction`) verifier.
- `verification/verify_parity_free_eco.c` — ISO C99 exact integer verifier.
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction

```bash
python3 -I -S -B -W error verification/verify_parity_free_eco_6zero.py
python3 -I -S -B -O -W error verification/verify_parity_free_eco_6zero.py
python3 -I -S -B -W error verification/verify_parity_free_eco_6zero.py --negative
gcc -std=c99 -Wall -Wextra -Werror -O2 verification/verify_parity_free_eco.c -o /tmp/verify_eco && /tmp/verify_eco
sha256sum -c SHA256SUMS
```

Note: `--negative` returns exit code `0` when all four injected faults are caught (`NEGATIVE_CAUGHT=4/4`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25613827
