# Reproduction

Checks endpoint examples from the published papers of Liang et al. and Miao et al. and synthetic two-interval cases using rational enclosures. The two acceleration caps are model inputs for illustration. The archive contains no unpublished measurements. See the paper for the hypotheses and analytic attainment arguments.

From the extracted archive root with Python 3.9 or later:

    shasum -a 256 -c SHA256SUMS
    python3 -I -B verification/verify_lifetime_bounds.py

The LaTeX source uses XeLaTeX or Tectonic. Run the TeX build inside paper/.
