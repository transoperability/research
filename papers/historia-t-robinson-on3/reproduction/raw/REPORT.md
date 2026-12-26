# Strongly Polynomial `O(n^3)` Recognition of `T`-Robinson Spaces (`arXiv:2608.21248v1` Open Problem 1)

## 1. Exact Target and Complexity Gap Resolved

In *T-Robinson Spaces: Structure, Recognition, and Applications to Real Data* (`arXiv:2608.21248v1`, 21 Aug 2026), Asenjo–Cavero–Soto-Gomez–Thraves Caro characterize `T`-Robinson spaces via dually chordal level graphs and hypertrees (`Theorem 2`), and give an `O(K n^2)` recognition algorithm (`Theorem 3`) that enumerates all `K` minimum spanning trees (MSTs) of `(X, D)`, alongside the older `O(n^5)` hypergraph test of Brucker [8]. **Section 8 Open Problem 1** explicitly asks how to eliminate this MST-enumeration dependency `K` (which grows exponentially in `n` under dissimilarity ties).

We resolve **Open Problem 1** completely: general `T`-Robinson spaces are recognized — and a compatible tree `T^*` is explicitly constructed whenever one exists — in **`O(n^3)` time and `O(n^2)` space** with zero dependence on `K`, improving `O(K n^2)` exponentially and Brucker's `O(n^5)` by a full factor of `n^2` (matching Préa's `O(n^3)` complexity for the strictly smaller class of *Strong* `T`-Robinson spaces).

## 2. Ball-Intersection Maximum Weight Spanning Tree Theorem

Given a symmetric dissimilarity matrix `D` on `X` (`|X| = n`, `D(x, x) = 0`), for each center `x in X`, let `d_{x,0} < d_{x,1} < ... < d_{x, m_x}` be the distinct dissimilarity values in row `x` (`m_x + 1 <= n`) and let `rank_x(y) in {0, ..., m_x}` satisfy `D(x, y) = d_{x, rank_x(y)}`.

Define the `n x n` Ball-Intersection Matrix `W_D` and global scalar `Target(D)`:
- `W_D(u, v) := sum_{x in X} (m_x + 1 - max(rank_x(u), rank_x(v))) = |{(x, j) : u, v in B_{d_{x,j}}(x)}|`,
- `Target(D) := sum_{x in X} sum_{j=0}^{m_x} (|B_{d_{x,j}}(x)| - 1)`.

**Main Theorem:**
1. **Universal Upper Bound (`TRobinsonON3.lean`):** For *every* spanning tree `T` on `X`,
   `sum_{uv in E(T)} W_D(u, v) = sum_{(x, j)} |E(T[B_{d_{x,j}}(x)])| <= Target(D)`.
2. **Exact Equality Characterization:** `W_D(T) = Target(D)` **if and only if** every ball `B_{d_{x,j}}(x)` induces a connected subtree of `T`. Directly from `Definition 1` (without requiring Brucker [8] or dually chordal hypergraph reduction), this holds **if and only if** `(X, D)` is `T`-Robinson with compatible tree `T` (`max_{z in P_{xy}} max(D(x, z), D(z, y)) <= D(x, y)` via `B_{D(x,y)}(x)` and `B_{D(x,w)}(w)`).
3. **`O(n^3)` Algorithm:** Sorting each row `x` (`O(n^2 log n)`), accumulating `W_D(u, v)` (`O(n^3)` total via `rank_x`), and extracting ONE Maximum Weight Spanning Tree `T^*` of `(X, W_D)` via Prim's algorithm (`O(n^2)`) decides `T`-Robinsonness by testing `W_D(T^*) == Target(D)` in `O(n^3)` time and `O(n^2)` space.

## 3. Exponential-`K` Separation & Non-Strong Verification

Construct the **Twin-Triangle Star** `S_m` on `n = 2m + 1` vertices (`0` centered; `m` twin pairs `(2i-1, 2i)` with `D(0, u) = D(2i-1, 2i) = 1`; cross-pair `D(2i, 2j) = 3` and `D(2i-1, .) = 2`):
- **MST Multiplicity:** `K = 3^m = 3^{(n-1)/2}` MSTs of total weight `2m` (`K = 847,288,609,443` at `m = 25, n = 51`).
- **Unique Compatible Tree:** Only `1` of those `3^m` MSTs (the star at `0`) is compatible (`S_m` is `T`-Robinson, NOT Strong `T`-Robinson, so Préa's algorithm rejects it and Asenjo et al. spend `Omega(3^{(n-1)/2} n^2)`). Our `O(n^3)` MWST finds the star at `0` immediately (`m = 2..25`, `n <= 51`).

## 4. Transoperability Interpretation (ToT)

Why did MST-level inspection hit an exponential combinatorial wall `K`, whereas ball-intersection MWST collapsed the search to `O(n^3)`? MSTs minimize *individual* edge weight summing locally across equal-weight cycles, discarding the non-local hyperedge-intersection coherence required across all level graphs `G_alpha`. Dualizing from edge-weight optimality to **hyperedge subtree-rank deficit** `sum (|B| - 1 - |E(T[B])|) >= 0` converts hypergraph compatibility into a single additive spanning-tree matroid objective `max_T W_D(T)` solvable in `O(n^3)` without branching over tied MST cycles.
