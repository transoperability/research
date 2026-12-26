# REPORT — Conjecture 4.32 of `arXiv:2611.08375v1` ($\rc(\NM_{2k}, \MP_\ell)$)

## 1. Origin & Primary Source
- Kucheriya, Petr, Yan, *New results on cyclic and ordered Ramsey numbers*, `arXiv:2611.08375v1` (Nov 2026), Table 1 & §5.3 (`Prop. 5.7` / `prop:lower`), §6.
- Bašić et al. Conjecture 4.32: $\rc(\NM_{2k}, \MP_\ell) = k\ell - k + 1 - (\ell - 2)\mathbbm{1}\{2 \mid k\}$ for $k \ge 1, \ell \ge 3$. `arXiv:2611.08375v1` proved only the lower bound (`Status: LB`).

## 2. Main Results (Full Upper-Bound Proofs for Two Infinite Families)
1. **All $\ell \ge 3$ at $k = 2$: $\rc(\NM_4, \MP_\ell) = \ell + 1$.**
   On $N = \ell + 1 \ge 4$ vertices, any two vertex-disjoint boundary edges $\{i, i+1\}$ and $\{j, j+1\}$ are non-crossing and hence form a red $\NM_4$. Avoiding red $\NM_4$ forces all red boundary edges to pairwise share a vertex; on $C_N$, they are contained in the two edges incident to a single vertex $v$. Deleting $v$ leaves $N - 1 = \ell$ vertices whose $\ell - 1$ consecutive edges are all blue, forming a blue cyclic $\MP_\ell$.
2. **All $k \ge 1$ at $\ell = 3$: $\rc(\NM_{2k}, \MP_3) = 2k + (k \bmod 2)$.**
   Avoiding blue $\MP_3$ forces $\Delta(B) \le 1$, so $e(B) \le \lfloor N/2 \rfloor$, while avoiding red $\NM_{2k}$ forces $e(R) \le (k-1)N$ (`Prop. 5.2`).
   - For odd $k$ ($N = 2k + 1$): $(k-1)(2k+1) + k < \binom{2k+1}{2}$ (`nm2k_mp3_odd_edge_gap`).
   - For even $k = 2m$ ($N = 2k$): equality $(k-1)(2k) + k = \binom{2k}{2}$ forces $e(R) = (k-1)N$ with $k-1$ red edges in each $E_i', F_i'$, yielding $(2k-2)k(k+1) \equiv (k-1)k(k+1) + (k-1)k/2 \pmod k$, impossible since $k \nmid (k-1)k/2$ (`nm2k_mp3_even_parity_obstruction`).
3. **Verification:**
   - Lean 4.35.0 (`Init`-only, `-DwarningAsError=true`, `0 sorry`, `[propext, Quot.sound]`): `CyclicRamseyNmMp.lean`.
   - Pure stdlib Python (`env -i PATH=/usr/bin:/bin /usr/bin/python3 -I -B -O`, `0` floats, `0` asserts): `verify_cyclic_ramsey_nm_mp_20261203.py` (`checks=182 fails=0`).
