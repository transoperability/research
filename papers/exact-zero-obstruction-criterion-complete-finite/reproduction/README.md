# Exact Zero-Obstruction Criterion and Complete Finite Obstruction Sets for Three-Block Open Realizability

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID: 0009-0007-6512-3326)

## Overview

This package contains the LaTeX source, compiled PDF manuscript, vector figure, and standalone exact rational verification script for *Exact Zero-Obstruction Criterion and Complete Finite Obstruction Sets for Three-Block Open Realizability*.

### Main Results
1. **Universal Parity and Mod-3 Obstructions (Theorem 1):** $\{2,2\} \in \mathcal{O}_{p_1}$ for every odd $p_1 \ge 3$, and $\{3,3\} \in \mathcal{O}_{p_1}$ for every $p_1 \ge 2$ with $3 \nmid p_1$. Consequently, $\mathcal{O}_{p_1} = \emptyset$ requires $6 \mid p_1$ and $p_1 \ge 12$.
2. **Complete Finite Obstruction Sets (Theorem 2):**
   - $\mathcal{O}_8 = \mathcal{O}_{10} = \{\{3,3\}, \{5,2\}\}$
   - $\mathcal{O}_9 = \{\{2,2\}, \{7,3\}\}$
   - $\mathcal{O}_{14} = \{\{3,3\}\}$, $\mathcal{O}_{15} = \{\{2,2\}\}$
   - $\mathcal{O}_{12} = \mathcal{O}_{18} = \mathcal{O}_{30} = \emptyset$
3. **Exact Zero-Obstruction Criterion (Theorem 3):** For every integer $p_1 \ge 2$, $\mathcal{O}_{p_1} = \emptyset \iff 6 \mid p_1$ and $p_1 \ge 12$. In particular, $p_1 = 12$ is the exact smallest positive block size with zero obstructions.

## Contents

- `main.tex`: LaTeX source of the manuscript (8 pages, A4).
- `main.pdf`: Compiled PDF manuscript.
- `fig_zero_obstruction_landscape.pdf`: Vector figure (complete obstruction counts and mod-6 zero-obstruction phase grid).
- `verify_zero_obstruction_and_finite_sets.py`: Standalone Python 3 verification script using only `fractions` and `sys` (zero floating-point operations, zero `assert` statements).
- `CITATION.cff`: Citation metadata.
- `RUN_RECORD.txt`: Exact verification and compilation record.
- `SHA256SUMS`: SHA-256 checksums for all release files.

## Verification

Run the standalone exact rational verifier in standard and optimized isolated modes, and test the negative control:

```bash
python3 -I -S -B verify_zero_obstruction_and_finite_sets.py > out_norm.txt
python3 -I -S -B -O verify_zero_obstruction_and_finite_sets.py > out_opt.txt
diff -u out_norm.txt out_opt.txt
python3 -I -S -B verify_zero_obstruction_and_finite_sets.py --negative
```

Expected behavior: `out_norm.txt` and `out_opt.txt` are byte-identical and end with `ALL_CHECKS_PASSED`; the `--negative` run exits with status code `2`.

## AI Tools Disclosure

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25410033
