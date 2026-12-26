# Exact period certificates for five binary recurrences

Exact reproducibility checks for five public binary recurrences of degrees four through eight. The quotient-residue certificate establishes least periods 15, 31, 63, 127 and 255. A short argument proves the classical balance and correlation statements for the stated model.

## Replay

Use Python 3.9 or newer and run from the extracted directory.

    shasum -a 256 -c SHA256SUMS
    python3 -I -B -O verify.py

The verifier returns a nonzero exit code if any check fails.

## Sources

- https://cacr.uwaterloo.ca/hac/about/chap6.pdf
