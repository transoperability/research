# An Antipodal Walk in the Flip Graph of Fair Necklace Bisections with k+1 Cuts

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.1  
**DOI:** `doi:10.5281/zenodo.25651005`  
**Previous version:** `doi:10.5281/zenodo.25577844` (v1.0.0; concept: `doi:10.5281/zenodo.25577843`)  
**Date:** December 2026  
**License:** Creative Commons Attribution 4.0 International (`CC-BY-4.0`)

## Overview

This bundle accompanies Version 1.0.1 of the paper *An Antipodal Walk in the Flip Graph of Fair Necklace Bisections with k+1 Cuts* (`necklace_flip_graph_antipodal_walk_1.0.1.pdf`, 9 pages, A4, 424617 bytes, SHA-256 `bbe06d66584e810a606e47f3a56be081a32d981e4433b7e8c3dc90f5e81b15d9`) and its exact pure-integer verification scripts.

For every open necklace $N$ with $k \ge 1$ colours, each occurring a positive even number of times, Theorem 1 proves that the flip graph $\mathcal{G}_{k+1}(N)$ on fair bisections with at most $k+1$ cuts contains a walk from some fair bisection to its complement, establishing the Section 4.7 conjecture (Conjecture 4.13) of Alon, Grabarz, Grytczuk, and Więcławska (`arXiv:2612.09956v1`). Combined with their walk-to-EF1 proposition (Section 4.7, Proposition 4.12), this yields a single valuation-independent walk in $\mathcal{G}_{k+1}(N)$ containing an EF1 fair bisection for every additive valuation simultaneously (Corollary 2). The cut bound $k+1$ cannot be lowered uniformly to $k$ (Proposition 3): for $N_0 = a^6 b^2 a^2$, $\mathcal{G}_2(N_0)$ has no antipodal walk while $\mathcal{G}_3(N_0)$ has one (length 6 in `arXiv:2612.09956v1`, Section 4.7; explicit length-7 walk in Table 1), and the 4-colour concatenation $N_1 = a^6 b^2 a^2 c^6 d^2 c^2$ admits an explicit length-14 walk in $\mathcal{G}_5(N_1)$.

## Contents

- `necklace_flip_graph_antipodal_walk_1.0.1.pdf` — Compiled manuscript (9 pages, A4, 424617 bytes, 0 warnings, 0 overfull boxes).
- `main.tex` — Complete LaTeX source.
- `scripts/verify_necklace_flip_walk.py` — Standard-library pure-integer Python verifier (zero floats, zero `assert`, 4/4 checks + 4/4 `--negative` traps exit 2).
- `scripts/verify_necklace_flip_walk.c` — Float-free ISO C99 verifier (all 5,454 canonical $k=2$ necklaces $n \le 14$, all 2,430 canonical $k=3$ necklaces $n \le 10$, explicit $k=4, n=20$ walk in $\mathcal{G}_5$; `--negative` exit 2).
- `CHANGELOG.md` — Summary of revisions from Version 1.0.0.
- `RUN_RECORD.md` — Reproducible verification and visual inspection log.
- `CITATION.cff` — Machine-readable citation metadata (CC-BY-4.0).
- `SHA256SUMS.txt` — SHA-256 checksums for all 8 tracked bundle files (excluding itself).

## Reproducing the Exact Verification

```bash
unzip necklace-flip-graph-antipodal-walk-reproduction-1.0.1.zip
cd necklace_flip_graph_antipodal_walk_1.0.1
sha256sum -c SHA256SUMS.txt
python3 -I -S -B -W error scripts/verify_necklace_flip_walk.py
python3 -O -I -S -B -W error scripts/verify_necklace_flip_walk.py
python3 -I -S -B -W error scripts/verify_necklace_flip_walk.py --negative   # expected exit code 2
gcc -std=c99 -O3 -Wall -Wextra scripts/verify_necklace_flip_walk.c -o verify_c && ./verify_c
./verify_c --negative                                                      # expected exit code 2
```

## Use of AI tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25651005
