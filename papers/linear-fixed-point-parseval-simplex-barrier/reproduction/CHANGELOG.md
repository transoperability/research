# Changelog

## Version 1.0.3 (December 2026)
Changes following post-release review of Version 1.0.2 (`doi:10.5281/zenodo.25552863`):
- **Proposition 2.4 & Remark 2.5 (Sharpness Correction)**: Removed the false claim that disjoint copies of the $[3,2,2]$ even-weight code achieve equality $n = 3r$ within $d \ge 3$; proved explicitly that $n = 3r$ is achievable at $d = 2$ but impossible for any $[n,k,\ge 3]$ code in $\mathcal{L}_3$ with $r \ge 2$ (and clarified that $n \le 3r$ holds for all $[n,k]$ binary linear codes in $\mathcal{L}_3$, without needing $d \ge 3$).
- **Proposition 2.4(iii) (All-$r \ge 12$ Crossover Proof)**: Replaced the informal boundary check with a complete discrete proof that $n_0(r) \ge 3r + 1$ for every integer $r \ge 9$, using the elementary quadratic factorization $r^2 - 11r - 12 = (r-12)(r+1) \ge 0$ for all $r \ge 12$ and exact finite verification for $r \in \{9, 10, 11\}$.
- **Section 1.2 & Bibliography (LRC Prior-Work Contrast)**: Added a dedicated subsection contrasting $\mathcal{L}_3$ with binary locally recoverable codes (LRCs) of locality $r_{\mathrm{loc}} = 2$ (Gopalan et al., 2012; Tamo and Barg, 2014; Prakash, Lalitha, and Vijay Kumar, 2014), highlighting the $d = 2$ vs. $d \ge 3$ separation and the relation to all-symbol locality.
- **Exposition, Figure 1 & Packaging**: Added a short proof of Remark 2.6 ($n_0(r) < 3r$ for $r \in \{3,4\}$), clarified the $[7,3,4]$ vs. $[7,3,3]$ uniqueness distinction in Theorem 3.1, introduced explicit column-label notation in Section 3.1, replotted the dashed Parseval--Simplex curve in Figure 1 so it accurately reflects Table 1 across $r = 3,4,5,6$, explicitly excluded the zero codeword in Remark 4.2, and unified the integrity manifest filename to `SHA256SUMS.txt`.

## Version 1.0.2 (December 2026)
Changes following post-release review of Versions 1.0.0 and 1.0.1:
- **Introduction**: Fixed the quoted half-rate obstruction from $\dim(C) \le \lfloor n/2 \rfloor - 1$ to $\dim(C) \le \lceil n/2 \rceil - 1$, i.e. $\dim(C) < n/2$ (matching the Fano $[7,3,4]$ sharpness case).
- **Abstract, Theorem 3.1, Table 2**: Distinguished exact counts of distinct binary linear codes in $\mathcal{L}_3$ at $r = 4$ ($15/16$, $165/175$, $30/1{,}605$) from systematic-matrix counts ($10/11$, $52/55$, $4/165$ for $H = [I_4 \mid M]$ with unordered columns of $M$), verified by exact RREF enumeration in `verification/verify_parseval_simplex.py`.
- **Section 2 (Proposition 2.4), Abstract, Figure 1, Table 1, Discussion, Open Question 5.2**: Added the elementary linear support-covering bound $n \le wr$ ($r \ge \lceil n/3 \rceil$, $k \le \lfloor 2n/3 \rfloor$ for $\mathcal{L}_3$), proved its exact crossover with the Parseval--Simplex barrier at $(r,n) = (9,28)$, updated Figure 1 and Table 1 to display both barriers, and replaced Open Question 5.2 with the linear redundancy constant question for $\mathcal{L}_w$.
- **Domain & Verification**: Stated the domain $n \ge 11$ for $\log_2(n(n-10)+1)$ explicitly, updated citation metadata, and added `--negative` falsification probing (exit code `2`) to the pure-integer verifier.

## Version 1.0.1 (17 December 2026)
- Clarified the $k \ge 1$ hypothesis (noting the trivial zero code $[4,0] \in \mathcal{L}_3$) and added explicit $[4,0]$ verification.

## Version 1.0.0 (December 2026)
- Initial release (`doi:10.5281/zenodo.25310847`).
