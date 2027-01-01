# Changelog

## 1.0.3 (January 1, 2027)
- Post-release review repair above public version `1.0.2` (DOI `10.5281/zenodo.25855283`; prior `1.0.1` DOI `10.5281/zenodo.25834900`, `1.0.0` DOI `10.5281/zenodo.25828188`; concept `10.5281/zenodo.25828187`):
  - **Theorem 2(1) / Abstract (2):** Stated both component gap identities: $g^{(k)}(\mathrm{BSC}_a\boxplus\mathrm{BSC}_b)=(1-r^2)r^{2k}$ ($r=ab$, check operation) and $g^{(k)}(\mathrm{BSC}_a\circledast\mathrm{BSC}_b)=(1-a^2)(1-b^2)F_k(a,b)$ (combining two conditionally independent observations of one bit), with the exact agree/disagree derivation. Scoped $F_k(a,b)\ge X^{2k}+\tfrac{1}{4}b^{2k}$ to finite-grid checks for $k=1,2$ only, and noted in Open Questions (iii) that if it holds, $1/4$ cannot be increased ($a=b=t\to 1^-$).
  - **Abstract / Key idea:** Corrected the description of Kudekar--Urbanke (`arXiv:2612.39978v1`): they define channel price $L_c$, show equal-price equal-capacity families admit subexponential degrees, determine the optimal exponential exponent for families containing the BEC, and leave open whether equal prices are necessary for arbitrary two-channel equal-capacity pairs.
  - **Definition 1 / Remark:** Defined variable-node combination $\circledast$, added the explicit entropy series $H(x)=1-\sum_{j=1}^\infty w_j m_j(x)$ with absolute convergence, and defined the unweighted dominance bound in the remark.
  - **Verifiers & archival disclosure:** Updated `verify_bms_price_cone_gap_combining.py` comments to match the $\boxplus$/$\circledast$ distinction; tightened `verify_bms_price_cone_gap_combining.c` `main()` to reject invalid `--negative` arguments with exit status `2`; disclosed in `paper.tex` and `README.md` that the bundled C/Lean files carry v1.0.0 archival headers/names.
  - **Pre-flight & bibliography:** Renamed the version-history label in `README.md` to `Prior public versions:`, added Crossref DOI `10.1017/cbo9780511791338` for Richardson and Urbanke (2008), and bumped version to `1.0.3` (no top-level `doi:` in `CITATION.cff`).

## 1.0.2-rc1 (January 1, 2027)
- Substantive repair above public version `1.0.1` (DOI `10.5281/zenodo.25834900`; prior `1.0.0` DOI `10.5281/zenodo.25828188`; concept `10.5281/zenodo.25828187`):
  - **Theorem 2(1) / Abstract (2):** Replaced the false equality for $g^{(k)}(\mathrm{BSC}_a\circledast\mathrm{BSC}_b)/((1-a^2)(1-b^2))$ with $g^{(k)}(\mathrm{BSC}_a\circledast\mathrm{BSC}_b)=(1-r^2)r^{2k}$ ($r=ab$). Separated the companion quantity $F_k(a,b)$ (explicit counterexample at $a=b=1/2,k=1$: $5/48\ne 32/125$), noted its tanh-addition form, and scoped $F_k(a,b)\ge X^{2k}+\tfrac{1}{4}b^{2k}$ to finite-grid checks for $k=1,2$ only.
  - **Check-node convolution notation:** Changed $\circledast$ to $\boxplus$ in the entropy-series identities (Abstract (1), Definition 1 with the tanh-product rule $U_{b\boxplus z}=U_bU_z$, summary table, Theorem 1 statement and proof, and Theorem 2(2)). Theorem 2(1) retains $\circledast$ for $\mathrm{BSC}_a\circledast\mathrm{BSC}_b=\mathrm{BSC}_{ab}$.
  - **Price-necessity scope & degree constants:** Removed the unproven claim that Kudekar--Urbanke ask equal-price necessity in `th:exact` or that the Abel cone implies $L_b\ne L_c$; removed the broken $L_c$ definition and the unproven $L_b>L_c$ ordering remark; reattributed $31/25=1.24$ and $1.26993\dots$ to the $r=2$ BEC degree constant in Kudekar--Urbanke \S4.1.
  - **Abel identity & tail bound:** Fixed the finite-horizon boundary term sign from $+S_N a_N$/$+S_N(1-m_N(z))$ to $-S_N a_N$/$-S_N(1-m_N(z))$; changed the tail-sum equality to the alternating-tail inequality $\le \frac{1}{(2N+1)\ln 2}$; separated unweighted $S_k^\beta,T_\ell^\beta$ from weighted $S_k,T_\ell$; made explicit that $T_{N-1}(m_{N-1}-m_N)\ge 0$ is absorbed into the inequality.
  - **Witness units & Theorem 1 contrapositive:** Clarified that $\beta_a,\beta_c$ are unweighted algebraic witnesses (not BMS moment-difference profiles), documented the grid point $u=9/10$ and scale $10^{12}$ for `148344210000`, clarified zero-handling in "at least two sign changes", and separated the contrapositive for $T_\ell<0$.
  - **Bibliography & README:** Removed unreferenced Mergen (2026) mentions; added pages `227--330` and DOI `10.1561/0100000013` to Land--Huber (2006) and `60(12):7389--7415`, DOI `10.1109/TIT.2014.2360692` to Kumar et al. (2014); updated README lineage to prior public DOI `10.5281/zenodo.25834900`.
  - **Verifier & gifts:** Made `verify_bms_price_cone_gap_combining.py` fail closed (exit code `2` on invalid flags or `--negative` outside `{1,2,3,4}`); clarified the `1627/2520 < 694/1000` comparison; connected $g^{(0)}(z)=d_1(z)$; added the explicit $j=2$ Abel sum for Theorem 2(2) and the BSC/BEC test-channel remark.

## 1.0.1-rc1 (December 31, 2026)
- Substantive repair above public version `1.0.0` (DOI `10.5281/zenodo.25828188`, concept `10.5281/zenodo.25828187`).

## 1.0.0-rc2 (December 31, 2026)
- Pre-flight layout repair only.

## 1.0.0 (December 31, 2026)
- Initial release candidate manuscript (`1.0.0-rc1`) with pure-integer Python 3 verifier plus companion C99 and Lean 4 verifiers.
