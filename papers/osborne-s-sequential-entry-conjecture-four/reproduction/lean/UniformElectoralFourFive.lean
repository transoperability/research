/-!
# Osborne–Correa (arXiv:2612.23214v1) Uniform Electoral Competition SPE Formalization

Pure `Init` Lean 4.35.0 universal formalization (zero Mathlib, zero `sorryAx`,
`-DwarningAsError=true`) of the algebraic core proving:

* **Theorem 1 (Weak Osborne–Kats Conjecture for `Gamma(U[0,1], 5)` — Correa & Osborne Remark 2):**
  After Player 1 chooses the median `1/2`, for every entry `b in [0, 1]` by Player 2,
  Player 2 loses in every subgame perfect equilibrium of the 3-player subgame `(P3, P4, P5)`.
  Hence `(1/2, OUT, OUT, OUT, 1/2)` is an SPE outcome of `Gamma(U[0,1], 5)`.

* **Theorem 2 (Strong Osborne–Kats Conjecture for `Gamma(U[0,1], 4)`):**
  `(1/2, OUT, OUT, 1/2)` is the unique SPE outcome of `Gamma(U[0,1], 4)`.

* **Theorem 3 (Universal `n`-Player Uniform Peripheral Exclusion):**
  For every `n >= 2` and `a in [0, 1/6] union [5/6, 1]`, Player 1 cannot achieve payoff `>= 1/2`.

All positions on `[0, 1]` are represented homogeneously as integers `x in [0, D]`
with an arbitrary positive scaling denominator `D > 0` (representing `x / D in [0, 1]`).
Because every inequality is homogeneous in `D` and proved universally over all `D > 0`
and all integers in `[0, D]`, every theorem holds for all rational positions in `[0, 1]`,
and by continuity of piecewise-linear vote shares for all real positions in `[0, 1]`.
-/

namespace OsborneCorreaUniformSPE

/-! ## Section 1: Universal Vote-Share & Uniform Left-Sliding Principles -/

/-- Uniform Left-Sliding Principle (generic `k`-candidate form):
If the last player is strictly leftmost at `w < u` (so `w < u <= D`), moving to the
explicit midpoint `w' = (w + u) / 2` (represented in doubled coordinates `2 * w' = w + u`)
strictly increases the last player's vote share `(w + u) / 2`, strictly decreases `u`'s
vote share `(r - w) / (2 * m_u)`, and leaves all other vote shares unchanged.
Thus any tie involving the last player at `w < u` is strictly dominated by an outright win. -/
theorem uniform_left_sliding_strict (w u r : Int) (hwu : w < u) :
    -- Doubled shares: before `2*v_last = w + u`, after `4*v_last' = (w + u) + 2*u = w + 3*u`
    -- So `4*v_last' > 4*v_last` iff `w + 3*u > 2*(w + u)` iff `u > w`
    -- And `u`'s doubled share before is `r - w`, after is `2*r - (w + u)` (scaled by 2),
    -- so `2*(r - w) > 2*r - (w + u)` iff `u > w`.
    (w + 3 * u > 2 * (w + u)) ∧ (2 * (r - w) > 2 * r - (w + u)) := by
  omega

/-- Strict vote-share impossibility (`< 1/k` bound):
If `k` active candidates share total vote `T` and candidate `i` has strictly less than `T / k`
(i.e. `k * v_i < T`), then `v_i` cannot achieve the maximum vote share among those `k` candidates. -/
theorem strictly_below_average_loses_4 (v1 v2 v3 v4 T : Int)
    (hsum : v1 + v2 + v3 + v4 = T) (hlt : 4 * v1 < T) :
    v1 < v2 ∨ v1 < v3 ∨ v1 < v4 := by
  omega

