# Independent inductive proof of triple simultaneous judicious partitions

Version: 1.0.3 (January 1, 2027)
Prior public DOI: 10.5281/zenodo.25835440 (concept DOI: 10.5281/zenodo.25828911)
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, www.transoperability.com)
Pages: 4 (A4)
Keywords: graph theory, judicious partitions, max cut, extremal combinatorics, B2AGI, Transoperability, Theory of Transoperability, ToT

Independent alternative proof, via Lin's induction (`arXiv:2612.46745v1`), that every finite simple graph with $m$ edges and every integer $k \ge 2$ admits a $k$-partition simultaneously satisfying $M(\mathcal{P}) \le f_k(m)$, $S(\mathcal{P}) \le b_k(m)$, and $\Phi_k(\mathcal{P}) = kM(\mathcal{P}) + S(\mathcal{P}) \le 2m/k$. Priority for the full resolution (including the $m-1$ strengthening except $K_{kd+1}$, extremal classification, and a deterministic polynomial-time algorithm) belongs to Wu and Yang (*Hexagon* `2612.10810v1`, December 29, 2026).

## Contents
- `triple-simultaneous-judicious-1.0.3.pdf`: Compiled A4 manuscript (4 pages).
- `paper.tex`: LaTeX source (`\usepackage[T1]{fontenc}`).
- `verify_lin_2612_46745_triple.py`: Standalone exact-integer Python 3 verifier (standard library only, no arguments).
- `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Reproduction
Run from the top directory of this archive:
```
python3 -I -B verify_lin_2612_46745_triple.py
python3 -I -B -O verify_lin_2612_46745_triple.py
```
Both modes produce byte-identical stdout with exit status 0 and empty stderr. Negative controls `--negative 1` through `--negative 4` exit with status 1; invalid flags exit with status 2. Note that the inductive step and imported lemmas from Lin (`arXiv:2612.46745v1`) are not machine-checked by this script.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25855679

## Final deposited PDF

The deposited file triple-simultaneous-judicious-1.0.3.pdf was typeset again with its version DOI on page 1: 121306 bytes, SHA-256 f3c048f1deea6ac6f372244a9a866f985a9c749584fa827d5185cbc4bb865f63. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
