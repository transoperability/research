# Osborne's Sequential-Entry Conjecture for Four and Five Players Under the Uniform Distribution

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**ORCID:** https://orcid.org/0009-0007-6512-3326  

## Overview

This package contains the manuscript (`paper.tex`, `paper.pdf`) studying the sequential electoral entry game $\Gamma(U[0,1], n)$ for $n = 4$ and $n = 5$ alongside an $n$-player peripheral-exclusion proposition.

### Prior Results and Positioning
- **Correa and Osborne (arXiv:2612.23214v1, Dec 14, 2026):** Refuted both strong and weak forms of Osborne's conjecture using nonuniform densities ($n = 4, 5$); proved existence of the median SPE for $\Gamma(F, 4)$ for every $F$ (Proposition 3); left open $F = U[0,1]$ at $n = 5$ (Remark 3).
- **AFTD OP-3782 (Dec 18, 2026):** Proved and machine-verified the strong form for $\Gamma(U[0,1], 5)$ (`uniform_electoral_five_unique_median`).
- **This manuscript:** (1) proves peripheral exclusion on $[0,1/6] \cup [5/6,1]$ for all $n \ge 2$, (2) builds on Proposition 3 of Correa and Osborne to prove uniqueness for $\Gamma(U[0,1], 4)$, and (3) provides an **independent second proof** of the strong form for $\Gamma(U[0,1], 5)$ using explicit case analysis and Fourier–Motzkin tie-pattern certificates.

## Contents

- `paper.tex` / `paper.pdf` — Complete manuscript (7 pages, A4).
- `verification/verify_uniform_4_5.py` / `.c` and `*_out.txt` — Exact rational grid and last-player oracle verification for Proposition 2 and Theorems 3–4 (unknown CLI flags exit with code 2).
- `verification/verify_five_player_fm.py` / `.c` and `*_out.txt` — Parametric Fourier–Motzkin tie-pattern certificates `B1_1A`–`B6_PROBE` (`TOTAL_FNV1A_64=85c5e8c7aa5a146d`).
- `lean/UniformElectoralFourFive.lean`, `lean/FivePlayerStrongUniform.lean` — Companion pure-`Init` Lean 4 source files (not re-executed in the packaging environment because Lean 4 is not installed there).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25551860 (concept DOI; v1.0.2: https://doi.org/10.5281/zenodo.25561410)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25604894
