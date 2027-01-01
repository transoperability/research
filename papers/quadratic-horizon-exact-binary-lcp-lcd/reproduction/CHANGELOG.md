# Changelog

## v1.0.3 (2027-01-02)
- Repaired Theorem 2(b) analytic-range proof ($k \ge 28$): removed the invalid opening deduction, corrected the sufficient-condition logarithm and constant coefficients to $k^2/8 - 2k - \log_2(k^2/8 + 2k + 1) - 2 \ge 0$ (32.72 at $k=28$), and added one-line justifications for $\tau(\ell) \le \ell$, $w_2(t-1) \le \log_2 t$, the $m=7$ bound ($<116.5 < 2^7$), and $\tau(\ell) < 2^{k-1}$.
- Tightened the $m=8$ ($36 \le k \le 44$) analytic bound in Theorem 2(b) from $\tau(\ell) \le 242$ to $\tau(\ell) < 170.2 < 2^8$ (so $\tau(\ell) \le 170$).
- Promoted the closed-form gap $\max_{x\ne 0} L_{D_t}(x) - \rho(2t+2\ell) = \lfloor(t+2)/2\rfloor - 2 - \mathbf{1}_{t\equiv 0\pmod 4}$ to the statement of Proposition 5 and added the two-line derivation showing why the $+1$ adjustment occurs precisely at $t \equiv 0 \pmod 4$.
- Scoped undecided pairs explicitly in the Abstract and Theorem 3(c) to $k \ge 6$, $2 \le r \le k-2$, $k \bmod 8 \notin \{0,3,6,7\}$.
- Added the one-line rank implication in the Theorem 1 hypothesis (odd $\tau(G)$ makes $G_C G_C^{\mathsf{T}} = M_G M_G^{\mathsf{T}}$ invertible, forcing $\dim C_G = k$).
- Noted in Open Questions (Decisive step) that odd $\tau(G)$ forces $\mathrm{MaxCut}(G) \ge 18$, so the $(k=9,r=5,n=480)$ graph-deletion target is the equality $\mathrm{MaxCut}(G) = 18$.
- Standardized cover metadata (versioned date, Concept DOI + previous version 1.0.2 DOI, website without trailing slash, plain clickable DOI links), switched to `\paragraph{Use of AI tools.}`, and replaced "collapse" with "drop".
- Verifiers (`verify_lcp_lcd_bounds.py`, `verify_lcp_lcd_bounds.c`) and Lean source (`lcp_lcd_quadratic_bounds.lean`) are unchanged from v1.0.2.

## 1.0.2 (2026-12-29)
- Added the full four-step analytic derivation for the $k\ge 28$ LCP range in the proof of Theorem 2(b) (upper bound $U_{\mathrm{single}}(k)\le k^2/8+2k$, $\tau(\ell)<(\ell+\log_2(\ell+1))/2+1$, $\tau(\ell)\le k^2/8$, and maximal $m\ge 7$ with $m(m+1)/2\le k$), and noted that $\ell=0$ follows directly from eq. (1).
- Corrected the page range of Araya, Harada, and Saito (2021) from pp. 2295--2312 to pp. 617--640.
- Added the closed-form Corollary 1 gap formula $\lfloor(t+2)/2\rfloor-2-\mathbf{1}_{t\equiv 0\pmod 4}$ for all $t\ge 2$ in Proposition 5 and noted that $d_{\mathrm{LCD}}(2t+1,2t)=2$ holds unconditionally by the Singleton bound for the $[2t+1,2t,2]$ SPC family.
- Specified the multi-block DP rules in the Table 2 caption, added the loss-sum check $12+6+\rho(k-10)=\rho(k+62)$ in Theorem 3(b), updated Section 6 to "All five parts" with the remainder $\le 10$ note, and stated the $10$-vertex $31$-edge graph-deletion subproblem for $(k=9,r=5,n=480)$ in Open Questions.
- Removed the own-version DOI line and raw DOI link macro from page 1, removed the trailing slash on `www.transoperability.com`, bumped metadata to 1.0.2, and moved the v1.0.1 DOI (`10.5281/zenodo.25737366`) under `identifiers:` in `CITATION.cff`. Verification scripts and Lean source remain byte-identical to v1.0.1.

