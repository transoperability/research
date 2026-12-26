# RUN_RECORD — SELF-24706620-H6 (1.0.0)

- **Work ID**: `SELF-24706620-H6` (`1.0.0`)
- **Author**: `Henry Chan Jung` (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Baseline**: Concept `doi:10.5281/zenodo.24706620`, v1.0.1 `doi:10.5281/zenodo.24982815`
- **Build Environment**: Deterministic `pdflatex` 3-pass (`SOURCE_DATE_EPOCH=1797312000`, `FORCE_SOURCE_DATE=1`), Python 3 (`-I -B` and `-I -B -O`)

## Delta Changes (1.0.0 -> 1.0.0)
1. Replaced Reference [1] with S. A. Blanco, C. Buehrle, and A. Patidar, "On the number of pancake stacks requiring four flips to be sorted", *DMTCS* **21**(2), 2019, `doi:10.23638/DMTCS-21-2-5`.
2. Inserted Lemma (generalized sub-burnt collapse of `sigma(a,2,...,2;n)` in `2m-1` flips) with complete proof (with `k = m, ..., 2` in backward collapse) immediately after Theorem 1, and updated the proof of the single-long-strip collapse theorem to cite `Lemma 2`.
3. Removed `-rc1` and `(internal)` from Page 1 header/date of `paper/main.pdf`, and removed `SELF-24706620-H6 (1.0.0)` from line 1 of `verification/verify.py`.

## Verification Output (`python3 -I -B verification/verify.py`)

```
AST_7ZERO=0/0/0/0/0/0/0
THEOREM1_INVERSIONS_VERIFIED=450
THEOREM2_COLLAPSES_VERIFIED=450
EXHAUSTIVE_S2_S9_PERMS=409112
EXHAUSTIVE_L1_ONE_LE1_LONG=66
EXHAUSTIVE_L1_ONE_GE2_LONG=13
EXHAUSTIVE_L1_GE2_GE1_LONG=63
NEGATIVE_CONTROLS_PASSED=3
ALL_CHECKS_PASSED=True
```

- `verification/verify.py` SHA-256: `0f3c4179e9a732df3728ca6520c57dfb307bef64e01a2e60df5f32627ef2fb66`
- Verification stdout SHA-256: `cc611ab9eb8e1c5c53abf6adabb4e959c222206b31532a58f4c7f1089502dced`
- `paper/main.pdf` SHA-256: `da8f3040d1930b4a8e20845baa88284ab9d523a5a34ef358a5f35341b5ec4269`
- `paper/main.tex` SHA-256: `1b34ee1c45cb9b0c2db56c12638019f7713f72732775e5bd347c2aeb25a634c3`
- Dual-mode parity (`-I -B` vs `-I -B -O`): `RC1=0 RC2=0 DIFF=0 EDIFF=0 ERR1=0 ERR2=0`
- `pdflatex` 3-pass: `overfull=0`, `undef=0`, 3 pages.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25642978
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
