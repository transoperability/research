# Reproduction

Checks all 21 integer pairs of radii between 2 and 8 and the displayed example of radii 2 and 3 by exact rational arithmetic. The paper proves the formulas for all positive pairs satisfying the given growth law. Its examples are model calculations.

From the extracted archive root with Python 3.9 or later:

    shasum -a 256 -c SHA256SUMS
    python3 -I -B verification/verify_growth_thresholds.py

The LaTeX source uses XeLaTeX or Tectonic. Run the TeX build inside paper/.
