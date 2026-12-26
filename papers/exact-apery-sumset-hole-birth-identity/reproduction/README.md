# Exact Apéry-Sumset Hole-Birth Identity, Non-Monotonicity of Palindromic Syzygy-Box Completeness, and the Permanent Upward-Closure Threshold for Arbitrary Numerical Semigroups

- **Author**: Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Version**: `1.0.0`
- **DOI**: `10.5281/zenodo.25454696`
- **License**: `CC-BY-4.0`

## Contents
- `paretobox_frob_1.0.0.pdf` — Typeset manuscript (7 pages).
- `main.tex` — LaTeX source for the manuscript.
- `fig_paretobox_frob.pdf` — Vector 2-panel figure illustrating the non-monotone completeness lattice for $a=(3,5)$ and the Apéry-sumset hole-birth spectrum for $a=(5,7,9)$.
- `verify_paretobox_frob.py` — Standalone pure-Python exact verifier (`fractions`, `sys` only; zero floating-point operations; zero `assert` statements).
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS` — SHA-256 checksums for all bundled files.

## Verification
Run the standalone verifier in both standard and optimized isolated modes, plus the negative control:

```bash
python3 -I -S -B verify_paretobox_frob.py
python3 -I -S -B -O verify_paretobox_frob.py
python3 -I -S -B verify_paretobox_frob.py --negative
```

Expected exit codes: `0` for both normal and `-O` modes (all 5 suites pass with 0 mismatches), and `2` for `--negative` (confirming that lowering the permanent threshold by 1 fails at $a=(3,5)$, $V=(4,3)\to(4,4)$ with newly born midpoint hole $N=20$).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25454696
