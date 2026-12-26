# Proof Certificate: Universal $2 \mid n$ Parity and Type-I $4 \mid n$ Obstruction for Isonemal Prefabrics That Fall Apart

## 1. Universal Odd-Order Impossibility ($2 \mid n$)
Let $M \in \{0,1\}^{n \times n}$ be a periodic prefabric on $\mathbb{Z}_n \times \mathbb{Z}_n$ with strand dominance digraph $D(M)$ on $W \sqcup R$ ($n$ warps, $n$ wefts; directed arc $r \to c$ when $M[r,c]=0$, $c \to r$ when $M[r,c]=1$).

1. By definition, $M$ **falls apart** iff $D(M)$ is not strongly connected, partitioning the $2n$ strands into proper non-empty reachability components such that some cut $(C_1, C_2)$ has zero return arcs $C_2 \to C_1$ (a proper subset of strands lifts completely off the complement).
2. Because $\operatorname{Aut}^{\pm}(M)$ acts **transitively** on all $2n$ strands and preserves the cut property up to reversal $\tau$, any automorphism mapping a strand of $C_1$ into $C_2$ swaps the component partition as a system of imprimitivity of two equal-size blocks $|C_1| = |C_2| = n$, and restricts inside warps (or via an injective component-swapping permutation $f: \operatorname{Fin} n \to \operatorname{Fin} n$ with $\operatorname{inC1}(f(r)) = \neg\operatorname{inC1}(r)$) to equal-cardinality halves.
3. **Lean 4.35.0 Formalization (`transitive_two_scc_forces_even_n`):** Proved unconditionally for all $n \in \mathbb{N}$ that the existence of such an injective block-swapping map forces $n \bmod 2 = 0$. Consequently every odd order ($n = 21, 23, 25, \dots$) admits **`0`** falling-apart isonemal prefabrics.

## 2. Type-I Diagonal-Mirror Obstruction for $n \equiv 2 \pmod 4$
In Thomas (`arXiv:1006.5653`), Type-I even-genus alternating designs enforce checkerboard separations $M[2i, 2j+1] = 0$ and $M[2i+1, 2j] = 1$. Suppose $n = 4q + 2$ and $M$ admits the diagonal unit shift $T(1,1,\tau=\mathrm{true}): M(r+1, c+1) = \neg M(r, c)$ together with a Type-I-preserving warp/weft reflection $M_1(a,b,\tau): M(c+a, r+b) = M(r, c) \oplus \tau$.

1. Applying $T(1,1,\mathrm{true})$ twice gives diagonal 2-shift invariance $M(r+2k, c+2k) = M(r,c)$ for all $k \in \mathbb{Z}$.
2. If $a \not\equiv b \pmod 2$, evaluating $M_1^2$ at $(0,1)$ preserves checkerboard parity parity and yields $M(a+b, 1+a+b) = 1 \neq 0 = M(0,1)$, impossible.
3. If $a \equiv b \equiv 1 \pmod 2$, composing with $T(1,1,\mathrm{true})$ shifts $(a,b)$ to $(a+1, b+1)$ (both even) and negates $\tau$ to $\mathrm{true}$.
4. With $a, b$ even and $\tau = \mathrm{true}$, choosing $c_0 = \frac{b-a}{2}$ (if even) or $c_0 = \frac{b-a}{2} + (2q+1)$ (if odd) makes $c_0 + a$ even; translating $(c_0+a, b)$ by $-2 \cdot \frac{c_0+a}{2}$ modulo $n = 4q+2$ returns $(0, c_0)$, forcing $M(0, c_0) = \neg M(0, c_0)$, contradiction.
5. **Lean 4.35.0 Formalization (`type1_mod4_eq_2_impossible`):** Formally checked in pure `Init` (`[propext, Quot.sound]`, zero `sorryAx`). Exhaustive 2-generator $D_4 \ltimes \mathbb{Z}_n^2 \times \mathbb{Z}_2$ search additionally checks all remaining Type-I/II pairs at $n = 6, 10, 14, 18, 22$, finding `0` solutions.

## 3. Exact Orders $n = 4..24$ Classification Summary
Exhaustive union-find + BFS strand-transitivity enumeration (`skip = 0` at every order) yields:
- **Calibration ($n \le 20$):** `n=4: 1+2`, `n=8: 3`, `n=12: 8`, `n=16: 16`, `n=20: 42 + 30 = 72` — exact 1-to-1 match with Thomas (`arXiv:1006.5653` §4: `42`; `arXiv:1109.2254` §5: `30`).
- **Extension ($n = 21..24$):** `n = 21, 23` have `0` (`2 | n`); `n = 22` has `0` (`Type-I` & `Type-II`); `n = 24` yields **`134`** canonical Type-I falling-apart isonemal prefabrics (`6,144` raw matrices of minimal period $24$) and **`0`** Type-II designs (consistent with Thomas 2011 §5 noting order `52` as the next species-37 case above `20`).
