# Verification Run Record

- **Verifier:** `evidence/verify.py` (pure Python 3 stdlib `fractions.Fraction`, zero floats, zero randomness)
- **Dual-mode command:**
  - `python3 -I -B evidence/verify.py`
  - `python3 -I -B -O evidence/verify.py`
- **Result:** `HYPERCUBE_PEDAL_PASS cases=81 d2_square=9/9 d3plus_break=64/64 nc1=True nc2=True` (0-byte diff)
- **LaTeX:** 3-pass `pdflatex` with 0 warnings and 0 overfull/underfull hboxes.
