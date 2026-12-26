# Proof Certificate v2: Universal $2 \mid n$ Parity, Type-I $4 \mid n$ Obstruction, and Bounded Orders $n = 4..24$ Classification (`ISONEMAL_FALL_APART`)

*Re-issued (`2026-11-28 11:42 KST`) to align `C2` proof documentation strictly with `claim_ledger.json` scope (`0d12` / `a319`).*

## 1. Universal Odd-Order Impossibility ($2 \mid n$, `C1`)
Let $M \in \{0,1\}^{n \times n}$ be a periodic prefabric on $\mathbb{Z}_n \times \mathbb{Z}_n$ with strand dominance digraph $D(M)$ on $W \sqcup R$ ($n$ warps, $n$ wefts; directed arc $r \to c$ when $M[r,c]=0$, $c \to r$ when $M[r,c]=1$).

1. $M$ **falls apart** iff $D(M)$ is not strongly connected.
2. Under transitive $\operatorname{Aut}^{\pm}(M)$ action on the $2n$ strands, any automorphism carrying a strand of component $C_1$ into $C_2$ enforces equal-size halves $|C_1| = |C_2| = n$, inducing an injective block-swapping permutation $f: \operatorname{Fin} n \to \operatorname{Fin} n$ with $\operatorname{inC1}(f(r)) = \neg\operatorname{inC1}(r)$.
3. **Lean 4.35.0 Formalization (`transitive_two_scc_forces_even_n`):** Proved unconditionally for all $n \in \mathbb{N}$ that such $f$ forces $n \bmod 2 = 0$, ruling out every odd order ($n = 21, 23, \dots$).

## 2. Conditional Type-I Diagonal-Mirror Obstruction for $n \equiv 2 \pmod 4$ (`C1`)
For Type-I checkerboard designs ($M[2i, 2j+1] = 0$, $M[2i+1, 2j] = 1$) of order $n = 4q+2$ admitting both unit diagonal shift $T(1,1,\tau=\mathrm{true})$ and warp/weft reflection $M_1(a,b,\tau)$, composing parity shifts at $(c_0+a, b)$ returns $(0, c_0)$ with negated entry $M(0,c_0) = \neg M(0,c_0)$, contradiction (`type1_mod4_eq_2_impossible` in `IsonemalFallApartParity.lean`, zero `sorryAx`).

## 3. Scope-Aligned Verification Architecture for Orders $n = 4..24$ (`C2`)
For `C2` (bounded to 2-generator transitive subgroups of $D_4 \ltimes \mathbb{Z}_n^2 \times \mathbb{Z}_2$ with Type-I/Type-II alternating cuts across $n = 4..24$), the standalone pure-Python verifier `verification/verify_ars_isonemal_v2.py` cleanly separates two independent checks:
1. **Part 1 — Fresh Exhaustive Re-Enumeration (`n = 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24`):** Regenerates canonical falling-apart counts from scratch with `skip = 0`, matching Thomas (`arXiv:1006.5653`, `1109.2254`) at $n \le 20$ (`1+2, 3, 8, 16, 42+30`), confirming `0` at $n \in \{6,10,14,18,22\}$, and obtaining `134` Type-I (`0` Type-II) canonical designs at $n=24$ (`total = 236`).
2. **Part 2 — Direct Stored-Witness Structural Verification (`witnesses/ars_isonemal_witnesses.json`):** Directly verifies minimal period $n$, Tarjan strongly connected component count `SCC == 2` with component sizes `[n, n]`, full $2n$-strand $\operatorname{Aut}^{\pm}(M)$ transitivity, and canonical distinctness on all `236` stored witness arrays (`ALL_VERIFIED n=4..24 witnesses=236 n20=42+30 n24=134 mod4eq2=0`).
