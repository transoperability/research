# Changelog

## Version 1.0.1 (1 January 2027)

Following post-release review of Version 1.0.0 (`doi:10.5281/zenodo.25421619`), Version 1.0.1 introduces five substantive improvements:

1. **Odd-Coset-Capped Second-Moment Baseline in Table 2:** Applied the trivial odd-coset ceiling $A_w(C^\perp) \le 2^{r-1}$ uniformly to the second-moment baseline across all 42 cells of Table 2 (correcting seven over-ceiling entries at $w = 5$, $r \in \{4,5,6\}$ and $w = 7$, $r \in \{6,7,8,9\}$) and replaced the unqualified phrase "uniformly tightens" with the exact verified count (34 strictly tightened, 8 matched out of 42 cells).
2. **Discrete Quadratic Majorant Certificates (Proposition 3.4 & Table 3):** Exploited integrality $a_x \in \mathbb{Z}_{\ge 0}$ and the box constraint $a_x \le t$ to sharpen $[12,6,\ge 3]$ to the attained bound $A_3(C^\perp) \le 8$ (with explicit full-rank witness $S = \{1,2,3,7,20,21,23,31,40,47,48,55\}$) and analytically exclude $[14,7,\ge 3]$ via $A_3(C^\perp) \le 12 < 14$, completing unbroken half-rate-or-above $\mathcal{L}_3$ exclusion through $n \le 15$ (19 admissible pairs) and advancing Open Question 4.1 to $[16,8,\ge 3]$ (with four explicit verified integer majorant certificates tightening $[16,8,\ge 3]$ to $A_3(C^\perp) \le 20$ for $t \in \{21,22,23,24\}$).
3. **Literature Positioning & Verified DOIs:** Positioned $\mathcal{L}_w$ against classical locally recoverable codes (Gopalan--Huang--Simitci--Yekhanin, Cadambe--Mazumdar) and Pless power moments (Pless, Kiermaier--Kurz), and added verified DOIs across the bibliography.
4. **Self-Contained Derivation in Theorem 2.4:** Included the complete five-line derivation of the first-moment, second-moment, and $D_w(n,r)$ cancellation identities directly inside the proof of Theorem 2.4, and added explicit rank-4 attainment witnesses to Corollary 3.3.
5. **Upgraded Verifier & Build Parity:** Extended `verification/verify_sum_free_third_moment.py` with discrete quadratic majorant verification, sharp attainment witnesses, bundled negative controls (`--negative {1|2|3|4}`, exiting with status `1`), and fail-closed CLI parsing (exiting with status `2`), alongside deterministic three-pass `pdflatex` build parity and `CITATION.cff` updates.

## Version 1.0.0 (16 December 2026)

- Initial public release (`doi:10.5281/zenodo.25421619`).
