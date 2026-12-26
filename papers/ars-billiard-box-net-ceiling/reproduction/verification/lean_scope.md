# Lean declarations for the symmetric strip model

STATUS: COMPLETE

The formalized claims are the integer-valued reflection contradiction under the displayed fixed-point and gap hypotheses, existence of a usable ordering on the discrete circle, its discrete-circle contradiction, separation of unequal residues modulo a divisor of the period, and the two-by-two counting lemma. The five declarations in `BilliardBoxCeiling.lean` check these statements.

The manuscript applies the reflection argument to real values and real circular coordinates by hand and derives the conditional four-box ceiling from the prescribed CRT centers and gluing law. The geometric interpretation of those hypotheses and the correspondence with the area-178 polygon are outside this Lean development.

The two N=15 alignments are finite computations checked by `verify_symmetric_strip.py`. The general formula for ordered counts at arbitrary coprime pairs is a conjecture.