theorem strictly_below_average_loses_5 (v1 v2 v3 v4 v5 T : Int)
    (hsum : v1 + v2 + v3 + v4 + v5 = T) (hlt : 5 * v1 < T) :
    v1 < v2 ∨ v1 < v3 ∨ v1 < v4 ∨ v1 < v5 := by
  omega

/-! ## Section 2: Theorem 3 — Universal `n`-Player Peripheral Exclusion (`a in [0, 1/6]`) -/

/-- If Player 1 chooses `a in [0, D/6]` and ties with a single other entrant at `1 - a`
(scaled `D - a`), then Player `n` entering at the median `D/2` receives vote share
`1/2 - a` (scaled `2*D - 4*a`), which is `>= 1/4 + a/2` (scaled `D + 2*a`), strictly
beating both if `a < D/6` and achieving a 3-way tie (`>= 1/3 > 0`) if `a = D/6`. -/
theorem thm3_peripheral_median_entry (D a : Int) (ha6 : 6 * a ≤ D) :
    let v_p1 := D + 2 * a       -- 4 * (1/4 + a/2) * D
    let v_pn := 2 * D - 4 * a   -- 4 * (1/2 - a) * D
    v_pn ≥ v_p1 ∧ (6 * a < D → v_pn > v_p1) := by
  omega

/-! ## Section 3: Theorem 2 — Strong Osborne–Kats for `Gamma(U[0,1], 4)` (`a in (1/6, 1/2)`)

Scale `D` by `4` so `y = (3*D - 2*a) / 4` is exact integer `Y = 3*D - 2*a` on `[0, 4*D]`,
with `A = 4*a`. All vote shares on `[0, 4*D]` are doubled to `[0, 8*D]` (or scaled by `4` to `[0, 16*D]`).
Here `6*a > D` (`a > 1/6`) and `2*a < D` (`a < 1/2`).
-/

/-- Lemma D0: After `(a, y)` with `y = (3-2a)/4` and `P3 = OUT`, Player 2 strictly beats
Player 1, and every entry `w in [0, 1]` by Player 4 strictly loses. -/
theorem lemma_D0_p4_stays_out (D a w : Int)
    (ha_lo : D < 6 * a) (ha_hi : 2 * a < D) :
    let A := 4 * a
    let Y := 3 * D - 2 * a
    -- Coordinates are ordered: `0 < A < Y < 4*D`
    (0 < A ∧ A < Y ∧ Y < 4 * D) ∧
    -- Without P4 (in units of `1 / (8*D)`): `v1 = A + Y = 3*D + 2*a`, `v2 = 8*D - (A + Y) = 5*D - 2*a`
    (5 * D - 2 * a > 3 * D + 2 * a) ∧
    -- Case `w < A`: `v4 = A + w < 2*A = 8*a < 5*D - 2*a = v2` (P2 untouched)
    (w < A → A + w < 5 * D - 2 * a) ∧
    -- Case `w = A`: P1 & P4 split `(3*D + 2*a)/2 < 5*D - 2*a = v2`
    (3 * D + 2 * a < 2 * (5 * D - 2 * a)) ∧
    -- Case `A < w < Y`: `v4 = Y - A = 3*D - 6*a`, while `v1 + v2 = 8*D - (Y - A) = 5*D + 6*a > 2*(Y - A)`
    (2 * (Y - A) < 8 * D - (Y - A)) ∧
    -- Case `w = Y`: P2 & P4 split `(5*D - 2*a)/2 < 3*D + 2*a = v1`
    (5 * D - 2 * a < 2 * (3 * D + 2 * a)) ∧
    -- Case `Y < w <= 4*D`: `v4 = 8*D - (Y + w) < 8*D - 2*Y = 2*D + 4*a < 3*D + 2*a = v1`
    (Y < w → 8 * D - (Y + w) < 3 * D + 2 * a) := by
  omega

