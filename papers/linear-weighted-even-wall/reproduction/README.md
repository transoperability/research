# Correction: Refutation of the Even-Redundancy Minimum-Distance-Six Bound and Exact Algebraic Optimality of the Linear-Weight Cauchy–Schwarz Sieve

**Author:** Henry Chan Jung (ORCID: [0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326))  
**Affiliation:** B2AGI · TRANSOPERABILITY ([transoperability.com](https://transoperability.com) · [transoperability.org](https://transoperability.org))  
**Version:** 1.0.3  
**Concept DOI:** [10.5281/zenodo.25397586](https://doi.org/10.5281/zenodo.25397586)  
**Supersedes:** Version 1.0.2 ([10.5281/zenodo.25643861](https://doi.org/10.5281/zenodo.25643861)), Version 1.0.1 ([10.5281/zenodo.25642035](https://doi.org/10.5281/zenodo.25642035)), and Version 1.0.0 ([10.5281/zenodo.25397587](https://doi.org/10.5281/zenodo.25397587))

## Overview

Version 1.0.3 is a formal correction retracting the coding-theory claims of Version 1.0.0 (Theorem 1.1 and Corollary 1.3) via the explicit 192-element Sidon set in $\mathbb{F}_2^{15}$ of Czerwinski and Pott (JCTA 220 (2026), 106129, arXiv:2411.12911), whose parity extension gives a binary linear $[192, 176, 6]$ code with exact minimum distance $d = 6$ and $A_6 = 2{,}028{,}096$ weight-6 codewords ($n_0(16) \ge 193 > 157$). All retained algebraic results (Lemma 2.2, Proposition 2.3, Theorem 2.4, Propositions 3.1–3.2, Example 3.3) are stated strictly inside the abstract algebraic moment-sieve system $\mathcal{S}$.

## Contents

- `linear-weighted-even-wall-1.0.3.pdf` — Compiled manuscript (8 pages, A4, deterministic `pdflatex` build)
- `main.tex` — Complete LaTeX source
- `verification/verify_linear_weighted_even_wall.py` — Standalone pure-integer Python verifier (510 exact checks, `sys` import only)
- `REPRODUCE.md` — Exact reproduction instructions for verification and PDF compilation
- `CHANGELOG.md` — Version history (v1.0.0 through v1.0.3)
- `CITATION.cff` — Machine-readable citation metadata
- `RUN_RECORD.txt` — Exact verification and build record
- `manifest.json` — Machine-readable package manifest
- `SHA256SUMS.txt` — SHA-256 checksums of all package files

## Use of AI Tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25645837
