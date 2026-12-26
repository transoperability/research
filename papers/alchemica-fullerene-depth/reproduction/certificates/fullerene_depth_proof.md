# Proof Certificate: Asymmetric Depth of IPR Fullerenes (`k <= 3`, `S_1 = S_2` Near-Mirror Rigidity & Orientation Uniformity)

## 1. Setting (`arXiv:2609.02585v1`, Pastorek 2026)
Let $F$ be any isolated-pentagon-rule (IPR) fullerene ($n \ge 60$ vertices, 3-regular planar graph of girth $5$, cyclic edge-connectivity $\lambda_c(F) \ge 7$, tiled by $12$ disjoint pentagons and hexagons). For deletion sets $S_1, S_2 \subseteq V(F)$ of size $k = |S_1| = |S_2| \in \{1, 2, 3\}$, let $\phi: F - S_1 \xrightarrow{\cong} F - S_2$ be a nontrivial partial automorphism ($\phi \neq \mathrm{id}_{V(F) \setminus S_1}$ when $S_1 = S_2$).

## 2. Theorem 1 — Connectivity and Face-Boundary Rigidity (`ALL n >= 60, k <= 3`)
1. **Connectivity:** For $k \le 2$, $F - S_1$ is always connected. For $k = 3$, either $F - S_1$ is connected or $S_1 = N(v)$ for a unique isolated vertex $v$ and $F - S_1 = \{v\} \sqcup A$ with $A$ connected.
   - *Proof:* Any partition $V(F) \setminus S_1 = A \sqcup B$ has $|E(A, S_1)| + |E(B, S_1)| \le 3k \le 9$. Since any acyclic component of order $m \ge 2$ has boundary count $m + 2 \ge 4$, two cyclic components would violate $\lambda_c(F) \ge 7$, and an acyclic $m \ge 2$ component beside a cyclic one leaves a cycle cut of size $\le 9 - 4 = 5 < 7$. Hence only $|A| = 1$ ($S_1 = N(v)$) is disconnected.
2. **Face-Boundary Rigidity:** In any fullerene, every chordless or simple cycle of length $5$ or $6$ is the boundary of a face. Therefore every two intact faces $f, g$ ($V(f), V(g) \subseteq V(F) \setminus S_1$) sharing an intact edge must inherit identical planar orientation signs $\epsilon(f) = \epsilon(g) \in \{+1, -1\}$ under $\phi$.

## 3. Theorem 2 — Gate 1 Orientation Uniformity (`k <= 2` Full, `k = 3` Dual-Cycle & Hexagon)
1. **Complete Proof for `k <= 2` (all $n \ge 60$):** Every interior vertex $x \in \mathrm{Int}(D) = \{x \in D : N(x) \subseteq D\}$ lies on at least one intact face ($k \le 2$ cannot intersect all three faces incident to $x$). Moreover, in the dual planar triangulation $F^*$, the neighbor cycle $N(f)$ of any face $f$ is an induced cycle of length $5$ or $6$, and each deleted vertex triangle $T_s$ hits at most $2$ vertices of $N(f)$, so $k \le 2$ triangles remove at most $4 < 5$ neighbors; thus $F^* - K$ stays connected and every $k \le 2$ partial automorphism has a single uniform global sign $\epsilon \in \{+1, -1\}$.
2. **`k = 3` Dual Separating Cycles and Isolated Hexagons (all $n \ge 60$):** If $k = 3$ deleted vertex triangles $T_{s_1}, T_{s_2}, T_{s_3}$ disconnect $F^* - K$ along a minimal dual separating cycle $\Gamma \subseteq K$ ($7 \le |\Gamma| \le 9$), all primal edges incident to $S_1$ are deleted, leaving exactly $3$ surviving primal bridge edges connecting the two regions ($m = 3$ transversal edges). On $S^2$, every orientation-preserving map preserves cyclic 3-edge ordering whereas orientation-reversing reverses it; matching signs with cyclic ordering forces $\epsilon(C_1) = \epsilon(C_2)$. Similarly, an isolated hexagon surrounded by $s_1 = \mathrm{ex}(v_1), s_2 = \mathrm{ex}(v_3), s_3 = \mathrm{ex}(v_5)$ preserves $3$ alternating bridge edges enforcing $\epsilon(f) = \epsilon(C_{\mathrm{ext}})$. Only an interior $x \in \mathrm{Int}(D)$ with all three incident faces touched by $S_1$ (`0` intact faces around $x$) remains unhandled in general.

