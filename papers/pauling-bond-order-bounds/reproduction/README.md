# Pauling bounds · 1.0.0

Henry Chan Jung · B2AGI · TRANSOPERABILITY
B2AGI, Transoperability, Theory of Transoperability, ToT
https://www.transoperability.com/ · https://www.transoperability.org/

From this directory, use Python 3.9 or newer. The verification script
uses the standard library. Compare each run with expected.txt.

    sha256sum -c SHA256SUMS
    python3 -I -B verify_bounds.py > normal.txt
    python3 -I -B -O verify_bounds.py > optimized.txt
    diff -u expected.txt normal.txt
    diff -u expected.txt optimized.txt

The tests check rational identities and examples. See main.pdf for the
general arguments. The LaTeX source is main.tex.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25141137
