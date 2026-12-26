# Lean 4 formalisation scope

STATUS: COMPILES_RC0_DEFINITIONAL

- File: `verification/LegendreLcMod8.lean`, Init-only, no Mathlib import, no `sorry`.
- Replay: `lean -DwarningAsError=true verification/LegendreLcMod8.lean` -> rc=0, 2.5 s, no warnings.
- Axioms (checked by appending `#print axioms` in a scratch copy, not in the shipped file): `parity_bit_shift_one`, `qr2_half_collapse`, `nr2_full_regime` report `[propext, Quot.sound]`; `concrete_samples` reports none.
- What the file contains: a definition `legendreLC p s0` that is the answering table of the theorem written by case analysis on `p % 8`, and four lemmas that unfold that definition and close by `omega` / `decide`.
- Consequence: the three general lemmas are tautologies about the table, not statements about the linear complexity of any sequence. The file does not define the Legendre sequence, does not prove `L = p - deg gcd`, and does not carry the Frobenius argument. It should be cited as arithmetic bookkeeping, never as a formalisation of the theorem.