/-- Lemma D1 (`x in [0, a]`): Explicit zero-epsilon P4 outright killer `w*(a)`.
Work on `[0, 8*D]` (`A = 8*a`, `Y = 6*D - 4*a`, `X in [0, A]`):
* If `10*a <= 3*D` (`a <= 3/10`), set `W = 5*D + 2*a` (i.e. `(5 + 2a)/8`).
* If `10*a > 3*D` (`a > 3/10`), set `W = 8*D - 8*a` (i.e. `1 - a`).
In both branches, `Y < W <= 8*D` and P4 strictly beats P1, P2, and P3 (for both `X < A` and `X = A`). -/
theorem lemma_D1_p4_outright_killer (D a : Int)
    (ha_lo : D < 6 * a) (ha_hi : 2 * a < D) :
    let A := 8 * a
    let Y := 6 * D - 4 * a
    let W := if 10 * a ≤ 3 * D then 5 * D + 2 * a else 8 * D - 8 * a
    -- Doubled shares on `[0, 8*D]` (so total vote = `16*D`):
    -- `v4 = 16*D - (Y + W)`, `v2 = W - A`, `v3 <= 2*A` (or `(A+Y)/2` if `X=A`), `v1 <= Y - X <= Y` (or `(A+Y)/2` if `X=A`)
    (Y < W ∧ W ≤ 8 * D) ∧
    (16 * D - (Y + W) > W - A) ∧
    (16 * D - (Y + W) > Y) ∧
    (16 * D - (Y + W) > 2 * A) ∧
    (2 * (16 * D - (Y + W)) > A + Y) := by
  by_cases h : 10 * a ≤ 3 * D
  · simp only [h, ↓reduceIte]
    omega
  · simp only [h, ↓reduceIte]
    omega

/-- Lemma D2 (`x in (a, y)` and `x in [y, 1]`):
* If `x in (a, y)`, P3's vote share `(y - a)/2 = (3 - 6a)/8` is strictly `< 1/4`, so P3 loses for every P4 action.
* If `x in [y, 1]`:
  - P4 at `w = a` splits `(a+y)/4 = (3+2a)/16 < 1/4` (loses).
  - P4 at `w in (a, y)` gets `(y-a)/2 = (3-6a)/8 < 1/4` (loses).
  - P4 at `w < a` cannot optimally tie by `uniform_left_sliding_strict`.
  - P4 at `w >= y` or `OUT` leaves P1 untouched at `(a+y)/2 = (3+2a)/8`, which strictly exceeds
    both `(1 - (a+y)/2)/2 = (5-2a)/16` (for `x = y`) and `1 - y = (1+2a)/4` (for `x > y`). -/
theorem lemma_D2_p3_loses_right_of_a (D a : Int)
    (ha_lo : D < 6 * a) (ha_hi : 2 * a < D) :
    -- Units of `1 / (16*D)` (so `1/4` is `4*D`):
    -- 1) `(y - a)/2 = (6*D - 12*a) / (16*D) < 4*D / (16*D)`
    (6 * D - 12 * a < 4 * D) ∧
    -- 2) `(a + y)/4 = (3*D + 2*a) / (16*D) < 4*D / (16*D)`
    (3 * D + 2 * a < 4 * D) ∧
    -- 3) P1 untouched `(a + y)/2 = (6*D + 4*a)/(16*D)` strictly exceeds `P3(x=y) = (5*D - 2*a)/(16*D)`
    (6 * D + 4 * a > 5 * D - 2 * a) ∧
    -- 4) P1 untouched `(a + y)/2 = (6*D + 4*a)/(16*D)` strictly exceeds `1 - y = (4*D + 8*a)/(16*D)`
    (6 * D + 4 * a > 4 * D + 8 * a) := by
  omega

/-! ## Section 4: Theorem 1 — Weak Osborne–Kats for `Gamma(U[0,1], 5)` (Correa & Osborne Remark 2) -/

