# The Odd-Locality Sum-Free Third-Moment Barrier and Analytic Exclusion of [12,6,>=3] from Binary Linear Fixed-Point Codes

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326, www.transoperability.com)  
**Version:** 1.0.1 (1 January 2027, Preprint)  
**Concept DOI:** `10.5281/zenodo.25421618` · **Previous Version (v1.0.0):** `10.5281/zenodo.25421619`

## Overview

This reproduction archive accompanies Version 1.0.1 of the preprint proving the **Odd-Locality Sum-Free Third-Moment Barrier** and **Discrete Quadratic Majorant Certificates** for binary linear fixed-point codes in $\mathcal{L}_w$ (odd $w \ge 3$). Key results:

1. **Odd-Locality Sum-Freeness (Lemma 2.1) & Exact Third-Moment Identity (Theorem 2.2):** For every odd $w \ge 3$, $T_3(U_w) = 0$ identically and $\sum_{x \neq 0} a_x^3 = t^2(t+3)2^{r-3}$.
2. **Pure-Integer Polynomial Barrier (Theorem 2.4):** Combining the exact third moment with an elementary $\ell_3 \le \ell_2$ cubic-variance bound excludes any $t$ with $\tilde{V} < 0$ or ($\tilde{G} > 0$ and $nm\tilde{V}^3 < \tilde{G}^2$).
3. **Analytic Exclusion of $[12,6,\ge 3]$ and Universal Odd-Locality Thresholds (Corollaries 3.1--3.3):** Proves $A_3(C^\perp) \le 9 < 12$, excludes all 18 admissible half-rate-or-above pairs ($n \le 13$ or $n = 15$) and all 20 strictly above-half-rate pairs ($4 \le n \le 16$) from $\mathcal{L}_3$, tightens 34 of 42 capped odd-locality cells across $w \in \{3,5,7\}$, $r = 4,\dots,10$ (matching the remaining 8 against the odd-coset-capped second-moment baseline), and collapses $r = 4$ for $w \in \{5, 7\}$.
4. **Discrete Quadratic Majorant Certificates (Proposition 3.4 & Table 3):** Sharpens $[12,6,\ge 3]$ to the attained bound $A_3(C^\perp) \le 8$ (explicit rank-6 witness) and analytically excludes $[14,7,\ge 3]$ via $A_3(C^\perp) \le 12 < 14$, completing unbroken half-rate-or-above $\mathcal{L}_3$ exclusion through $n \le 15$ (19 admissible pairs) and advancing the first open half-rate case to $[16,8,\ge 3]$.

## Contents

- `paper/main.tex` — LaTeX manuscript source.
- `paper/main.pdf` — Compiled PDF preprint (8 pages, A4).
- `verification/verify_sum_free_third_moment.py` — Pure-integer, read-only Python verifier with bundled negative controls and fail-closed CLI parsing.
- `CITATION.cff` — Citation metadata.
- `README.md` — Archive overview, build parity, and reproduction guide.
- `RUN_RECORD.md` — Deterministic verification and PDF build record.
- `CHANGELOG.md` — Version history and changes from v1.0.0.
- `SHA256SUMS` — SHA-256 integrity manifest covering all other files in this archive.

## Reproducibility

From the extracted top folder, run the pure-integer verifier in normal and optimized modes:

```bash
python3 -I -S -B -W error verification/verify_sum_free_third_moment.py
python3 -O -I -S -B -W error verification/verify_sum_free_third_moment.py
```

Both runs exit with status `0` and produce byte-identical output ending in `ALL_CHECKS_PASSED`.

Bundled negative controls (each must exit with status `1`) and fail-closed CLI check (must exit with status `2`):

```bash
python3 -I -S -B -W error verification/verify_sum_free_third_moment.py --negative 1
python3 -I -S -B -W error verification/verify_sum_free_third_moment.py --negative 2
python3 -I -S -B -W error verification/verify_sum_free_third_moment.py --negative 3
python3 -I -S -B -W error verification/verify_sum_free_third_moment.py --negative 4
python3 -I -S -B -W error verification/verify_sum_free_third_moment.py --bogus
```

Verify file integrity from the extracted top folder:

```bash
sha256sum -c SHA256SUMS
```

## Build Parity

`paper/main.pdf` inside this archive is byte-identical to the standalone release PDF. From the extracted top folder, the manuscript compiles deterministically via three-pass `pdflatex` with zero warnings and zero overfull boxes:

```bash
cd paper
TZ=UTC SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode -halt-on-error main.tex
TZ=UTC SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode -halt-on-error main.tex
TZ=UTC SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

Concept DOI (all versions): https://doi.org/10.5281/zenodo.25421618

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25866986
