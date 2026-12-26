# Is ZD-rand admissible on i.i.d. data? Yes for n <= 4, no for n >= 5

Author: Henry Chan Jung · Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326
Project URLs: https://www.transoperability.com/ · https://www.transoperability.org/
Version: 1.0.2 · December 26, 2026

## Contents

- `paper/main.pdf` — manuscript (Theorem 1: inadmissibility for `n >= 5`; Lemma 2: box/continuity step; Lemma 3: box rigidity on non-wasting closed boxes; Theorem 4: admissibility for `n <= 4`).
- `paper/main.tex` — LaTeX source.
- `src/` — standalone Python (`verify_zd_rand_iid_dichotomy.py`), C99 (`verify_zd_rand_iid_dichotomy_c99.c`), and Lean 4.35.0 (`zd_rand_iid_dichotomy.lean`, namespace `ZDRandIID`; `T01` is the `n = 5` instance only, `T02` encodes the unsigned model).
- `checks/` — exact symbolic and numerical checkers for `n >= 5` (`check1_witness_grid.py`, `check2_symbolic_all_alpha.py`, `check3_dominating_test_level.py`, `check4_combinatorics_n1_8.py`).
- `checks_n2_4/` — exact rational checkers for `n <= 4` (`check1_box.py`, `check2_probes.py`, `check3_signed_induction.py`, `check4_T_monotone.py`, `appendix_replay.py`).
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`.

## Replay

```sh
shasum -a 256 -c SHA256SUMS
python3 -I -B src/verify_zd_rand_iid_dichotomy.py
python3 -I -B checks_n2_4/check1_box.py checks_n2_4
python3 -I -B checks_n2_4/check2_probes.py checks_n2_4
python3 -I -B checks_n2_4/check3_signed_induction.py checks_n2_4
python3 -I -B checks_n2_4/appendix_replay.py checks_n2_4
```

## Primary reference

Francesco Orabona, *Leave-One-Out Testing by Betting*, https://arxiv.org/abs/2612.40567 (v1, 24 December 2026), Sections 7 and 10; code at https://github.com/bremen79/LOOT-Bets.

Note: `checks/lean_hypothesis_check.txt` is an append-only Lean snippet (not a standalone Lean file); append it to a copy of `src/zd_rand_iid_dichotomy.lean` to type-check.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25646875