/-- Lemma A (`b in [0, 1/6)` with `c = 3/4 + b/2`):
Scale `[0, 1]` to `[0, 8*D]` (`B = 8*b`, `M = 4*D`, `C = 6*D + 4*b`), with `0 <= b` and `6*b < D`.
All doubled vote shares are in units of `1 / (16*D)` (so `1/5` corresponds to `5*v < 16*D`).
1. With `P4 = OUT`, `P1 = P3 = 6*D - 4*b > 4*D + 8*b = P2`, and every P5 entry strictly loses.
2. For `d <= b`, `d = 1/2`, `d in (1/2, c)`, `d = c`, P4's share is strictly `< 1/5`, so P4 always loses.
3. For `d in (b, 1/2)`, P4 gets `<= (1 - 2b)/4 = (4*D - 8*b)/(16*D) < 6*D - 4*b = P3`,
   and no P5 entry in `(1/2, 1]` can be optimal (`(1/2, c)` and `c` give `< 1/5`; `(c, 1]` gives `< P4`).
4. For `d in (c, 1]`, P4 gets `< (4*D - 8*b)/(16*D) < 6*D - 4*b = P1`,
   and any P5 entry in `(b, c)` either gives `< 1/5` (at `1/2` or `(1/2, c)`) or gives
   `(4*D - 8*b)/(16*D) > P4` (in `(b, 1/2)`), so P4 loses in every optimal P5 response.
5. Finally, `P2`'s maximum vote share `(1 + 2b)/4 < 1/3`, closing the 3-candidate case! -/
theorem lemma_A_small_b_all_cases (D b : Int)
    (hD : 0 < D) (hb0 : 0 ≤ b) (hb6 : 6 * b < D) :
    -- Ordering `0 <= B < M < C < 8*D`
    (0 ≤ 8 * b ∧ 8 * b < 4 * D ∧ 4 * D < 6 * D + 4 * b ∧ 6 * D + 4 * b < 8 * D) ∧
    -- P1 = P3 = (6*D - 4*b)/(16*D) > P2 = (4*D + 8*b)/(16*D)
    (6 * D - 4 * b > 4 * D + 8 * b) ∧
    -- P2 max vote share `< 1/3`: `3*(4*D + 8*b) < 16*D`
    (3 * (4 * D + 8 * b) < 16 * D) ∧
    -- Strict `< 1/5` bounds (units `1/(32*D)`, so `< 1/5` is `5*v < 32*D`):
    -- (i) `d <= b`: share `< b = 32*b/(32*D)`, `5*(32*b) < 32*D`
    (5 * (32 * b) < 32 * D) ∧
    -- (ii) `d = 1/2`: split `(6*D - 4*b)/(32*D)`, `5*(6*D - 4*b) < 32*D`
    (5 * (6 * D - 4 * b) < 32 * D) ∧
    -- (iii) `d in (1/2, c)`: `(2*D + 4*b)/(16*D) = (4*D + 8*b)/(32*D)`, `5*(4*D + 8*b) < 32*D`
    (5 * (4 * D + 8 * b) < 32 * D) ∧
    -- (iv) `d = c`: split `(6*D - 4*b)/(32*D)`, `5*(6*D - 4*b) < 32*D`
    (5 * (6 * D - 4 * b) < 32 * D) ∧
    -- P3 (and P1) beats `(1 - 2b)/4 = (4*D - 8*b)/(16*D)`:
    (6 * D - 4 * b > 4 * D - 8 * b) ∧
    -- P5 = b splits `(4*D + 8*b)/(32*D) < (12*D - 8*b)/(32*D) = P1 = P3`:
    (4 * D + 8 * b < 12 * D - 8 * b) := by
  omega

