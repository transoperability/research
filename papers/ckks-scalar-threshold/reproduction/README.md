# The One-Percent Boundary in a Six-Step Scalar CKKS Error Model

Run the commands from the extracted archive directory.

    shasum -a 256 -c SHA256SUMS
    python3 -I -B -O verify.py

The comparison is exact in Python 3.9 or newer and uses only the standard library.
It includes both interval checks and separate polynomial and recurrence evaluation.
The paper contains the general coefficient and monotonicity proof.

The optional Lean checks use Lean 4.35.0 with Mathlib. In a compatible Mathlib
project run the following command with the extracted file's absolute path.

    lake env lean -DwarningAsError=true /path/to/Threshold.lean

The LaTeX source can be typeset with Tectonic or a compatible LaTeX distribution.
