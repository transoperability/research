# Universal Zero-Obstruction Open Realizability for All Multi-Positive $(r, s)$-Block Partitions on the Lorentz Cut-Cone Boundary

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID: 0009-0007-6512-3326)

## Overview

This release package contains the complete LaTeX source, compiled A4 PDF manuscript, vector figure, and exact rational Python verifier establishing universal zero-obstruction open realizability for every multi-positive $(r, s)$-block partition $(p_1, \dots, p_r;\; q_1, \dots, q_s) \in \mathbb{Z}_{\ge 2}^{r+s}$ with $r \ge 2$ and $s \ge 2$ on the Lorentz cut-cone boundary, completing the grand unified classification across all signatures $(r, s)$ with $r, s \ge 1$ and $r + s \ge 3$.

## Contents

- `main.pdf`: Compiled 7-page A4 manuscript.
- `main.tex`: Standalone LaTeX source.
- `fig_rsblock_grand_landscape.pdf`: Vector figure (grand $(r, s)$ phase diagram and Two-Star block-diagonal decomposition).
- `verify_rsblock_classification.py`: Standalone standard-library exact rational verifier (`fractions` and `sys` only; zero floating-point operations; zero `assert` statements).
- `CITATION.cff`: Machine-readable citation metadata.
- `RUN_RECORD.txt`: Exact environment and verification execution transcript.
- `SHA256SUMS.txt`: SHA-256 checksums of all package files.

## Verification

Run the exact rational verifier in isolated dual mode and falsification mode:

```bash
python3 -I -S -B verify_rsblock_classification.py
python3 -I -S -B -O verify_rsblock_classification.py
python3 -I -S -B verify_rsblock_classification.py --negative
```

- Normal and `-O` executions exit with status `0` and produce byte-identical output certifying 1,433 exact rational witnesses across all seven verification suites.
- `--negative` executes a deliberate falsification check on `(2, 2; 2, 2)` using unit-only orbits (`det = 0`) and exits with status `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25467480
