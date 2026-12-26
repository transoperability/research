# Better Constants for Sparse Correlated and Coarse Correlated Equilibria

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID [0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Domains: https://b2agi.com · https://www.transoperability.com/ · https://www.transoperability.org/  
Status: Preprint (Version 1.0.1)  
Concept DOI: https://doi.org/10.5281/zenodo.25615878 · Previous version 1.0.0: https://doi.org/10.5281/zenodo.25615879  
Reference: F. Chen, C. Daskalakis, G. Farina, N. Golowich, and C. Platanos, *On the Computation of Sparse Equilibria in Normal-Form Games*, [arXiv:2612.12219v1](https://arxiv.org/abs/2612.12219v1) (7 December 2026).

## Overview

This reproduction archive accompanies the short note *Better Constants for Sparse Correlated and Coarse Correlated Equilibria* (9 pp., A4). It contains:

- `paper/main.tex` and `paper/main.pdf` — manuscript source and compiled PDF (Version 1.0.1).
- `verification/check_independent_sparseeq.py` and `.out` — primary exact-arithmetic checker (standard library only: `fractions`, `itertools`, `math`, `sys`; 8/8 checks passing, 7 mutation tests supported via `--mutate N`). All tables and tower heights in the paper come from this script.
- `verification/verify_sparseeq.py`, `.c`, and `.out` — companion algebraic verifier (60/60 exact checks, FNV-1a-64 `feade2df061d5ce7`). Note: `verify_sparseeq.py` retains older, weaker tower heights and a rounded `C = 60` comparison; use `check_independent_sparseeq.py` for all published table values.
- `lean/SparseEqLemmas.lean` and `.out` — core Lean 4 arithmetic lemmas (16 declarations, no imports). Lean 4 covers the integer and rational arithmetic only; games, Ramsey numbers, and the linear program are not formalized in Lean. Check with `lean SparseEqLemmas.lean`. The Lean 4 compiler was not installed in the packaging environment, so the source and pre-recorded output are archived verbatim.

## Reproducibility

```bash
python3 -I -B verification/check_independent_sparseeq.py
python3 -I -B verification/verify_sparseeq.py
sha256sum -c SHA256SUMS
```

## Important Scope Note

The correlated-equilibrium sparsity bound remains a tower of height $\Theta(1/\varepsilon)$. The open question of Section 5 (p. 27), the $\exp(\mathrm{poly}(1/\varepsilon))$ target of Section 4.3, and the doubt recorded in footnote 4 (p. 26) of Chen et al. remain open. Theorem 3 (`thm:nfcce`) holds for exact saddle points; the approximate-saddle variant requires $\eta \ll c\varepsilon$ and is not claimed at support size $2(\lfloor 1/\varepsilon\rfloor + 1)$.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25627569
