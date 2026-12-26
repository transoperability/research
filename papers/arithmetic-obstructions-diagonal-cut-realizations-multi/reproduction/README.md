# Arithmetic Obstructions to Diagonal Cut Realizations of Multi-Block Lorentzian Matrices

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID: 0009-0007-6512-3326)

## Overview

This repository contains the manuscript and exact pure-rational verification suite establishing an
exact three-way arithmetic trichotomy for multi-block symmetric rank-1-quotient Lorentzian matrices
$M_{2, p_2, \dots, p_k}^{\mathrm{rank1}} \in \mathrm{Lor}_n^+$ ($k \ge 3$, $p_2, \dots, p_k \ge 2$):

- $M \in \mathrm{CUT}_n \iff 2 \mid g$, where $g = \gcd(p_2, \dots, p_k)$;
- $M \in \mathrm{DCUT}_n \setminus \mathrm{CUT}_n \iff g > 1$ is odd;
- $M \in \mathrm{Lor}_n^+ \setminus \overline{\mathrm{DCUT}_n} \iff g = 1$.

In particular, the $7 \times 7$ matrix $M_{2,2,3}^{\mathrm{rank1}}$ lies strictly outside the
topological closure $\overline{\mathrm{DCUT}_7}$, yielding an open neighborhood of strictly interior
$S_2 \times S_2 \times S_3$-invariant Lorentzian matrices disjoint from $\overline{\mathrm{DCUT}_7}$.

## Contents

- `multiblock-lorentzian-dcut.tex` — LaTeX source of the manuscript
- `multiblock-lorentzian-dcut.pdf` — Compiled PDF manuscript
- `verify_multiblock_dcut.py` — Pure-integer / `fractions.Fraction` dual-mode verifier
- `RUN_RECORD.txt` — Exact build and verification record
- `CITATION.cff` — Citation metadata
- `LICENSE` — MIT License
- `SHA256SUMS` — SHA-256 checksums for all release files

## Reproducing the Verification

```bash
python3 -I -S -B verify_multiblock_dcut.py
python3 -I -S -B -O verify_multiblock_dcut.py
sha256sum -c SHA256SUMS
```

## Disclosure

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25404621
