# Continuity-Free Classification of Monetary Risk Measures and an Elementary Non-Rectangular Robust MDP Class

Version: 1.0.4 (Concept DOI `10.5281/zenodo.25586914`, previous v1.0.3 `10.5281/zenodo.25628579`)
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.pdf` and `paper/main.tex` — full manuscript working inside the ambiguity-averse and robust MDP framework of Benyamine, Grand-Clément, Petrik, Jordan, and Durmus (`arXiv:2612.31397v1`, NeurIPS 2026) and distinguishing `arXiv:2602.03381v2` (Theorem 4.4, p. 7).
- `scripts/check_independent_epistemic_mdp.py` — independent exact `fractions.Fraction` checker using vertex/kink candidate sets (`ALL PASS checks=74 mutate=0`; `--mutate 1..3` exit 1). Verifies concrete examples and algebraic functional-equation structure; analytic classification steps are carried by the written proof.
- `scripts/verify_jordan_2612_31397.py` and `scripts/verify_jordan_2612_31397.c` — pure-integer Python/C99 replay scripts producing bit-identical output (`SUMMARY|TOTAL=56|FNV1A_64=b5e0ff4594a3d6ea`). Limitations disclosed in Section 6: `non_srec_ok = (1 + 1 != 1)` and `non_cw_ok = True` are trivial placeholders, `S3_FRONTIER_DOM` tests absorbing-core action switching against one history-dependent continuation, and uniqueness checks use 11–13-point rational grids.
- `lean/jordan_2612_31397_epis_mdp_stationary_risk.lean` — integer arithmetic of `max(a, b - c)` and concrete example values only (`thm15`, `thm16` trivial; no risk measures, probability spaces, or MDPs formalized; not re-compiled in this environment because Lean is unavailable).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproducing Verification
```bash
python3 -I -B scripts/check_independent_epistemic_mdp.py
python3 -I -B scripts/check_independent_epistemic_mdp.py --mutate 1
python3 -I -B scripts/check_independent_epistemic_mdp.py --mutate 2
python3 -I -B scripts/check_independent_epistemic_mdp.py --mutate 3
python3 -I -B scripts/verify_jordan_2612_31397.py
gcc -std=c99 -O2 -Wall -Wextra -Werror scripts/verify_jordan_2612_31397.c -o verify_c && ./verify_c && rm -f verify_c
```

Concept DOI: https://doi.org/10.5281/zenodo.25586914
Previous version (v1.0.3): https://doi.org/10.5281/zenodo.25628579

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25641199