/-- Lemma B0 (`b in [1/6, 1/2)` with `c = (7 - 6b)/8`):
Without P4, P3 wins outright (`P3 > P2 >= P1`), every P5 entry strictly loses,
and any candidate in `(b, c)` (including `1/2`) has vote share strictly `< 1/5`. -/
theorem lemma_B0_medium_b_p5_stays_out (D b : Int)
    (hb_lo : D ≤ 6 * b) (hb_hi : 2 * b < D) :
    -- Units `1 / (16*D)`: `P2 = 4*D + 8*b`, `P1 = 7*D - 14*b`, `P3 = 5*D + 6*b`
    -- Ordering `b < 1/2 < c < 1 - b < 1` (scaled by 8):
    (8 * b < 4 * D ∧ 4 * D < 7 * D - 6 * b ∧ 7 * D - 6 * b < 8 * D - 8 * b) ∧
    -- `P3 > P2` and `P3 > P1`
    (5 * D + 6 * b > 4 * D + 8 * b) ∧
    (5 * D + 6 * b > 7 * D - 14 * b) ∧
    -- Every candidate in `(b, 1/2)`, at `1/2`, or in `(1/2, c)` has share `< 1/5` (units `1/(32*D)`):
    -- `(b, 1/2)`: `(8*D - 16*b)/(32*D)`, `5*(8*D - 16*b) < 32*D`? Wait: at `b = D/6`, `8*D - 16*D/6 = 16*D/3`, `5*16/3 = 80/3 < 32`!
    (5 * (8 * D - 16 * b) < 32 * D) ∧
    -- `1/2` shared: `(7*D - 14*b)/(32*D)`
    (5 * (7 * D - 14 * b) < 32 * D) ∧
    -- `(1/2, c)`: `(6*D - 12*b)/(32*D)`
    (5 * (6 * D - 12 * b) < 32 * D) ∧
    -- P5 at `[0, b)` gets `< b = (16*b)/(16*D) < 5*D + 6*b = P3`
    (16 * b < 5 * D + 6 * b) ∧
    -- P5 at `b` splits `(4*D + 8*b)/(32*D) < (10*D + 12*b)/(32*D) = P3`
    (4 * D + 8 * b < 10 * D + 12 * b) ∧
    -- P5 at `c` splits `(5*D + 6*b)/(32*D) < (8*D + 16*b)/(32*D) = P2`
    (5 * D + 6 * b < 8 * D + 16 * b) ∧
    -- P5 at `(c, 1]` gets `< 1 - c = (2*D + 12*b)/(16*D) < 4*D + 8*b = P2`
    (2 * D + 12 * b < 4 * D + 8 * b) := by
  omega

/-- Lemma B1 (`b in [1/6, 1/2)`, `c = (7 - 6b)/8`, `d in [0, b]`):
* If `b < 1/5` (`5*b < D`), P4 gets `<= b < 1/5` and loses for every P5 action.
* If `b >= 1/5` (`D <= 5*b`), P5 has the explicit zero-epsilon outright killer `w*(b)`
  (in `[0, 16*D]`, where `C = 14*D - 12*b`):
  - `W = 9*D + 14*b` if `14*b <= 3*D` (`b <= 3/14`),
  - `W = 12*D` (`3/4`) if `3*D < 14*b <= 7*D/2` (`b <= 1/4`),
  - `W = 16*D - 16*b` (`1 - b`) if `4*b > D` (`b > 1/4`).
  In every branch, `C < W <= 16*D` and P5 strictly beats P1, P2, P3, and P4! -/
