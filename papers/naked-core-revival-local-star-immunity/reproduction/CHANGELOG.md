# Changelog

## 1.0.4 (2026-12-24)
Updated following post-release review:
- **Theorem 1 proof (CRITICAL derivative fix):** Corrected the interior Fan rim $r$-derivative from $9k+12+2\varepsilon-2k^2-4kr$ to $-4kr-3k^2+2k+2\varepsilon<0$ (and added the endpoint derivative $-4kr-3k^2+2k<0$, plus monotonicity in $\varepsilon$) for $k\ge2, r\ge3, \varepsilon\le2$.
- **Metadata & Page 1 sync:** Fixed `pdftitle` typo (`textttavg-EQ` -> `avg-EQ`), cleaned `pdfkeywords`, added `https://www.transoperability.org/` to Page 1, removed duplicate archive URL line in `README.md`, and updated `CITATION.cff` (`version: "1.0.4"`, `license: "CC-BY-4.0"`, `doi: "10.5281/zenodo.25615311"`, `type: article`, no `date-released`).
- **Proof & scope refinements:** Added the $r_F^*(k)$ tail argument ($P_F(k,3k)=8k^3-15k^2+15k+2>0$ and $P_F'(r)>0$ for $r\ge3k$); clarified $N=2m$ for $P_W(k,r)$ and `FAN_RIM_CHECKS=714` (`595` sign checks for $k\ge2$); promoted the heavy-apex Fan $p$-invariant $m(m-1)$ to Theorem 2(3) and updated Open Questions; updated Kerkmann et al. citation to issue year 2024 (accepted 2023).

## 1.0.3 (2026-12-24)
Updated following post-release review:
- **Theorem 1 proof (Fan rim exact gaps & unconditional negativity):** Added exact 3-case closed-form Fan rim payoff gap identities at $N = 2m$ (endpoint $r \ge 3$, interior with $\varepsilon$ endpoint neighbors, and $r = 2$) and proof that every right-hand side is strictly negative for all $k \ge 2$ without assuming $P_F(k,r) < 0$, establishing that the apex is the sole blocking bottleneck in Fan naked-core revival.
- **Verifier (`verify_multi_apex_wheel_fan_avg_eq.py`):** Added `FAN_RIM_CHECKS=714` (exact identity and `FAIL_FAN_RIM_SIGN` unconditional negativity checks for all Fan rim positions at $N = 2m$) and `R_F_STAR_CHECKS=8` ($k=1$ empty and $r_F^*(k) = 5, 7, 10, 12, 15, 17, 20$ for $k = 2, \dots, 8$). Changed all failure paths to return exit code `1` (`raise SystemExit(main())`) and added `--negative` tamper control (exits `1` on `FAIL_FAN_LOCAL_STAR`).
- **Terminology & hedonic-games literature:** Disambiguated `avg-EQ` at first occurrence in Section 1 (average-neighborhood egalitarian; distinct from average-based equal-treatment in altruistic hedonic games), clarified that $\mathrm{SC}(G)$ is the standard strict core (no weakly blocking coalition), and added references to Drèze & Greenberg (1980), Bogomolnaia & Jackson (2002), Kerkmann, Cramer & Rothe (2023), and Rothe & Schlotter (2025).
- **Theorem 2 proof, Table 1, Open Questions, and metadata:** Made $(N+1)C - DL$ parameters explicit for the Fan endpoint ($r \ge 3$, with positivity bound, and $r = 2$) and heavy-apex cases; qualified the Abstract claim to the single-heavy-hub configuration; clarified the $W^{(1,6)}$ sign convention $u_i(M_W) - u_i(H_{v_0})$; added the $r_F^*(k)$ summary row ($k = 2..8$) to Table 1; updated Open Questions to cite the follow-up study (`doi:10.5281/zenodo.25466035`) and refine remaining open problems; fixed `pdftitle` typo (`avg-EQ`); added `https://www.transoperability.org/` to Page 1; updated `CITATION.cff` to v1.0.3 with placeholder archive DOI.

## 1.0.2 (2026-12-23)
Updated following post-release review:
- Qualified the Fan endpoint slope $(k-2)(r-2)+1$ explicitly to rim endpoints of $F^{(k,r)}$ and added the exact closed-form payoff gap and proof for interior Fan rim hubs with $\varepsilon \in \{0,1,2\}$ endpoint rim neighbors.
- Corrected Table 1 last row to $N = p_v + 15;\; p_v + 13$ and weak-blocking threshold $p_v \ge 76$.
- Added 672 exact rational checks for interior Fan rim hubs and 3 exact weak-blocking checks for $W^{(1,6)}$ at $p_v \in \{75, 76, 77\}$.
