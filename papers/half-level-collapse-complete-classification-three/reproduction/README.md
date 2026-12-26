# Half-Level Collapse and Complete Classification of Three-Block Open Realizability at Composite Positive Block Size Four

**Author:** Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID: 0009-0007-6512-3326  
**Version:** 1.0.0  

## Overview

This repository contains the manuscript (`main.pdf`, `main.tex`), vector figure (`fig_p1eq4_classification.pdf`), and exact rational verifier (`verify_p1eq4_complete_classification.py`) establishing the complete classification of block-symmetric three-block open realizability on the boundary of the Lorentz cut cone at composite positive block size $p_1 = 4$:

- **Proposition 1 (Half-Level Collapse):** For every even $p_1 = 2k \ge 4$ and coprime slope $(u, v)$, all balanced orbits on the half-level $r_1 = k$ satisfy a fixed nonzero homogeneous linear relation in $\mathbb{Q}^3$ (rank $\le 2$). At $p_1 = 4$, every rank-three slope must satisfy $4 \mid (v p_2 + u p_3)$.
- **Theorem 1:** Every partition $(4, p_2, 2)$ with $p_2 \ge 3$ odd is obstructed.
- **Theorem 2:** Every partition $(4, p_2, 4)$ with $p_2 \ge 3$ odd is obstructed.
- **Theorem 3:** Eight closed-form algebraic families certify open realizability for every unordered pair $\{p_2, p_3\}$ outside the two infinite families and a $14$-pair finite box ($p_2 \le 16$).
- **Theorem 4:** Within the $14$-pair finite box, $9$ pairs admit explicit rank-three witnesses and exactly $5$ sporadic pairs ($\{3,3\}, \{7,3\}, \{8,3\}, \{8,7\}, \{11,8\}$) are certified obstructed across all $103$ exact candidate slopes.
- **Corollary 1:** Composite $p_1 = 4$ doubles the number of infinite obstruction families relative to small primes $p_1 \in \{3, 5\}$ and breaks universal prime finiteness ($p_1 \ge 7$).

## Verification

Run the standalone exact rational verifier (stdlib `fractions` and `sys` only; zero floats, zero `assert` statements):

```bash
python3 -I -S -B verify_p1eq4_complete_classification.py
python3 -I -S -B -O verify_p1eq4_complete_classification.py
python3 -I -S -B verify_p1eq4_complete_classification.py --negative
```

The first two commands produce byte-for-byte identical output ending in `ALL_CHECKS_PASSED`; the `--negative` control intentionally injects a false rank-three claim for `(4, 11, 8)` at `(3, 4)` and exits with code `2`.

## AI Tools Disclosure

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25406179
