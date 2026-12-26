# Test-Targeted Alternative Fitting and Training-Split Separation for Gaffke Universal Inference

Version: `1.0.1` (December 25, 2026)
Author: Henry Chan Jung — B2AGI · TRANSOPERABILITY (`https://www.transoperability.com/` · `https://www.transoperability.org/`) · ORCID `0009-0007-6512-3326`
Concept DOI: `https://doi.org/10.5281/zenodo.25615609` (prior v1.0.0: `https://doi.org/10.5281/zenodo.25615610`)

## Contents

- `paper/main.pdf`, `paper/main.tex` — Manuscript PDF and LaTeX source (v1.0.1).
- `evidence/verify_gaffke_test_targeted_split.py` — Read-only, stdlib-only exact rational Python verifier.
- `evidence/verify_gaffke_test_targeted_split_c99.c` — Pure-integer ISO C99 verifier matching the Python digest.
- `evidence/gaffke_test_targeted_split_proof.lean` — Pure `Init` Lean 4.35 formalization (12 theorems, 0 `sorryAx`, checked externally).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Verifier Scope

The asymptotic statements (Theorems 1 and 2) are proved in the manuscript text. The Python and C99 verifiers check the 200 finite rational $(\delta, u)$ grid points, the four exact finite-sample cases in Table 1, and the three split regimes in Table 2 (where the interior GUI power entries are certified lower bounds, so the reported $\gamma_{\mathrm{GUI}}^{lb}$ is the lower-bound curve peak rather than the uncertified exact GUI argmax).

## Reproduction

```bash
python3 -I -S -B -W error evidence/verify_gaffke_test_targeted_split.py
python3 -I -S -B -O -W error evidence/verify_gaffke_test_targeted_split.py
```

Negative-control runs (all exit with status `1`):

```bash
python3 -I -S -B -W error evidence/verify_gaffke_test_targeted_split.py --negative 1
python3 -I -S -B -W error evidence/verify_gaffke_test_targeted_split.py --negative 2
python3 -I -S -B -W error evidence/verify_gaffke_test_targeted_split.py --negative 3
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25629248
