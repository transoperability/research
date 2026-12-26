# Exact Small-Graph Certificates for All-Eigenvector Spectral Sweep-Cut Suboptimality on Simple Unweighted Graphs

- **Author:** Henry Chan Jung (ORCID: 0009-0007-6512-3326)
- **Affiliation:** B2AGI · TRANSOPERABILITY (`https://www.transoperability.com/` · `https://www.transoperability.org/`)
- **Version:** `1.0.1`
- **Date:** 2026-12-24
- **Concept DOI:** `10.5281/zenodo.25578928`
- **Previous public version (1.0.0):** `10.5281/zenodo.25578929`
- **License:** CC-BY-4.0 (manuscript & documentation) / MIT (verification script)

## Overview

This release package contains the revised manuscript (`main.tex`, `main.pdf`), exact rational verification script (`verify_sweep_cut_certificates.py`), revision log (`CHANGELOG.md`), citation metadata (`CITATION.cff`), execution record (`RUN_RECORD.md`), and integrity manifest (`SHA256SUMS.txt`) for *Exact Small-Graph Certificates for All-Eigenvector Spectral Sweep-Cut Suboptimality on Simple Unweighted Graphs* (Version 1.0.1).

Building on the framework of Kyra Gunluk and Thiago Oliveira (*Polynomial Lower Bounds on Eigenvector Sweeps for Sparsest Cut*, `arXiv:2612.36995v1`), this work establishes an equal-volume eigenvalue barrier lemma (Theorem 1), exact rational small-graph certificates on five cosine-modulated double-cycle multigraphs $G(n)$ and their simple unweighted subdivisions $H(n)$ ($N = 405$ to $N = 13617$, ratios $98/75$ to $3703/795$, Theorem 3), conditional $\tau$-odd non-separation for all odd $n$ (Proposition 4), and a 128-vertex counterexample to a naive $1 - r/D$ bag-internal band bound (Proposition 7).

## Key Files & Verified Integrity

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `main.pdf` (8 pages) | 351,490 | `2ca8ac62b743f6843d3d95d83df41238ba8848b2accb67d355ef2cffaef6bcd4` |
| `main.tex` | 32,341 | `113fc34321ed445aa8a06cac745af9127c15bebf1d00934f8a4ebb922feea03b` |
| `verify_sweep_cut_certificates.py` | 20,052 | `9aa302ddc2978c4896974987c0a664d681f8671230f09e255c00d4a483e54235` |

Full checksums for all archived files are recorded in `SHA256SUMS.txt`.

## Verification Scope & Reproduction

`verify_sweep_cut_certificates.py` uses only the Python standard library (`fractions.Fraction` and exact integers, zero floating-point arithmetic, zero `assert` statements) to check:
1. Exact barrier equality on $C_n \times K_2$ for 9 test pairs $(n, K)$.
2. For $n \in \{15, 17, 21, 31, 51\}$, exact agreement of the hardcoded $\delta$ array with the cosine formula via rational Taylor enclosures, equal cycle volumes, Sylvester inertia counts $(1, 2, 3, 4)$ on the multigraph Laplacians of $G(n)$, strict placement $\lambda_3 < B$ via the symmetric residual bound, pointwise non-separation with Davis--Kahan constant 8, and the exact conductance ratio lower bounds.
3. The 128-vertex bridge-gadget counterexample ($\lambda = 12/17 < 3/4 < 15/17$).

The general barrier lemma, the subdivision transfer case split to $H(n)$, and the conditional $\tau$-odd non-separation result are proved analytically in the manuscript.

### Commands

```bash
python3 -I -S -B -W error verify_sweep_cut_certificates.py
python3 -O -I -S -B -W error verify_sweep_cut_certificates.py
python3 -I -S -B -W error verify_sweep_cut_certificates.py --negative
sha256sum -c SHA256SUMS.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25651947
