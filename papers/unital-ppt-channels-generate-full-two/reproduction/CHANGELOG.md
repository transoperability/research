# Changelog

## v1.0.1 (2026-12-21)
- Corrected Theorem 1, Abstract, Table 1, and Theorem 2 to remove the false inclusion chain `STAB_2 ⊂ B_2^{H1} ⊂ SEP_2` (noting `STAB_2` and `SEP_2` are incomparable due to stabilizer Bell states).
- Corrected the Pauli images of `Lambda_{(5,12,13)}` on `ZI`, `ZZ`, and `IZ` in the proof of Theorem 3.
- Distinguished `y_stab <= 1` witness violation thresholds (`139/209`, `169/239`) from exact `STAB_2` exit thresholds (`109/249`, `169/309`) and `SEP_2` exit thresholds (`sqrt(24961)/(238+sqrt(24961))`, `169/407`).
- Corrected the geometric description of `y_stab <= 1` from a facet to a supporting hyperplane meeting `STAB_2` in a 1D edge.
- Updated Table 1 H3 `y_stab` Max to `sqrt(2)` (attained; `239/169` at the `(5,12,13)` witness) and clarified Theorem 2.
- Re-verified `evidence/verify.py` under `/usr/bin/python3 -I -B` and `-O` (stdout-only, byte-identical).

## v1.0.0 (2026-12-19)
- Replaced `import ast` self-audit in `evidence/verify.py` with allow-listed lexical scanner (`re`-based `self_audit_scan`) so all imports comply with the stdlib allow-list.
- No changes to mathematics, theorem statements, numerical witnesses, or `paper/main.pdf`.

## v1.0.0 (2026-12-15)
- Dropped Pauli-diagonality and output separability while retaining both unitality and the PPT Choi condition across in|out.
- Proved collapse of the unital PPT bound-magic region to the full quantum state space D(C^{2^n}) for all n >= 1.
- Proved via an exact sum-of-squares identity that y_stab = (1/2)(IZ + ZI + XX - YY) <= 1 holds on all of SEP_2.
- Constructed exact rational (3,4,5) and (5,12,13) Pythagorean unital-PPT witnesses achieving y_stab = 31/25, 239/169 and Bell fidelities 16/25, 144/169 > 1/2, plus Pauli-twirl collapse and exact exit thresholds 139/209 and 169/239.
