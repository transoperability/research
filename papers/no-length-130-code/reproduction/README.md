# Reproduction

Checks the generator matrix in Table 2 of Kurz's Divisible Codes (arXiv:2112.11763v5), its 256 words, projectivity, the residual-pair and moment arithmetic, the transfer of the exclusion, and the partial-spread hole count. The proof cites Kurz's uniqueness classification, short-length results, and adjacent length exclusions. The scripts check their stated consequences; the article supplies the induction and full proof.

From the extracted archive root with Python 3.9 or later:

    shasum -a 256 -c SHA256SUMS
    python3 -I -B -O verification/verify_residual.py
    python3 -I -B -O verification/verify_transfer.py

The LaTeX source uses XeLaTeX or Tectonic. Run the TeX build inside paper/.
