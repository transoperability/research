# Run Record

- **Date:** 2026-12-16
- **Python:** `/usr/bin/python3` (Python 3.11.2), dual-mode `-I -B` vs `-I -B -O` (`0`-byte diff)
- **AST Gate:** `asserts=0, floats=0, divs=0, eval_exec_float=0`
- **LaTeX:** 3-pass `pdflatex` (`main.pdf`, 4 pages, US Letter `612 x 792 pts`, 0 warnings, 0 overfulls)
- **Sub-greedy exact reduction:** 0 mismatches across all $x \in [1, qm-1]$ for all 10 sub-greedy primes of $m=30$ and all 10 sub-greedy primes of $m=42$.
- **Primorial separation:** $k=2..6$ verified (`k=5` $n=15964410$, $f_1^*=36$; `k=6` $n=2905973070$, $f_1^*=70$).

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25421757
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