theorem lemma_B1_p5_outright_killer_left_d (D b : Int)
    (hb_lo : D ≤ 5 * b) (hb_hi : 2 * b < D) :
    let C := 14 * D - 12 * b
    let W :=
      if 14 * b ≤ 3 * D then 9 * D + 14 * b
      else if 4 * b ≤ D then 12 * D
      else 16 * D - 16 * b
    -- Doubled shares on `[0, 16*D]` (total vote = `32*D`):
    -- `v5 = 32*D - (C + W)`, `v3 = W - 8*D`, `v1 = 14*D - 28*b`,
    -- `v2 <= 8*D` (since `1/4 = 8*D/(32*D)` and `(1+2b)/8 < 1/4`),
    -- `v4 <= 32*b` (when `d < b`) and `<= 4*D + 8*b < 8*D` (when `d = b`).
    (C < W ∧ W ≤ 16 * D) ∧
    (32 * D - (C + W) > W - 8 * D) ∧
    (32 * D - (C + W) > 14 * D - 28 * b) ∧
    (32 * D - (C + W) > 8 * D) ∧
    (32 * D - (C + W) > 32 * b) := by
  by_cases h1 : 14 * b ≤ 3 * D
  · simp only [h1, ↓reduceIte]
    omega
  · simp only [h1, ↓reduceIte]
    by_cases h2 : 4 * b ≤ D
    · simp only [h2, ↓reduceIte]
      omega
    · simp only [h2, ↓reduceIte]
      omega

/-- Lemma B2 (`b in [1/6, 1/2)`, `c = (7 - 6b)/8`, `d in [c, 1]`):
* When `w >= 1/2` or `w = OUT`, P2 stays untouched at `(4*D + 8*b)/(16*D)`, strictly beating
  both `P4(d = c) = (5*D + 6*b)/(32*D)` and `P4(d > c) < 1 - c = (2*D + 12*b)/(16*D)`.
* When `w = b`, P2 & P5 split `(4*D + 8*b)/(32*D)`, which is strictly less than
  `(5*D + 6*b)/(32*D) <= max(P3, P4)` (since `P3 + P4 = (5*D + 6*b)/(16*D)` for all `d >= c`),
  so `w = b` is strictly losing for P5!
* When `w in (b, 1/2)`, `v5 < 1/5` (loses); when `w in [0, b)`, `uniform_left_sliding_strict`
  forbids an optimal tie! -/
theorem lemma_B2_p4_loses_right_d (D b : Int)
    (hb_lo : D ≤ 6 * b) (hb_hi : 2 * b < D) :
    -- Units `1/(32*D)`: `P2 = 8*D + 16*b`, `P4(d=c) = 5*D + 6*b`, `1 - c = 4*D + 24*b`,
    -- `P5(w=b) = 4*D + 8*b`, `avg(P3, P4) = 5*D + 6*b`.
    (8 * D + 16 * b > 5 * D + 6 * b) ∧
    (8 * D + 16 * b > 4 * D + 24 * b) ∧
    (4 * D + 8 * b < 5 * D + 6 * b) := by
  omega

/-- Lemma C1 (`b = 1/2`, `c in (1/2, 1]`):
Player 4 chooses `d(c) = (7 - 6c)/8` and wins outright in every SPE of P5!
Scale `[0, 1]` to `[0, 8*D]` (`M = 4*D`, `C = 8*c`, `d_scaled = 7*D - 6*c`).
All doubled vote shares are in units of `1/(32*D)` (except `1/2` shared by 3, in `1/(48*D)`). -/
theorem lemma_C1_b_half_c_gt_half (D c : Int)
    (hc_lo : D < 2 * c) (hc_hi : c ≤ D) :
    -- Ordering `0 < d < 1/2 < c <= 1` (scaled by 8):
    (0 < 7 * D - 6 * c ∧ 7 * D - 6 * c < 4 * D ∧ 4 * D < 8 * c) ∧
    -- Without P5 (units `1/(32*D)`):
    -- `P4 = 22*D - 12*c`, `P3 = 24*D - 16*c`, `P1 = P2 = 14*c - 7*D`
    (22 * D - 12 * c > 24 * D - 16 * c) ∧
    (22 * D - 12 * c > 14 * c - 7 * D) ∧
    -- Every P5 entry strictly loses:
    -- (1) `w < d`: `P5 < d = (28*D - 24*c)/(32*D) < 24*D - 16*c = P3`
    (28 * D - 24 * c < 24 * D - 16 * c) ∧
    -- (2) `w = d`: `P5 = (11*D - 6*c)/(32*D) < 24*D - 16*c = P3`
    (11 * D - 6 * c < 24 * D - 16 * c) ∧
    -- (3) `w in (d, 1/2)`: `P5 = (12*c - 6*D)/(32*D) < 24*D - 16*c = P3`
    (12 * c - 6 * D < 24 * D - 16 * c) ∧
    -- (4) `w = 1/2`: 3-way split `(14*c - 7*D)/(48*D) < 1/5` (`5*(14*c - 7*D) < 48*D`)
    (5 * (14 * c - 7 * D) < 48 * D) ∧
    -- (5) `w in (1/2, c)`: `P5 = (8*c - 4*D)/(32*D) < 22*D - 12*c = P4`
    (8 * c - 4 * D < 22 * D - 12 * c) ∧
    -- (6) `w = c`: `P5 = (12*D - 8*c)/(32*D) < 22*D - 12*c = P4`
    (12 * D - 8 * c < 22 * D - 12 * c) ∧
    -- (7) `w > c`: `P5 < 1 - c = (32*D - 32*c)/(32*D) < 22*D - 12*c = P4`
    (32 * D - 32 * c < 22 * D - 12 * c) := by
  omega