## 1.0.1 (2026-12-29)
- Corrected the count of newly resolved $r=5, k\ge 10$ cells from seven to six ($k\in\{10,12,13,17,18,20\}$; $k=14$ has $14\bmod 8=6$ and was already covered by Zheng's Theorem 4).
- Added explicit self-contained definitions of $w_2(t)$, $\tau(\ell)$, $\rho(j)$ (with $\rho(j)=0$ for $j\le 0$), Zheng's Table I blocks $N,P,R,U,V,A,D$, and $W(p,\ell)$ in Section 1, plus classical citations to Kirchhoff (1847) and Cayley (1889).
- Fixed Theorem 1 dimension hypothesis ($\mathrm{MaxCut}(G)<s2^{k-1}$, in particular odd $\tau(G)$) and restricted part (c) to $t\ge 2$ (noting $t=1$ as an embedded two-coordinate block).
- Added the direct-sum lemma (disjoint supports, block-diagonal Gram matrix, loss additivity, $k-2t\ge 2$) and the finite/analytic LCP split ($k=6\text{--}27$ exhaustive check, $k\ge 28$ analytic bound, plus $\tau(\ell)<2^{k-1}$ and $\ell<s(2^{k-1}-1)$) to Theorem 2, and clarified the $s\ge 1$ quantifier.
- Downgraded $U_{\mathrm{multi}}(k)\sim k^2/4$ from a theorem assertion to an open question (Question 3), reporting DP-computed consecutive ceilings in Table 2 and renaming column $\ell_{\max}$ to "max reachable $\ell$ (DP)".
- Added the two-line derivation of $\Delta=\rho(k-2)$ from Zheng's Theorem 3 ($d_{\mathrm{LCP}}(2^k-2^r,k)=2^{k-1}-2^{r-1}$) to Theorem 3 and defined $Q_5$ explicitly.
- Rephrased Proposition (SPC) to keep $C_{2t+1}$ and delete its complement $D_t$, and added the full proof ($J_{2t}-I_{2t}$ outer-product sum and exact loss formula $L_{D_t}(x)$).
- Replaced incomplete secondary bibliographic entries with full verified references matching Zheng [8]--[14] (Liu and Li, Kim, Li--Shi--Kim, Li and Shi, Abdukhalikov--Ho--Ling--Verma, Araya--Harada--Ishizuka--Tanaka, Ishizuka and Kamio).
- Expanded `verify_lcp_lcd_bounds.py` with `rho(j)=0` for `j<=0`, exhaustive `k=6..27` interval coverage and LCP checks, Zheng Theorem 3 formula for `d_LCP`, and a `k=6..14` explicit direct-sum gate (230 pairs).
- Separated $(k=9,r=5,n=480)$ from the $2^r-1>\binom{k+1}{2}$ regime in Open Questions (1), updated Abstract conditions ($k\ge 6$, $s\ge 1$, $2^r-1\le U_{\mathrm{single}}(k)$), added $n\ge k$ to eq. (2), and updated release metadata.

## 1.0.0 (2026-12-28)
- Initial release establishing the odd-clique zero-waste LCD family $E_t = K_{2t+1}$, quadratic constructive tightness horizon $U_{\mathrm{single}}(k) = k^2/8 + O(k)$ matching Zheng's Corollary 1 upper bound, binary-support triangular refinement for $d_{\mathrm{LCP}} = d_{\mathrm{lin}} = B - \tau(\ell)$ on $[0, U_{\mathrm{single}}(k)]$, resolution of $(k=9, r=4, n=496)$ and all six remaining $r=5$ cells with $k \ge 10$, and the Corollary 1 sharpness boundary on $S_{2t}\setminus C_{2t+1}$ ($t \in \{2,3,4\}$ exact, $t \ge 5$ strict failure).
- Includes pure-Python verifier, float-free ISO C99 verifier, and pure-`Init` Lean 4.35.0 source formalization.
