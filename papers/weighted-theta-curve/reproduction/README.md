# A Chord Determines the Weighted Theta Curve

Release `1.0.0` · Henry Chan Jung · 13 December 2026

B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326  
https://www.transoperability.com/ · https://www.transoperability.org/  
Keywords: Lovasz theta, weighted theta, graph theory, convexity, B2AGI, Transoperability, Theory of Transoperability, ToT

## Overview

The manuscript proves the one-copy weighted Lovasz theta curve of Dektiarev's 12-vertex graph analytically for all `w >= 0` and characterizes the exact planar pentagon of attainable coordinate pairs `(A, B)` over all feasible orthonormal representations via a direct-sum convexity argument. Dektiarev (`arXiv:2612.14026v1`, §4) supplies the original upper bound at `w = 0` and exact evaluation at `w = 1/4`.

## Reproducibility

```sh
shasum -a 256 -c SHA256SUMS
python3 -I -B verification/check_weighted_theta.py
python3 -I -B verification/polygon.py
pdflatex paper/main.tex
```

## Verification Scope

- `verification/check_weighted_theta.py` (standard-library Python, exact `fractions.Fraction`) independently constructs the 12-vertex graph from the confusability rules and verifies the 30 edges, five 4-cliques, independent sets, midpoint arithmetic, and weighted clique-cover inequalities.
- `verification/polygon.py` (standard-library Python, exact `fractions.Fraction`) verifies the five exact half-plane intersection vertices of the attainable pentagon and the optimal faces along six supporting directions `w in {0, 1/4, 1/2, 3/4, 1, 2}`.
- These scripts verify the finite exact-rational combinatorial and planar inputs only; they do not establish the two cited results of Dektiarev, analytic attainability via compactness and direct sums, or priority.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25141048
