# Exact Rational Certification of the Two-Electron Lieb–Oxford Scalar Inequality and a Conditional Wallis Ceiling for $N \ge 3$

- **Version**: `1.0.1` (25 December 2026)
- **Author**: Henry Chan Jung, B2AGI · TRANSOPERABILITY (`https://www.transoperability.com/` · `https://www.transoperability.org/`, ORCID `0009-0007-6512-3326`)
- **Concept DOI**: `10.5281/zenodo.25613880` (supersedes v1.0.0 `10.5281/zenodo.25613881`)
- **Primary Reference**: Ye Li, *Nearly Tight Lieb–Oxford Bound on the Exchange Energy*, `arXiv:2612.19596v2` `[physics.chem-ph]` (15 December 2026).

## Contents

- `paper/main.tex` — LaTeX source of the manuscript.
- `paper/lieb_oxford_two_electron_scalar_1.0.1.pdf` — Compiled US Letter PDF (7 pages).
- `evidence/verify_lieb_oxford_scalar.py` — Standalone, read-only exact `Fraction` verifier (Python 3 standard library only, zero floats, zero `assert`, zero `/` or `//` AST operators) checking the algebraic inflection identity, dyadic linear envelopes for `g_2` and `g_1`, illustrative `N = 2, 3, 4` `SU(N)` Bloch–Fierz identities, algebraic ratios `R_N(u)` and `M_bal(N,1)^3`, and the conditional Wallis-sequence ceiling arithmetic (`N = 2..10`).
- `CITATION.cff` — Citation metadata (no release date or unminted DOI assigned prior to publication).
- `CHANGELOG.md` — Version history.
- `RUN_RECORD.md` — Exact verification commands and outputs.
- `SHA256SUMS` — SHA-256 digests for all files in this package.

## Reproduction

```bash
python3 -I -S -B -W error evidence/verify_lieb_oxford_scalar.py
python3 -I -S -B -O -W error evidence/verify_lieb_oxford_scalar.py
python3 -I -S -B -W error evidence/verify_lieb_oxford_scalar.py --negative
python3 -I -S -B -W error evidence/verify_lieb_oxford_scalar.py --mutate 1
```
The first two runs produce byte-identical output (`STATUS=ALL_PASS`, `CHECKS_PASSED=625`, `AST_VIOLATIONS=0`, `SHA256_PREFIX=df067b36`). `--negative`, `--mutate 1..4`, and unknown CLI flags all exit with code `1`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25618409
