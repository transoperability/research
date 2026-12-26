# MOD2503155504993241601315571986085849-DOCOSIC

Exact $3$-adic verification and manuscript package for the third and final level of the
docosic window ($m = 22$) at precision $3^{70} = 2503155504993241601315571986085849$
($M_D = 3^{67}$, active modulo $27$), featuring the upgraded block size $B = 3^{15} = 14348907$
computed via unit-division $3$-adic polynomial shift-lifting.

## Contents

- `paper/main.tex` — LaTeX manuscript source.
- `paper/main.pdf` — Compiled PDF manuscript.
- `paper/generate_fig.py` — Reproducible matplotlib generator for Figure 1.
- `paper/fig1_docosic_3p70.pdf` — Vector Figure 1.
- `verification/verify_mod2503155504993241601315571986085849_docosic.py` — Standalone read-only verifier (pure Python stdlib: `fractions`, `math`, `sys`; 70 checks, strict CLI with `--mutate {1,2,3}` and `--negative`).
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md` — Package documentation and metadata.
- `SHA256SUMS` — SHA-256 checksum manifest covering all 9 payload files.

## Reproduction

```bash
python3 -I -B verification/verify_mod2503155504993241601315571986085849_docosic.py
python3 -I -B -O verification/verify_mod2503155504993241601315571986085849_docosic.py
```

Both modes print `passed=70 failed=0` with exit code `0` and identical output.
Mutation/negative checks exit with code `1` (`passed=69 failed=1`):

```bash
python3 -I -B verification/verify_mod2503155504993241601315571986085849_docosic.py --mutate 1
python3 -I -B verification/verify_mod2503155504993241601315571986085849_docosic.py --negative
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25540864

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25619193
