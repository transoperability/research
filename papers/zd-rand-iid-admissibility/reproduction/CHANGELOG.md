# Changelog

## 1.0.2 (2026-12-26)

- Added default sibling-directory `sys.path` fallback (`os.path.dirname(os.path.abspath(__file__))` when no CLI argument is supplied) to `checks_n2_4/check1_box.py`, `checks_n2_4/check3_signed_induction.py`, and `checks_n2_4/check4_T_monotone.py` so replay succeeds with zero command-line arguments.

## 1.0.1 (2026-12-26)

- Fixed bibliography entry for `{Wan24}` (Ruodu Wang, *The only admissible way of merging arbitrary e-values*, `arXiv:2409.19888`, *Biometrika* 112(2), 2025, `doi:10.1093/biomet/asaf020`).
- Fixed bibliography entry for `{ZD26}` (Yifan Zhu and John C. Duchi, *Finite-sample nonparametric mean tests: Leave-one-out duality and asymptotic optimality*, `arXiv:2609.05360 [math.ST]`, 2026).
- Replaced `__import__("os")` in `checks/check1_witness_grid.py` with a standard `import os` statement.
- Seeded NumPy's RNG (`np.random.seed(20261226)`) in `checks/check3_dominating_test_level.py` so `-I -B` and `-I -B -O` outputs match byte-for-byte.
- Renamed append-only snippet `checks/lean_hypothesis_check.lean` to `checks/lean_hypothesis_check.txt` and documented usage in `README.md`.

## 1.0.0 — 2026-12-26
- Initial manuscript and reproduction bundle answering the i.i.d. admissibility question for ZD-rand in Orabona (arXiv:2612.40567v1, Sections 7 and 10):
  - Proves inadmissibility for every `n >= 5`, `a > 0`, and `alpha in (0, 1)` via explicit Regime 1 (`alpha < 1/2`) and Regime 2 (`alpha >= 1/2`) witness curves and a weighted AM-GM box/continuity lemma.
  - Proves admissibility for every `n <= 4`, `a > 0`, and `alpha in (0, 1)` via Theorem 11 (`n = 1`), a box rigidity lemma on `[-a, b]^n` with `alpha(1 + b/a)^n <= 1` discharging all samples with nonpositive maximum, and a signed lexicographic induction with Lemmas 17–20 (`n = 2, 3, 4`).
