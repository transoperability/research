# Weighted spectra and character collisions of small fullerene duals

## Replay

Run from the extracted archive. Python 3.9 or later is sufficient for the numerical checks. The Lean file uses Lean 4.35.0 without Mathlib.

**Exact fullerene replay**

~~~sh
cd verification/fullerene_algebra_minimality && shasum -a 256 -c SHA256SUMS && python3 -I -B verify_v05_fullerene_algebra.py
~~~

**Lean kernel**

~~~sh
lean -DwarningAsError=true verification/fullerene_algebra_minimality/BuchstaberV05FullereneAlgebra.lean
~~~

**Modular gcd and dense endpoint cross-check**

~~~sh
python3 -I -B verification/fullerene_algebra_minimality/verify_crosscheck.py
~~~
