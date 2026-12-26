# Every Connectivity, a Sharper Ceiling, and the Exact Limit 659/28 for Counterexamples to Tuza's Saturation Conjecture

**Author:** Henry Chan Jung  
**Affiliation:** B2AGI · TRANSOPERABILITY  
**Web:** www.transoperability.com · www.transoperability.org  
**ORCID:** 0009-0007-6512-3326  
**Version:** 1.0.0 (December 25, 2026)

## Overview

This reproduction archive accompanies the manuscript *Every Connectivity, a Sharper Ceiling, and the Exact Limit 659/28 for Counterexamples to Tuza's Saturation Conjecture* (Version 1.0.0). Building on the 5-clique architecture of Lu, Pan, and Zhang (`arXiv:2612.41430v1`, 24 December 2026), the paper establishes:

1. **Unconditional exact limit at residue $t = 1$ on $H_{111}$:**
   $\lim_{n \to \infty,\, n \equiv 11 \pmod{28}} \operatorname{sat}(n, H_{111})/n = 659/28 = 47/2 + 1/28$.
2. **Sharper anchor-clique ceiling:**
   For every $k \ge 3$, $r \ge 8k+4$, and $1 \le t < r$,
   $\limsup_{n \equiv s+t \pmod{r}} \operatorname{sat}(n, H_{k,r})/n \le B_0 + t(k-2)/r$, where $s = 4k-2$ and $B_0 = (r+2s-1)/2$.
3. **Minimality under sufficient template conditions:**
   Within the generalized 5-clique template $(A, B, C, D, S)$, order $111$ is uniquely minimized at $(r, s, k, \ell, u, v, c, d) = (28, 10, 3, 3, 5, 4, 23, 22)$.
4. **Connectivity families:**
   Explicit constructions $H_{k,r}$ ($k \ge 3$, order $4r-1$, $\kappa = k$) and pendant-clique families $H^{(q)}_{k_0,r}$ ($q \in \{1,2\}$, $k_0 \in \{3,4\}$, order $5r-1$ for both $q$, $\kappa = q$).

Conditional extensions (including the $t = 2$ matching Case A ($L=4$) lower bound on $H_{111}$ and the $k \ge 4$ exact $t = 1$ limits) are separated from unconditional theorems in the manuscript.

## Contents

- `tuza_saturation_spectrum_1.0.0.pdf` — Compiled manuscript (A4, PDF).
- `main.tex` — LaTeX source of the manuscript.
- `README.md` — This file.
- `CITATION.cff` — Machine-readable citation metadata.
- `SHA256SUMS` — SHA-256 checksums for all files in this archive.
- `TuzaSaturationSpectrum.lean` — Lean 4 formalization covering 25 arithmetic side-condition lemmas only (does not formalize the graph-theoretic embedding or saturation proofs).
- `independent_check_tuza_template.py` — Independent exact verification of edge counts, control embeddings, and saturation maps (`python3 -I -S -B -W error independent_check_tuza_template.py --v12-only`).
- `verify_lu_pan_zhang_2612_41430.py` — Exact rational verification script for the 5-clique template inequalities and invariants.
- `verify_lu_pan_zhang_2612_41430_c99.c` — C99 companion verification source.
- `verify_anchor_clique_families.py` — Exact verification of the anchor-clique construction and ceiling bounds.
- `verify_codegree_gap_t1.py` — Exact verification of the $t = 1$ codegree gap and charging inequalities.
- `verify_residue_saturated_families.py` — Exact verification of residue-class saturated family constructions.

## Reproducing the Checks

All Python scripts use only the Python 3 standard library and run cleanly in isolated mode:

```bash
python3 -I -S -B -W error verify_lu_pan_zhang_2612_41430.py
python3 -I -S -B -W error verify_anchor_clique_families.py
python3 -I -S -B -W error verify_codegree_gap_t1.py
python3 -I -S -B -W error verify_residue_saturated_families.py
python3 -I -S -B -W error independent_check_tuza_template.py --v12-only
```

To verify file integrity:

```bash
sha256sum -c SHA256SUMS
```

To recompile the manuscript PDF:

```bash
pdflatex main.tex
pdflatex main.tex
pdflatex main.tex
```

## Use of AI Tools

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25627956
