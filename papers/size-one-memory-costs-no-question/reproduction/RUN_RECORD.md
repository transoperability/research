# Run Record — 1.0.1

## 1. Permutation $(5,5)$ Solver-Free Certificate (`verify_perm55.py` + `perm55_table.csv`)
- Executed locally in `-I -B` and `-I -B -O` modes (Python 3.11.2, standard library only, 0 `assert` statements).
- Both runs exited `0` with identical stdout (`diff -u` empty), recorded in `witnesses/RUN_PERM55.log`:
  `PERM55_PASS entries=163 secrets=120 depth_hist=[(1, 1), (2, 1), (3, 5), (4, 19), (5, 70), (6, 24)] lower_4=[(0, 44, False), (1, 45, False), (2, 20, True), (3, 10, True)]`
- `verification/crosscheck/perm55_table.csv` SHA-256: `5f4c16b03310fa2154da7ffe0bc4c916e453a2f928cc7c7e062e7670c36a61ac`.
- Confirms Proposition 6: $u = 6$ (exhaustive depth-5 bitmask decision-tree search rules out depth $\le 5$ across all canonical opening splits) and $s \le 6$ (explicit 163-entry size-one strategy table replayed across all $120$ secrets).

## 2. Python Bitmask Cross-Check (`verify_independent_minimax.py`)
- Executed locally in `-I -B` and `-I -B -O` modes.
- Both runs exited `0` with identical stdout (`diff -u` empty), recorded in `witnesses/RUN_INDEPENDENT_MINIMAX.log`:
  `INDEPENDENT_MINIMAX_PASS reference_cells=17/17 perm55=(120,opt=6) ab2_bw_bp_2_7=6/6 stateless_bp_3_15=13/13 negative_control=4/4`
- **Negative control explanation (`negative_control=4/4`)**: Confirms Proposition 10(c) by verifying that a budget of $c - 1$ questions fails for two-peg black-peg AB Mastermind across $c = 3, 4, 5, 6$ (4/4 cases). The original `1.0.0` log is preserved as `witnesses/RUN_INDEPENDENT_MINIMAX_v1.0.0.log`.

## 3. Lean 4 Verification (`PeczarskiV12AB2cTheorem.lean`)
- Compiled under Lean 4.35.0 (`-DwarningAsError=true`) with 0 `sorry` / `sorryAx` across all three theorems (`two_distinct_pairs_exist`, `ab_bp_2c_stateless_wins_in_c`, `legal_questions`), using only standard axioms (`propext`, `Classical.choice`, `Quot.sound`).

## 4. PDF Build (`paper/main.tex`)
- Compiled with 3-pass `pdflatex -interaction=nonstopmode main.tex`: exit `0`, `0` errors, `0` overfull hboxes, `0` undefined references, `0` hyperref/pdftex warnings.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25535039
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
