# Sharp Minimum Order $n = 7$ for $\Sigma^{\mathrm{stg}}_{\mathrm{CAF}}(n)$ Separation

## Theorem Summary
The exact minimum number of arguments $n$ for which compact stage argumentation signatures escape compact stable (and preferred) realizability is **$n = 7$**:
1. **Collapse for $1 \le n \le 6$:** $\Sigma^{\mathrm{stg}}_{\mathrm{CAF}}(n) = \Sigma^{\mathrm{stb}}_{\mathrm{CAF}}(n)$ for every $n \in \{1, 2, 3, 4, 5, 6\}$.
2. **Separation at $n = 7$:** $\Sigma^{\mathrm{stg}}_{\mathrm{CAF}}(7) \not\subseteq \Sigma^{\mathrm{stb}}_{\mathrm{CAF}}(7)$ and $\Sigma^{\mathrm{stg}}_{\mathrm{CAF}}(7) \not\subseteq \Sigma^{\mathrm{prf}}_{\mathrm{CAF}}(7)$. (Any semi-stable corollary $\Sigma^{\mathrm{stg}}_{\mathrm{CAF}}(7) \not\subseteq \Sigma^{\mathrm{sem}}_{\mathrm{CAF}}(7)$ follows strictly downstream via the external bundle `ETHOS_LEX_COMPACT_AF_N7_N9` showing $\Sigma^{\mathrm{sem}}_{\mathrm{CAF}}(7) = \Sigma^{\mathrm{stb}}_{\mathrm{CAF}}(7)$, and is not proved standalone here.)

This resolves open question `C4(c)` of `ETHOS_LEX_COMPACT_AF_N7_N9` negatively and tightens Baumann, Dvorak, Linsbichler, Spanring, Strass & Woltran (AIJ 2016, Example 9 at $n = 9$ for `stg` vs. `stb` only) and `F_stg8` ($n = 8$) down to the exact sharp minimum $n = 7$. All archive files are verified by `SHA256SUMS`, and `verify_compact_af_stg7.py` uses explicit runtime checks (zero `assert` statements, deterministic under `-I -B -O`).

## Why $n \le 6$ Collapses
For any `stg`-compact AF $F$ on $n$ arguments:
- If $\mathrm{stb}(F) \neq \emptyset$, Lean theorem `stg_eq_stb_of_nonempty` yields $\mathrm{stg}(F) = \mathrm{stb}(F) \in \Sigma^{\mathrm{stb}}_{\mathrm{CAF}}(n)$.
- Since $\mathrm{stg}(F)$ is always an antichain (`stg_antichain`), consider the canonical symmetric co-occurrence graph $\mathrm{Sym}(S)$ where $u \leftrightarrow v$ iff $\{u,v\}$ co-occurs in no $E \in S$. If $\mathrm{MIS}(\mathrm{Sym}(S)) \subseteq S$, then $\mathrm{stb}(\mathrm{Sym}(S)) = S \in \Sigma^{\mathrm{stb}}_{\mathrm{CAF}}(n)$.
- For $n = 1..4$, exhaustive evaluation of all $4,165$ loopless AFs confirms $\Sigma^{\mathrm{stg}}_{\mathrm{CAF}}(n) = \Sigma^{\mathrm{stb}}_{\mathrm{CAF}}(n)$.
- For $n = 5$, LRAT proof `n5_non_sym_stg.lrat.xz` proves UNSAT for `stb(F) = empty ∧ stg(F) compact ∧ exists T in MIS(Sym(stg(F))) \ stg(F)`.
- For $n = 6$, LRAT proof `n6_non_sym_stg_orb.lrat.xz` proves that every `stb(F) = empty ∧ stg(F) compact ∧ exists T in MIS(Sym(stg(F))) \ stg(F)` lies in the 120-permutation orbit of `{7, 26, 41}` (`{{0,1,2}, {1,3,4}, {0,3,5}}`), and every member of that orbit is `stb`-realized by relabeling `G6_orb = [0, 0, 56, 0, 37, 22]` (Lean `g6Orb_stb_eq`).

## Explicit $n = 7$ Witness `F_stg7_b` (10 edges) & 2-Blocker Obstruction
`F_stg7_b` has `att_out = [10, 20, 1, 64, 40, 16, 1]` (`0->{1,3}`, `1->{2,4}`, `2->{0}`, `3->{6}`, `4->{3,5}`, `5->{4}`, `6->{0}`):
- `stb(F_stg7_b) = ()`, `sem(F_stg7_b) = prf(F_stg7_b) = ({5})`,
- `stg(F_stg7_b) = {17={0,4}, 33={0,5}, 42={1,3,5}, 44={2,3,5}, 84={2,4,6}, 98={1,5,6}}` (compact!).

Consider `T = {2, 5, 6}` (bitmask `100`, not in `stg`):
1. Pairs `{2,5} subseteq {2,3,5}`, `{2,6} subseteq {2,4,6}`, `{5,6} subseteq {1,5,6}` all co-occur in `stg`, so `T` is conflict-free in ANY AF `G` realizing `S7b` under `stb`.
2. Forced range cover on `{0, 1, 3, 4}`:
   - `w = 0`: `{2,4,6} in stg` must attack `0`; `{0,4} in stg` forbids `4->0`, hence **`2->0` or `6->0`** (a genuine **2-blocker** `{2,6} subseteq T`, which explains why naive 1-blocker search was UNSAT at $n=7$!).
   - `w = 1`: `{2,3,5} in stg` attacks `1`; `{1,3,5} in stg` forbids `3->1` and `5->1`, forcing `2->1`.
   - `w = 3`: `{1,5,6} in stg` attacks `3`; `{1,3,5} in stg` forbids `1->3` and `5->3`, forcing `6->3`.
   - `w = 4`: `{0,5} in stg` attacks `4`; `{0,4} in stg` forbids `0->4`, forcing `5->4`.
Thus `T = {2, 5, 6}` has full range in `G` and is stable, contradicting `T notin S7b` (Lean theorem `s7b_impossible_stb_for_any_af`).
Moreover, `s7b_prf.lrat.xz` (and `s7a_prf.lrat.xz` for secondary 11-edge witness `F_stg7_a`) gives full LRAT RUP UNSAT proofs that neither `S7b` nor `S7a` is `prf`-realizable on 7 arguments.
