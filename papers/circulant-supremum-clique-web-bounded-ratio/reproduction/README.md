# Circulant Supremum for the Clique-Web Bounded Ratio CW_7^1 and Independent Rank-Two Hypermetric Proofs

**Author:** Henry Chan Jung  
**Affiliation:** B2AGI · TRANSOPERABILITY ([transoperability.com](https://www.transoperability.com/) · [transoperability.org](https://www.transoperability.org/))  
**ORCID:** 0009-0007-6512-3326  
**Version:** 1.0.0  
**Date:** December 25, 2026

## Overview

This release accompanies the paper *Circulant Supremum for the Clique-Web Bounded Ratio $\mathrm{CW}_7^1$ and Independent Rank-Two Hypermetric Proofs*. It presents:

1. Independent proofs matching results of S. Vaseghi (`doi:10.5281/zenodo.24346395`) for all integral hypermetric exponents at rank two via the dual Cauchy identity and a staircase Schur product, and for the seven-index clique-web facet $\mathrm{CW}_7^1$ at rank two.
2. The main new result: the exact supremum
   $$\sup_{P(r,q,t)\in\underline{\mathcal{L}_7^+}} P(r,q,t)^{\frac{1}{4}\mathrm{CW}_7^1} = \left(\frac{5+\sqrt{5}}{4}\right)^{5/4} \approx 2.097989$$
   over the Baldi–Kummer circulant family, approached by rank-$\le 3$ boundary matrices over $\mathbb{Q}(\sqrt{5})$ and exceeding both the Baldi–Kummer witness (`2.01638`) and Zhou's rank-3 example (`2.0249`). An explicit integer matrix $P(1720,4500,50)$ achieves $1.8^{5/4} \approx 2.08493$.
3. An LP-duality restatement of footnote 3 of Huang–Huh–Soskin–Wang (`arXiv:2510.25030v3`) and a two-apex regular-graph family bounded by $4$ when $\lambda_2(G)\ge 0$.

## Contents

- `paper/main.tex` — LaTeX source of the manuscript (A4, 6 pages).
- `paper/main.pdf` — Compiled PDF of the manuscript.
- `scripts/check_independent_lorentzian_bounded_ratios.py` — **Primary reproduction entry point.** Independently verifies the Lorentzian eigenvalue property of witnesses, the $\mathbb{Q}(\sqrt{5})$ boundary calculations, and the true `648 / 628 / 20` monomial counts for $\mathrm{CW}_7^1$.
- `scripts/rank_two_bounded_ratio_checks.c` — C99 verifier for finite integer checks (`STATUS=PASS_ALL`).
- `scripts/rank_two_bounded_ratio_checks.py` — Companion Python verifier for hypermetric and $\mathrm{CW}_7^1$ identities.
- `scripts/RankTwoBoundedRatios.lean` — Lean 4 companion file verifying **arithmetic side facts only** (it does not formalize the analytical Lorentzian eigenvalue proof or the full polynomial identity).
- `CHANGELOG.md` — Release history.
- `CITATION.cff` — Machine-readable citation metadata.
- `RUN_RECORD.md` — Exact reproduction commands, environment, and checksums.
- `SHA256SUMS` — SHA-256 digests of the package files.

## Quick Reproduction

```bash
python3 -I -B scripts/check_independent_lorentzian_bounded_ratios.py
python3 -I -B -O scripts/check_independent_lorentzian_bounded_ratios.py

gcc -std=c99 -O2 -Wall -Wextra -Werror scripts/rank_two_bounded_ratio_checks.c -lm -o /tmp/cw7_check
/tmp/cw7_check
```

For compiling the manuscript:

```bash
cd paper
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
```

## AI Tools Disclosure

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25617232