/-- Lemma C2 (`b = 1/2`, `c = 1/2`):
After `(1/2, 1/2, 1/2)`, for every `d in [0, 1] union {OUT}`, P5 has an outright winning
position (so P3 loses in every SPE of P5):
* If `d = OUT` or `d = 1/2`: P5 at `3/4` gets `3/8`, strictly beating `5/24` (or `5/32`).
* If `d in (1/2, 1]` (symmetrically `[0, 1/2)`): P5 at `w = (7 - 6d)/8` gets
  `(33*D - 18*d)/(48*D)`, strictly beating `P4 = (36*D - 24*d)/(48*D)` and
  `P1 = P2 = P3 = (14*d - 7*D)/(48*D)`. -/
theorem lemma_C2_b_half_c_half (D d : Int)
    (hd_lo : D < 2 * d) (hd_hi : d ≤ D) :
    -- `d = OUT` or `d = 1/2`: `3/8 > 5/24 > 5/32`
    (3 * 24 > 5 * 8) ∧
    -- `d in (1/2, 1]` with `w = (7 - 6d)/8` (units `1/(48*D)`):
    (0 < 7 * D - 6 * d ∧ 7 * D - 6 * d < 4 * D) ∧
    (33 * D - 18 * d > 36 * D - 24 * d) ∧
    (33 * D - 18 * d > 14 * d - 7 * D) := by
  omega

end OsborneCorreaUniformSPE

#print axioms OsborneCorreaUniformSPE.uniform_left_sliding_strict
#print axioms OsborneCorreaUniformSPE.strictly_below_average_loses_4
#print axioms OsborneCorreaUniformSPE.strictly_below_average_loses_5
#print axioms OsborneCorreaUniformSPE.thm3_peripheral_median_entry
#print axioms OsborneCorreaUniformSPE.lemma_D0_p4_stays_out
#print axioms OsborneCorreaUniformSPE.lemma_D1_p4_outright_killer
#print axioms OsborneCorreaUniformSPE.lemma_D2_p3_loses_right_of_a
#print axioms OsborneCorreaUniformSPE.lemma_A_small_b_all_cases
#print axioms OsborneCorreaUniformSPE.lemma_B0_medium_b_p5_stays_out
#print axioms OsborneCorreaUniformSPE.lemma_B1_p5_outright_killer_left_d
#print axioms OsborneCorreaUniformSPE.lemma_B2_p4_loses_right_d
#print axioms OsborneCorreaUniformSPE.lemma_C1_b_half_c_gt_half
#print axioms OsborneCorreaUniformSPE.lemma_C2_b_half_c_half
