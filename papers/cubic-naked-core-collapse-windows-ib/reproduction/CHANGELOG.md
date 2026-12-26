# Changelog

## 1.0.2 (2026-12-23)

Corrections following post-release review of v1.0.1 (`doi:10.5281/zenodo.25548619`; Concept DOI `10.5281/zenodo.25314066`):

- **Attribution & external references (Section 1, References):** Corrected the attribution of `avg-EQ` to the average-based equal-treatment utility of Kerkmann et al. (*JAIR* 75, 2022, 129–169) for altruistic hedonic games, building on Nguyen et al. (AAMAS 2016), Dimitrov et al. (*Soc. Choice Welfare* 26, 2006), Drèze and Greenberg (*Econometrica* 48, 1980), Bogomolnaia and Jackson (*Games Econ. Behav.* 38, 2002), Rothe and Schlotter (TARK 2025), and Földes and Hammer (*Congressus Numerantium* 19, 1977) for complete split graphs.
- **Standard strict-core definition & verifier enumeration:** Updated `SC(G)` in Section 1 to prohibit weak blocking by *all nonempty coalitions* $S \subseteq V$ (Kerkmann et al., Definition 3.1). Updated `verify_split_sab_avg_eq.py` to enumerate all nonempty subsets $1 \le |S| \le N$ instead of connected subsets of size $\ge 2$ only; all $9$ Table 1 instances match the same `SC(G)` verdicts.
- **Theorem 2(3) completeness & title/abstract wording:** Added the $a = 2$ positivity polynomial ($2b^3 + 3b^2 + 3b + 16 > 0$) and the $S_{5,1} = K_6$ symmetry check ($-24 < 0$ for both scaled gaps at $N = 18$) to the proof of Theorem 2(3), and explicitly defined $b_{\max}(a)$. Updated the title from `Local-Star Invariance` to `Local-Star Immunity` and refined the abstract wording to *interpolating between complete cores ($K_m$) and complete bipartite structure*.
- **Theorem 3 positivity & verifier hardening:** Added the explicit one-line positivity bound in the proof of Theorem 3, clarified that vertices outside $M_{S_{a,b}}$ are arbitrary for Theorem 1, labeled the Table 1 gap as $u_{v_0}(M) - u_{v_0}(H_{v_0}) = 10/3$, noted $S_{a,1} = K_{a+1}$ in Section 1, and added `NEG_CTRL_CHECKS=2` plus an optional `--negative` mode (exit code `1`) to `verify_split_sab_avg_eq.py`.
- **Metadata hygiene:** Fixed broken `pdftitle` (`under avg-EQ`), added `https://www.transoperability.org/` alongside `.com` on Page 1, cleaned keywords, updated `Previous version (v1.0.1)` to `doi:10.5281/zenodo.25548619`, and set `CITATION.cff` to `version: "1.0.2"` with placeholder DOI `10.5281/zenodo.25584618` (omitting `date-released`).

## 1.0.1 (2026-12-23)

Corrections following post-release review of v1.0.0 (`doi:10.5281/zenodo.25314067`; Concept DOI `10.5281/zenodo.25314066`):

- **Table 1 (`S_{2,2}`, `p = (1,1,3,1)`, `N = 10`):** Corrected the parenthetical note from `$p_v$-invariant gap $20$` to `gap $10/3$; $(p_v+3)\cdot$gap $=20$ for every $p_v$`.
- **Abstract and Theorem 3:** Clarified that exact $p_v$-invariance along both boundary rays ($a = 2$ and $b = 1$) applies to the scaled gap.
- **Theorem 2:** Added the complete algebraic proof covering $a = 2$ positivity, the cubic collapse window analysis for $a = 3$ and $a \ge 4$, $B$-side negativity at $N = 2m$, and $P_2$ immunity polynomials at $N = 3m$ for $a \in \{3, 4\}$.
- **Section 4:** Separated the $1{,}536$ algebraic grid checks into $480$ checks for Theorem 1 and $1{,}056$ checks for Theorem 3.
