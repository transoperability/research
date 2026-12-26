# Mapping v1: `arXiv:2611.08101v1` <-> `XOR_BN_ODD_FROBENIUS`

STATUS: COMPLETE

- **Source:** Fok, Wong, and Ching (`2026`, `arXiv:2611.08101v1`, `Definition 3.5` and `Section 6`), directed $k$-$k$-XOR Boolean networks (`k`-in, `k`-out, `1`-node controllability iff $\mathrm{rank}_{\mathbb{F}_2}[b, Ab, \dots, A^{n-1}b] = n$ for some canonical basis vector $b = e_j$).
- **Theorem & Script Correspondence:**
  - `verify_1_thm_a` -> **Theorem A:** checks `sh = [1, 0, r] + [2j] + [r+2j]` across all odd $k \in \{3, 5, 7, 9, 11, 13\}$ and $n = 4t \in [\max(4, 2k-2)..64]$ (`81/81`).
  - `verify_2_thm_b` -> **Theorem B:** checks minimal cyclotomic divisor periods of $x^{2s}+x+1$ dividing $x^r-1$ (`s=1 -> [3], s=2 -> [15], s=r-1 -> [7], s=8 -> [85]`) and rank `n` across all `6 | n in [18..150]` + `n = 210` (`13/13`).
  - `verify_3_thm_c_k6` -> **Theorem C (`k = 6`):** verifies `{s=0, s=1}` on all `49/49` dimensions $n = 2r \equiv 2 \pmod 4$, $r \in [5..101]$.
  - `verify_4_no_circ_n7_n15` -> **Non-circulant necessity:** exhausts all $\binom{6}{4} = 15$ (`n=7`) and $\binom{14}{4} = 1,001$ (`n=15`) weight-5 circulants (`0` controllable).
  - `verify_5_matching_splits` -> **Odd-`n` 1-matching splits:** checks exact $k$-$k$ row/col weights and $\mathbb{F}_2$ Krylov rank `n` for `k=5` `4t+1` (`33/33`), `k=5` `4t+3` (`24/24`), and `k=7` `4t+1` (`12/12`).
- Remaining universal odd-`n` matching-split determinant proof (`n -> infinity`) and general `4 | k, n == 2 (mod 4)` are isolated in claim `C3` (`OPEN`).
