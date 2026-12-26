# How large must the degrees of a system of parameters for binary forms be? A cubic bound with constant 3

**Author:** Henry Chan Jung  
**Affiliation:** B2AGI · TRANSOPERABILITY  
**Web:** https://www.transoperability.com · https://www.transoperability.org  
**ORCID:** https://orcid.org/0009-0007-6512-3326  
**Version:** 1.0.0 (December 2026)

## Summary

Building on Bing Han, *Parameter degrees for binary forms and the minimal lists for octavics* (arXiv:2612.40990v1, 24 December 2026), and the classical Frobenius formula of Brauer (1942) and Roberts (1956), this package documents:

1. **Shifted-weight three-summand representation (Theorem 1.1):** Weights $c_1=1$, $c_2=2/3$, $c_3=1/3$, $c_4=3/10$, $c_j=1/j$ ($j\ge 5$) satisfy $\sum_{j=1}^m j c_j \le m + 8/15 < m+1$ and $\sum_{i=k+1}^{3k} c_i \ge 1$, giving a three-summand representation for every surviving index $j\ge 2$.
2. **Cubic upper bound with constant 3 (Theorem 1.2):** $C_n \le 3n(n-1)(n-2)$ for $n\ge 5$ (and $d\ge 3n^3$ for $n\ge 3$), lowering the leading cubic constant from 4 to 3.
3. **Odd-order quadratic lower bounds (Theorem 1.3):** $\liminf_{n\text{ odd}} C_n/n^2 \ge 1/8$ and $\liminf_{n\equiv 1\pmod 4} C_n/n^2 \ge 5/36$ via Han's even-order residue and run-expansion method (proof of Theorem 2.9) and the Brauer–Roberts Frobenius formula.
4. **Exact small-odd optima of Han's construction (Theorem 1.4):** $C_{11}>4$, $C_{13}>16$, $C_{15}>8$, $C_{17}>24$, $C_{19}>24$, $C_{21}>48$, $C_{23}>36$, $C_{25}>80$.

## Contents

- `paper/main.tex` — LaTeX source of the manuscript
- `paper/binary-form-parameter-degrees-1.0.0.pdf` — Compiled PDF
- `scripts/verify_han_binary_form_hsop.py` — Pure-integer Python verifier (supports `--negative 1..4`)
- `scripts/verify_han_binary_form_hsop_c99.c` — Companion ISO C99 verifier (byte-identical output with Python)
- `scripts/cutoff_check.py` — Pointwise cutoff checker ($n=3\dots 400$)
- `scripts/odd_lower_check.py` — Odd lower-bound and Frobenius/run-expansion checker ($h\le 1200$)
- `scripts/three_summand_check.py` — Exhaustive three-summand checker ($m\le 22$)
- `formal/han_binary_form_hsop.lean` — Lean 4 arithmetic checks (T01–T10)
- `formal/lean_hypothesis_check.lean` — Hypothesis satisfiability check
- `data/` — Recorded script outputs (including prior Lean 4.35.0 run)
- `SHA256SUMS` — SHA-256 checksums for all package files

## Reproduction

```bash
python3 -I -S -B -W error scripts/verify_han_binary_form_hsop.py
gcc -std=c99 -O3 -Wall -Wextra -Werror -o /tmp/verify_c99 scripts/verify_han_binary_form_hsop_c99.c && /tmp/verify_c99
python3 -I scripts/cutoff_check.py 400
python3 -I scripts/odd_lower_check.py 300 1200
```

## Acknowledgments

Thanks to Bing Han for making arXiv:2612.40990v1 publicly available.

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25642657
