# Changelog

## 1.0.2 — 2027-01-01

- Made the signed-action arrival model explicit in Theorem 1 ($q^-,q^+\ge0$, $q^-+q^+\le1$, $R+q^+-q^-\in[0,B]$, $B\ge1$, edge flow caps $q^+\pi_R(k)$ and $q^-\pi_R(k+1)$) and replaced "all finite arrivals" with "every arrival with $q^-+q^+\le1$" in the Abstract and Theorem 2.
- Sharpened the shift-invariant barrier in Theorem 1 from $\varepsilon>\sqrt{\log B/(8B)}$ to $\varepsilon>c_0\sqrt{\log B/B}$ for every fixed $c_0<1/\sqrt{2}$ and all sufficiently large $B$, filling the exact tail bound, $L=\lfloor\sqrt{B}\rfloor\le m_1-m_0$, and exponent step $\varepsilon(N+L)\le\varepsilon^2B+3\varepsilon+\varepsilon\sqrt{B}$.
- Completed the Theorem 2 ($B=2$) attainment proof with the Lipschitz/a.e.\ derivative note, explicit proof of $a\le x$ via $(a-x)'=\alpha^*-2z\ge0$, two-case proof of $\sum_k\min(\pi_R(k),\pi_R(k+1))\ge\alpha^*$, and explicit edge and state flow caps under $q^-+q^+\le1$.
- Completed the Theorem 3 (discrete Laplace) proof with the $\alpha\le0$ guard, mirror centre $B-c$, direct convex-endpoint evaluation $d\mu/dc=1-(\lambda^{m+1}+\lambda^{B-m})/(1+\lambda)\ge1-\lambda^W$, and explicit truncation-mass accounting before the unimodal sum bound.
- Corrected truncated lower bounds at $B=16$ and $B=256$ to $0.220$ and $0.060$ (previously $0.221$ and $0.061$), updated the Figure 1 bar label to $0.45789$, renamed remark labels (`rem:heat-bridge`, `rem:atp-upgrade`), noted legacy checks in Table 1 caption, and updated the journal title of Feldman, Svensson, and Zenklusen (2021) to *SIAM J. Comput.* 50(2):255--300.

## 1.0.1 — 2027-01-01

- Demoted the unproved two-piece normal heat bridge (former Theorem 1 and Table 1) and conditional Bernoulli ATP upgrade (former Theorem 5) to open Remarks, and removed the heat-bridge curve from Figure 1.
- Added complete proofs and formal definitions for Theorem 2 (universal target-scheme and shift-invariant barriers), Theorem 3 (exact $B=2$ target schemes: $3/7$ symmetric piecewise-linear optimum and $\frac{2e}{1+4e} \approx 0.45789$ optimum among all target schemes, attained for all finite arrivals), and Theorem 4 (balanced-flow discrete Laplace scheme with decay equal to compression, achieving loss $(1+o(1))\sqrt{\log B/B}$).
- Corrected decimal rounding: $\frac{2e}{1+4e} \approx 0.45789$ (previously $0.45798$), gain over $1/3$ is $+37.37\%$ (previously $+37.39\%$), and small-capacity barrier lower bounds rounded to $0.221$ ($B=16$) and $0.061$ ($B=256$).
- Fixed attribution of arXiv:2607.01516v1 (unit-capacity ratios $22$ non-i.i.d.\ and $4$ i.i.d., large-capacity i.i.d.\ $1+O(\log B_0/\sqrt{B_0})$) and added OCRS origin citations (Feldman, Svensson, and Zenklusen 2016; Chekuri, Vondrak, and Zenklusen 2014).
- Updated Table 2 gate 4 count from 55 pairs to 96 pairs to match the script output, and explicitly stated in Section 3 that the script checks selected integer inequalities while the theorems rest on the written proofs.
- Updated Open Questions (marking target-scheme $B=2$ optimality settled) and `Key idea.` box.
- Removed the unminted own-version DOI line and legacy URL-wrapping macros from page 1, removed the trailing slash from the author website URL, and moved concept and prior DOIs under `identifiers:` in `CITATION.cff`.

## 1.0.0 — 2026-12-31

- Initial release of "Balanced-flow barriers and exact capacity-two two-sided OCRS bounds".
- Cites both Aggarwal, Gupta, Wang, and Zhao (arXiv:2607.01516v1, July 1, 2026) and the two-sided OCRS preprint (arXiv:2612.47460v1, December 29, 2026) with explicit attribution boundaries.
- Includes standalone pure-integer verifier (verification/verify_two_sided_ocrs.py) with explicit runtime checks (zero asserts, zero floats, zero division/modulo, imports only sys) and negative controls 1..4.