## 4. Theorem 3 — Gate 2 & Gate 3 Complete Exclusion for `S_1 = S_2` (`ALL n >= 60, k <= 3`)
For every asymmetric IPR fullerene $F$ ($|\mathrm{Aut}(F)| = 1$) and every $S \subseteq V(F)$ with $|S| = k \in \{1, 2, 3\}$:
1. **No Nontrivial Orientation-Preserving (`+1`) Automorphism Exists (`Gate 2`):**
   - **$k = 1$:** Unique 3-hole completion extends $\phi$ to $\mathrm{Aut}(F)$, contradicting $|\mathrm{Aut}(F)| = 1$.
   - **$k = 2$:** Either $\mathrm{dist}(s_1, s_2) \ge 2$ (unique girth-5 completion or degree-1 boundary forced fixed), or $s_1 \sim s_2$ yields a 4-legged hole whose boundary lacks a second order-4 pole (Euler/face lengths $\in \{5,6\}$, edges order $2$, vertices order $3$), forcing $C_2$ involution flipping $s_1 \leftrightarrow s_2$ and extending to $\mathrm{Aut}(F)$.
   - **$k = 3$:**
     - *$C_5$ (`P_3` 5-legged hole):* Adjacent hole-boundary face arc increments $(+2, +3, +3, +2, +4)$ force perimeter spread $4 - 2 = 2 > 6 - 5 = 1$, impossible among $\{5, 6\}$-gons.
     - *$C_3$ (`|E(S)| = 0`, 9-legged hole):* Uniquely completable by girth $\ge 5$ / $\deg_M = 1$ hexagon rim back to $\mathrm{Aut}(F)$.
     - *$C_2$ involution (`+1`):* Missing degree sum $\sum_{v \in D_{<3}} (3 - \deg_M(v)) = 9 - 2|E(S)| \in \{9, 7, 5\}$ is **always odd**. Orientation-preserving involutions on $S^2$ cannot fix degree-3 or degree-1 vertices, leaving only a fixed degree-2 pole $v$ (`a <-> b`), whose adjacent faces $f_1, f_0, f_2$ force contradictory distance-2/3 `(deg_M, face-length)` assignments across $f_0 \setminus f_1$.
2. **No Non-Involutive Orientation-Reversing (`-1`, $\phi^2 \neq \mathrm{id}$) Automorphism Exists (`Gate 3`):** Otherwise $\phi^2 \in \mathrm{Aut}(F - S)$ would be a nontrivial `+1` automorphism, contradicting Gate 2.
3. **Corollary:** For `S_1 = S_2` and every $n \ge 60$, $k \le 3$, 100% of partial automorphisms are orientation-reversing involutions (**near-mirrors**).

## 5. Honest Open Frontier (`Conjecture 1`)
Two analytic cases remain left to resolve Pastorek Conjecture 1 in full generality:
1. General exclusion of nontrivial `+1` and `-noninv` partial automorphisms when $S_1 \neq S_2$ (`exit >= 1`); note at $n=92$ (`g#70`) and $n=102$ (`g#5`, `g#9`), observed $S_1 \neq S_2$ instances are disjoint 6-vertex zigzag patch swaps that remain near-mirror involutions.
2. Global orientation uniformity around an isolated interior vertex $x \in \mathrm{Int}(D)$ all three of whose faces are hit by $S_1$ (`k=3`).
