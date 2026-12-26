# Changelog

## 1.0.3 (2026-12-25)
- Fixed author block to list www.transoperability.com and www.transoperability.org once each.
- Separated the distinct-weight refinement values (16,822 / 16,883 / 71,518) into their own hand-computation row in Table 2 so they are not attributed to the automated verifier suite.
- Qualified exhaustive search claims as bounded-box exhaustive (w_0 = 0, |w_i| <= t+1).
- Added explicit t-size and k >= M-1 = B(m-1) quantification to Theorem 3 and scaling parameter alpha = sqrt(c)/2 for arbitrary fixed c > 0.
- Gave exact even/odd refined-bound loss expressions, added the sorted-weight extremal justification for Sum(j-i), specified exact Part 3 verifier t-ranges, removed "(deposit pending)" from README.md, and cleaned PDF metadata keywords.


## 1.0.2 (2026-12-25)
- Corrected Theorem 1 explicit odd-$M$ formula: for $M = 2k+1$, $S(2k+1,t) = (3k^2+k)T - 2k(k+1)(2k+1)/3$ (matching the main formula and $M=3 \Rightarrow S=4t$). Expanded the sorting proof with explicit triangle-inequality, symmetric-cancellation, and constant-sum steps.
- Broadened Section 1 channel definitions to match arXiv:2612.37558v1: arbitrary split $t = t_1 + t_0$, $T = t+1$, $d_A(x,y) = \max(d_{10}(x,y), d_{01}(x,y))$, systematic encoding $\mathrm{Enc}(u) = (u, p_u)$, and explicit $r_{\mathrm{asym}}(k,t)$ notation. Added $(t \ge 5, k > t)$ condition on Ge et al.'s symmetric lower bound.
- Corrected attribution of the $3(t+1)$ ceiling throughout (Abstract, Section 1, Corollary, Section 3, Table 2): it is a consequence of the closed form of the refined bound, not a statement of Hareesh--Rajan Theorem 5.
- Completed Corollary peak proof for odd $m = 2k+1$ (noting $t=1{,}000$ exact max $2{,}901$ occurs at odd $m=81$), stated the domain $2 \le m \le \min(k+1, t+2)$, and clarified Table 1's asymptotic column headers as ceilings ($\lceil \cdot \rceil$) with unrounded decimals in text.
- Quantified asymptotic limits over any sequence $k = k(t) \ge c\,t^{2/3}$ and justified $\limsup_t r_{\mathrm{asym}}(k,t)/t \le 8$ via monotonicity and the next $t' \le 2t+1$ with $t'+1$ a power of two.
- Cited earlier note doi:10.5281/zenodo.25577961 ($2 \le M \le t+1$) in Section 2 and updated the novelty boundary accordingly.
- Added the explicit directed-distance derivation of $H_{ij} \ge 2T - 2(j-i) - \lfloor r/B \rfloor$, explicit extremal-placement rationale for the distinct-weight refinement (including $16{,}822$, $16{,}883$, and $71{,}518$ at $t=20{,}000$), and explicit parameter choice $B = m = \lceil t^{1/3} \rceil$, $M = B(m-1)+1$.
- Aligned Lean 4 header comment and Section 4 disclosure (no live Lean type-check run in verification sandbox; scope limits for `thm06`, `thm10`, `thm12`, assembly step, and distinct-weight refinement).
- Fixed author block to list `www.transoperability.com` and `www.transoperability.org` once each; clearly labeled DOI lineage in `README.md`.
- Updated `verification/check_independent_afcc_weight.py` to reject unknown CLI flags (including `--negative`) with exit code 2 instead of silently ignoring them.

## 1.0.1 (2026-12-24)
- Post-release review revision addressing four manuscript items:
  1. Added the complete sorting proof of Theorem 1 (closed form for S(M,t)).
  2. Corrected Section 3 lead sentence and proof of Theorem 3: B is the number of parity-weight intervals (not their width), using nested messages u_i = 1^i 0^{k-i}.
  3. Removed "Sharp" from Theorem 3 title and noted the strictly stronger distinct-weight refinement 4[floor(m^2/4)(M-m) + C(m+1,3)], which gives r >= 16,883 at t=5,000, (M,B,m)=(497,31,17) and r >= 16,822 at (365,26,15).
  4. Scoped the asymptotic ratio r/t -> 4 to the subsequence where t+1 is a power of two (and noted 4 <= liminf r/t <= limsup r/t <= 8 for general t by monotonicity).
- Updated version metadata and Concept DOI / previous-version DOI links.

## 1.0.0 (2026-12-24)
- Initial release proving the closed form of S(M,t) for 2 <= M <= t+2 (Remark 8 of arXiv:2612.37558v1), the corrected second-order refined Plotkin peak 3T - 2*sqrt(8T/3) + O(1), and the weight-bucketed asymmetric lower bound r >= 4t - O(t^{2/3}).
- Reconciles all three t=5,000 benchmark values (16,740, 16,815, 16,874) with exact (M, B, m) parameters and k conditions.
- Python dual-mode and ISO C99 verifiers match byte-for-byte (`TOTAL_FNV1A_64=09d2577ab6ca39fd`); independent checker passes 6/6.
