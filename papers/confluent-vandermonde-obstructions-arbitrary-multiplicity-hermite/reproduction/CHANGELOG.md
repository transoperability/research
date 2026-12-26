# Changelog

## 1.0.0 (2026-12-16)
- Proved the exact confluent Vandermonde determinant formula for arbitrary $s \ge 1$ points and multiplicities $m_1, \dots, m_s \ge 1$ over $\mathbb{Z}/n\mathbb{Z}$ and its Chinese Remainder Theorem factorization.
- Derived Smith Normal Form kernel formulas over $\mathbb{Z}/p^e\mathbb{Z}$ demonstrating super-divisor amplification ($27 > 9$ at $(m_1, m_2) = (2, 2)$ over $\mathbb{Z}/9\mathbb{Z}$).
- Proved zero-divisor challenge collapse for batched quotient checks over composite $\mathbb{Z}/n\mathbb{Z}$ ($5/15$ all residues and $4/8$ units over $\mathbb{Z}/15\mathbb{Z}$).
- Implemented pure-integer `verify.py`, compiled `paper/main.pdf`, and generated `SHA256SUMS`.

- **v1.0.0 (revision 2) (2026-12-16):** Resolved all LaTeX cross-references and citations via multi-pass `pdflatex` and removed the placeholder DOI string from the page-1 header and README.
