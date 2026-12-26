# V05 (Buchstaber–Spodarev Fullerene Character): Proofs, Canonical Linking & Boundaries

## 1. Universal Degree-4 Algebraic Laws (`BuchstaberV05FullereneAlgebra.lean`)

1. **`ord55 = 2 * e55` (Ordered vs Unordered Edge Counting):**
   - `countOrd55_18` counts ordered adjacent vertex pairs `(u, v)` with `deg(u) = 5` and `deg(v) = 5`. Because every undirected `(5,5)` edge `{u, v}` contributes BOTH `(u, v)` and `(v, u)`, we have **`ord55 = 2 * e55`** identically (hence `ord56 = ord65 = 60 - 2*e55` and `ord66 = 6*F - 72 - ord56`).
   - Substituting into `tr(ADAD) = 25*ord55 + 30*ord56 + 30*ord65 + 36*ord66` gives **`tr(ADAD) = ord55 + 120*F5 + 216*F6 = 2*e55 + 216*F - 1152`** for all `F5 = 12, F6 = F - 12` (`tr_adad_pentagon_law`, proved in `Init` for all `Int`).
2. **`tr(A^4) = 90*F - 300` & Universal `(q, p)` Non-Cospectrality (`fullerene_trA4_formula`, `fullerene_deg4_e55_obstruction`):**
   - Verified across all `226/226` canonical classical fullerene duals `C20..C44` (`trA4_trADAD_univ=226/226`).
   - Whenever two `(5,6)`-graphs share `F5, F6, tr(A^4), tr(A^3 D), tr(A^2 D^2), tr(D^4)`, their degree-4 trace difference satisfies `Δtr((qA+pD)^4) = 4 q^2 p^2 (e55_1 - e55_2)`, which is nonzero for **ALL** `q ≠ 0, p ≠ 0` whenever `e55_1 ≠ e55_2`.

## 2. Canonical 1:1 Lean–Python Graph Binding (`C32`, `F = 18`, `48` Edges)

`verify_v05_fullerene_algebra.py` parses `c32G2Adj`, `c32G3Adj`, `c32G4Adj` directly from `BuchstaberV05FullereneAlgebra.lean`, confirms exact vertex-wise adjacency agreement against the enumerated `C32` isomers (`idx = 2, 3, 4` among `6` canonical isomers), and checks exact canonical-label equality with SHA-256 12-hex prefixes (`lean_c32_tie`):
- **`c32G2Adj` (iso 2):** `canon_sha12 = a008e7174603` (`e55 = 18`)
- **`c32G3Adj` (iso 3):** `canon_sha12 = d948e2292d6d` (`e55 = 18`)
- **`c32G4Adj` (iso 4):** `canon_sha12 = 06128f2290c7` (`e55 = 18`)

## 3. Explicit Derivation of the Lean `K = 22` Taylor Tail Bound

For `M = q*A + p*D` on an `F = 18`-vertex `(5,6)`-graph (`q, p ≥ 0`) scaled by denominator `d > 0`, every row sum of `M / d` is bounded by `B / d` where `B = 6*(q + p)`. Hence `|tr((M/d)^k)| ≤ 18 * (B/d)^k` for all `k ≥ 1`, so for two such graphs `G2, G3` and truncation order `K = 22` satisfying `(K + 2)*d > B`:
- `|tail_22(G2) - tail_22(G3)| ≤ sum_{k=23}^∞ 36 * (B/d)^k / k! ≤ (36 * (B/d)^23 / 23!) * 1 / (1 - B / (24*d)) = 36 * 24 * B^23 / (23! * d^22 * (24*d - B))`.
- Multiplying both sides of `|S_22(G2) - S_22(G3)| > tail_bound` by the positive integer `22! * d^22 * 23 * (24*d - B)` gives the exact integer inequality kernel-checked in `c32_g2_g3_deg5_traces_agree_and_sign_flip_at_fixed_beta_3_4`:
  `|S_scaled(G2) - S_scaled(G3)| * 23 * (24*d - B) > 36 * 24 * B^23`,
  instantiated at `(q, p, d) = (1, 6, 8)` (`B = 42`, `24*8 - 42 = 150`) and `(q, p, d) = (1, 3, 4)` (`B = 24`, `24*4 - 24 = 72`), forcing `∃ α* ∈ (1/8, 1/4)` with `ch_{α*, 3/4}(G2) = ch_{α*, 3/4}(G3)`.

## 4. Exact Scope of "`C32` Minimal" vs `C20..C30` and Prior Art

- **Pre-`C32` exclusion scope (`k ≤ 26`, `n ≤ 30`):** Orders `C20..C26` admit at most `1` isomer (`1, 0, 1, 1`). Orders `C28` (`2` isomers, `e55 ∈ {18, 20}`) and `C30` (`3` isomers, `e55 ∈ {17, 18, 20}`) have strictly distinct `e55` and `0` mixed-sign monomial coefficients across all trace polynomials `ΔT_k(α, β)` for `k = 1..26` (`c28_c30_mixed_k26=0`), proving strict non-collision of the `k ≤ 26` polynomial truncation and guaranteeing `ΔT_4(α, β) ≠ 0`. No universal all-`k → ∞` sign dominance claim over the entire `(0, 1)^2` square is claimed for `C28, C30` beyond `k ≤ 26` (`n ≤ 30`).
- **Within this `(k ≤ 26, n ≤ 30)` exclusion frontier + first `(F, e55)` degeneracy mechanism:** `C32` (`F = 18`) is the exact minimal order admitting unequal-weight scalar character collisions (`ch_{α,β}` on `(G2, G3)` and `(G3, G4)`), smaller than `ALCHEMICA` (`C44`) and Dorofeev's `C34` unequal-weight example cited in the `V05` author correspondence (Dorofeev's forthcoming *J. Math. Sci.* paper is credited via that correspondence; full text not held on disk).
- **All-ratio cospectrality closure (`n ≤ 44`, unconditional):** `gcd_{k=1..14} ΔT_k(t) = 1` (modulo `t^r`) for every pair in `C20..C44` except `C44 (T1, T2)` (`t - 1`), completely closing all complex unequal ratios `α/β ∈ ℂ \ {0, 1}` through `n = 44`.
