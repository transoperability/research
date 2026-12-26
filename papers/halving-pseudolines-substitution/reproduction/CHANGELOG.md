# Changelog

## Version 1.0.1 (December 2026)

Changes following post-release review of Version 1.0.0 (`doi:10.5281/zenodo.25578884`):

1. **Theorem 1, Remark 2, and Open Question wording:** Restated Theorem 1 strictly in terms of the reach inequalities $r_- \ge d - 1$, $r_+ \ge d - 1$, and $r_- + r_+ \le d$, removing inaccurate geometric glosses on adjacent overlap and non-adjacent support disjointness. Added the explicit note in Remark 2 that disjointness of non-adjacent supports only requires $r_- + r_+ \le 2d - 1$ (e.g., $d = 3$, $r_- = r_+ = 2$), and aligned the Open Question wording accordingly.
2. **Exhaustive $d = 2$ search completion (Section 3, Theorem 3, Table 1, Abstract, Section 6, and verifier):** Completed the case enumeration over all nine pairs $(a, b)$ with $a \ge 2$ even, $b \ge 1$ odd, and $C = 2a + b \le 13$ by adding $(2, 9)$ (narrower box $0$, full box $117$, $k = 1$: $117$, $k = 2$: $0$) and $(6, 1)$ (narrower box $0$, full box $0$). The full-box total is now $423$ words across the nine pairs, all $I_2$-free at $k = 1$, with $S$ at $(4, 5)$ confirmed as the unique $k = 2$ survivor among all three pairs with $C = 13$.
3. **Open Question numerical constant:** Corrected the approximation for $13^{\log 3 / \log 2}$ in the Decisive step paragraph from $58.1$ to $58.29$ (the integer window $27 \le C \le 58$ is unchanged).

## Version 1.0.0 (December 2026)

- Initial release (`doi:10.5281/zenodo.25578884`).
