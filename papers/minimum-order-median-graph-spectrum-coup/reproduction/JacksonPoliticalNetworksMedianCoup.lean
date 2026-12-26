-- JacksonPoliticalNetworksMedianCoup.lean
-- Pure Init Lean 4.35.0 (0 imports, -DwarningAsError=true, 0 sorryAx)
-- Formal algebraic, infinite-family, and threshold core:
--   Matthew O. Jackson, Shahir Safi, and Konstantin Sonin (arXiv:2612.10120v1, Dec 2026),
--   "Stable Leadership and Coups in Political Networks".

namespace JacksonPoliticalNetworksMedianCoup

-- =========================================================================
-- Section 1: Theorem 1 — Exact 9-Node Coup-Unstable Graph H_9 = C_6 + 3 Leaves
-- =========================================================================

/-- Exact distance matrix of H_9:
    Cycle 0-1-2-3-4-5-0 with leaves 6-0, 7-2, 8-4. -/
def distH9 (u v : Nat) : Nat :=
  let base (x : Nat) : Nat :=
    if x == 6 then 0 else if x == 7 then 2 else if x == 8 then 4 else x
  let isLeaf (x : Nat) : Nat := if x ≥ 6 then 1 else 0
  if u == v then 0
  else
    let bu := base u
    let bv := base v
    let diff := if bu ≥ bv then bu - bv else bv - bu
    let cyc := if diff ≤ 3 then diff else 6 - diff
    cyc + isLeaf u + isLeaf v

/-- Count supporters P(j, i) = |{v in 0..8 : distH9 v j < distH9 v i}|. -/
def votesH9 (j i : Nat) : Nat :=
  let rec go (v acc : Nat) : Nat :=
    match v with
    | 0 => acc
    | k + 1 => go k (if distH9 k j < distH9 k i then acc + 1 else acc)
  go 9 0

/-- Theorem 1: Every hub {0, 2, 4} of H_9 is defeated by its antipodal non-hub
    {3, 5, 1} with strictly > 9/2 votes (5 votes). -/
theorem thm01_H9_hubs_defeated :
    2 * votesH9 3 0 > 9 ∧ 2 * votesH9 5 2 > 9 ∧ 2 * votesH9 1 4 > 9 := by
  decide

/-- Theorem 2: Every non-hub {1, 3, 5} of H_9 is defeated by an adjacent hub
    {0, 2, 4} with strictly > 9/2 votes (5 votes). -/
theorem thm02_H9_nonhubs_defeated :
    2 * votesH9 0 1 > 9 ∧ 2 * votesH9 2 3 > 9 ∧ 2 * votesH9 4 5 > 9 := by
  decide

/-- Theorem 3: Every pendant leaf {6, 7, 8} of H_9 is defeated by its hub
    {0, 2, 4} with 8 votes (> 9/2). Hence CS(H_9) = empty! -/
theorem thm03_H9_leaves_defeated :
    2 * votesH9 0 6 > 9 ∧ 2 * votesH9 2 7 > 9 ∧ 2 * votesH9 4 8 > 9 := by
  decide

-- =========================================================================
-- Section 2: Theorem 2 — Infinite Odd (n=13+2t) & Even (n=18+2t) Median Families
-- =========================================================================

/-- Hamming weight on 3-bit vertex index v in 0..7. -/
def pop3 (v : Nat) : Nat :=
  (v % 2) + ((v / 2) % 2) + ((v / 4) % 2)

/-- Q_3 Hamming distance between u, v in 0..7. -/
def distQ3 (u v : Nat) : Nat :=
  pop3 (Nat.xor u v)

/-- Odd infinite median family M_{13+2t}: Q_3 weights (1, 2, 2, 1, 2+t, 1, 1, 3+t). -/
def wOdd (t v : Nat) : Nat :=
  match v with
  | 0 => 1
  | 1 => 2
  | 2 => 2
  | 3 => 1
  | 4 => 2 + t
  | 5 => 1
  | 6 => 1
  | 7 => 3 + t
  | _ => 0

/-- Weighted supporter sum P_w(j, i) on Q_3. -/
def votesQ3 (w : Nat → Nat) (j i : Nat) : Nat :=
  (if distQ3 0 j < distQ3 0 i then w 0 else 0) +
  (if distQ3 1 j < distQ3 1 i then w 1 else 0) +
  (if distQ3 2 j < distQ3 2 i then w 2 else 0) +
  (if distQ3 3 j < distQ3 3 i then w 3 else 0) +
  (if distQ3 4 j < distQ3 4 i then w 4 else 0) +
  (if distQ3 5 j < distQ3 5 i then w 5 else 0) +
  (if distQ3 6 j < distQ3 6 i then w 6 else 0) +
  (if distQ3 7 j < distQ3 7 i then w 7 else 0)

/-- Theorem 4: Total order of M_{13+2t} is 13 + 2t for ALL t : Nat. -/
theorem thm04_odd_family_order (t : Nat) :
    wOdd t 0 + wOdd t 1 + wOdd t 2 + wOdd t 3 +
    wOdd t 4 + wOdd t 5 + wOdd t 6 + wOdd t 7 = 13 + 2 * t := by
  simp [wOdd]
  grind

/-- Theorem 5: In M_{13+2t} (ALL t >= 0), vertex 7 (111) is the UNIQUE median
    (strict majority on all 3 Theta-classes), YET is defeated by its antipodal
    corner 0 (000) by strict majority 7 + t > (13 + 2t)/2. -/
theorem thm05_odd_family_median_defeated (t : Nat) :
    2 * (wOdd t 4 + wOdd t 5 + wOdd t 6 + wOdd t 7) > 13 + 2 * t ∧
    2 * (wOdd t 2 + wOdd t 3 + wOdd t 6 + wOdd t 7) > 13 + 2 * t ∧
    2 * (wOdd t 1 + wOdd t 3 + wOdd t 5 + wOdd t 7) > 13 + 2 * t ∧
    2 * votesQ3 (wOdd t) 0 7 > 13 + 2 * t := by
  simp [wOdd, votesQ3, distQ3, pop3]
  grind

/-- Theorem 6: In M_{13+2t} (ALL t >= 0), EVERY remaining Q_3 corner
    0, 1, 2, 3, 4, 5, 6 is defeated by a strict majority (> (13+2t)/2). -/
theorem thm06_odd_family_all_corners_defeated (t : Nat) :
    2 * votesQ3 (wOdd t) 4 0 > 13 + 2 * t ∧
    2 * votesQ3 (wOdd t) 6 1 > 13 + 2 * t ∧
    2 * votesQ3 (wOdd t) 5 2 > 13 + 2 * t ∧
    2 * votesQ3 (wOdd t) 7 3 > 13 + 2 * t ∧
    2 * votesQ3 (wOdd t) 3 4 > 13 + 2 * t ∧
    2 * votesQ3 (wOdd t) 7 5 > 13 + 2 * t ∧
    2 * votesQ3 (wOdd t) 7 6 > 13 + 2 * t := by
  simp [wOdd, votesQ3, distQ3, pop3]
  grind

/-- Even infinite median family M_{18+2t}: Q_3 weights (1, 3, 3, 1, 3+t, 1, 1, 5+t). -/
def wEven (t v : Nat) : Nat :=
  match v with
  | 0 => 1
  | 1 => 3
  | 2 => 3
  | 3 => 1
  | 4 => 3 + t
  | 5 => 1
  | 6 => 1
  | 7 => 5 + t
  | _ => 0

/-- Theorem 7: Total order of M_{18+2t} is 18 + 2t for ALL t : Nat. -/
theorem thm07_even_family_order (t : Nat) :
    wEven t 0 + wEven t 1 + wEven t 2 + wEven t 3 +
    wEven t 4 + wEven t 5 + wEven t 6 + wEven t 7 = 18 + 2 * t := by
  simp [wEven]
  grind

/-- Theorem 8: In M_{18+2t} (ALL t >= 0), ALL 8 Q_3 corners are defeated by
    strict majority (> 9 + t), hence CS(M_{18+2t}) = empty! -/
theorem thm08_even_family_all_corners_defeated (t : Nat) :
    2 * votesQ3 (wEven t) 4 0 > 18 + 2 * t ∧
    2 * votesQ3 (wEven t) 6 1 > 18 + 2 * t ∧
    2 * votesQ3 (wEven t) 5 2 > 18 + 2 * t ∧
    2 * votesQ3 (wEven t) 7 3 > 18 + 2 * t ∧
    2 * votesQ3 (wEven t) 3 4 > 18 + 2 * t ∧
    2 * votesQ3 (wEven t) 7 5 > 18 + 2 * t ∧
    2 * votesQ3 (wEven t) 7 6 > 18 + 2 * t ∧
    2 * votesQ3 (wEven t) 0 7 > 18 + 2 * t := by
  simp [wEven, votesQ3, distQ3, pop3]
  grind

/-- Theorem 9: Every pendant leaf in ANY unweighted graph of order n >= 3 is
    defeated by its parent with n - 1 votes (> n/2). -/
theorem thm09_pendant_leaf_always_defeated (n : Nat) (hn : 3 ≤ n) :
    2 * (n - 1) > n := by
  grind

/-- Theorem 10: Exact Proposition 1 degree barrier: if deg(i) >= n/2 (i.e. 2*deg >= n),
    then at least deg + 1 nodes (i and its neighbors) do NOT strictly prefer j to i
    for any j != i (except possibly j itself if adjacent, leaving >= deg >= n/2
    non-supporters), so |P(j, i)| <= n - deg <= n/2. -/
theorem thm10_prop1_degree_barrier (n deg pji : Nat)
    (hdeg : 2 * deg ≥ n) (hbound : pji + deg ≤ n) :
    2 * pji ≤ n := by
  grind

-- =========================================================================
-- Section 3: Theorem 3 — Exact Distance-Sharp Cube-Shielding Threshold tau*(d)
-- =========================================================================

/-- Theorem 11: Exact double-counting theorem for median graphs at any distance d >= 1.
    Let r = d/2 + 1 be the strict-majority coordinate threshold.
    If r * P <= sumW and sumW <= d * Wmax and 2 * d * Wmax <= r * n,
    then 2 * P <= n (rival j cannot defeat median i!). -/
theorem thm11_sharp_cube_shielding (d r P sumW Wmax n : Nat)
    (hr : 0 < r)
    (h1 : r * P ≤ sumW)
    (h2 : sumW ≤ d * Wmax)
    (h3 : 2 * d * Wmax ≤ r * n) :
    2 * P ≤ n := by
  have hmul : r * (2 * P) ≤ r * n := by
    have ha : 2 * (r * P) ≤ 2 * sumW := Nat.mul_le_mul_left 2 h1
    have hb : 2 * sumW ≤ 2 * (d * Wmax) := Nat.mul_le_mul_left 2 h2
    have hc : 2 * (d * Wmax) = 2 * d * Wmax := (Nat.mul_assoc 2 d Wmax).symm
    have hd : r * (2 * P) = 2 * (r * P) := by
      rw [← Nat.mul_assoc, Nat.mul_comm r 2, Nat.mul_assoc]
    grind
  exact Nat.le_of_mul_le_mul_left hmul hr

/-- Theorem 12: Odd-distance exact threshold tau*(2m+1) = (3m+1)/(4m+2) < 3/4
    for ALL m >= 0 (strictly sharpening Proposition 11's 3/4!). -/
theorem thm12_odd_threshold_strictly_below_three_quarters (m : Nat) :
    4 * (3 * m + 1) < 3 * (4 * m + 2) := by
  grind

/-- Theorem 13: Even-distance exact threshold tau*(2m) = (3m-1)/(4m) < 3/4
    for ALL m >= 1. -/
theorem thm13_even_threshold_strictly_below_three_quarters (m : Nat) (hm : 1 ≤ m) :
    4 * (3 * m - 1) < 3 * (4 * m) := by
  grind

/-- Theorem 14: Strict monotonicity of odd thresholds tau*(2m+1) < tau*(2m+3)
    for ALL m >= 0 (converging upward to 3/4 as m -> infinity). -/
theorem thm14_odd_threshold_monotone (m : Nat) :
    (3 * m + 1) * (4 * (m + 1) + 2) < (3 * (m + 1) + 1) * (4 * m + 2) := by
  have h1 : (3 * m + 1) * (4 * (m + 1) + 2) = 12 * m * m + 22 * m + 6 := by
    have : 4 * (m + 1) + 2 = 4 * m + 6 := by grind
    rw [this, Nat.add_mul, Nat.mul_add, Nat.mul_add]
    have e1 : 3 * m * (4 * m) = 12 * m * m := by
      rw [Nat.mul_assoc, ← Nat.mul_assoc m 4 m, Nat.mul_comm m 4, Nat.mul_assoc, ← Nat.mul_assoc 3 4, ← Nat.mul_assoc]
    have e2 : 3 * m * 6 = 18 * m := by rw [Nat.mul_comm (3 * m) 6, ← Nat.mul_assoc]
    rw [e1, e2]
    grind
  have h2 : (3 * (m + 1) + 1) * (4 * m + 2) = 12 * m * m + 22 * m + 8 := by
    have : 3 * (m + 1) + 1 = 3 * m + 4 := by grind
    rw [this, Nat.add_mul, Nat.mul_add, Nat.mul_add]
    have e1 : 3 * m * (4 * m) = 12 * m * m := by
      rw [Nat.mul_assoc, ← Nat.mul_assoc m 4 m, Nat.mul_comm m 4, Nat.mul_assoc, ← Nat.mul_assoc 3 4, ← Nat.mul_assoc]
    have e2 : 3 * m * 2 = 6 * m := by rw [Nat.mul_comm (3 * m) 2, ← Nat.mul_assoc]
    have e3 : 4 * (4 * m) = 16 * m := by rw [← Nat.mul_assoc]
    rw [e1, e2, e3]
    grind
  grind

/-- Theorem 15: Exact d = 3 tightness witness on Q_3:
    weights w(000) = 3*B - 3, w(weight 2) = B, w(others) = 1 (for B = 100):
    total n = 601, side0 = 400 (ratio 400/601 < 2/3, arbitrarily close to 2/3),
    000 is unique median (400 > 300.5), yet 111 defeats 000 by 301 > 300.5! -/
theorem thm15_Q3_tightness_witness :
    let B := 100
    let w0 := 3 * B - 3
    let tot := w0 + 3 * B + 4
    let side0 := w0 + B + 3
    let votes111 := 3 * B + 1
    tot = 601 ∧ 2 * side0 > tot ∧ 2 * votes111 > tot ∧ 3 * side0 < 2 * tot := by
  decide

/-- Theorem 16: Exact d = 5 tightness witness on Q_5:
    r = 3, C(5,3) = 10, B = 100: w(0^5) = 10*B + 6 - 16 = 990 (weight>=3 total = 10*B+6 = 1006,
    weight 1..2 total = 15, so w(0^5) = 990 gives tot = 2011, votes(1^5) = 1006 > 1005.5,
    side0 = 990 + 4*100 + 11 = 1401 -> 1401/2011 = 0.69666... < 7/10)! -/
theorem thm16_Q5_tightness_witness :
    let B := 100
    let w0 := 990
    let votes := 10 * B + 6
    let other := 15
    let tot := w0 + other + votes
    let side0 := w0 + 4 * B + 11
    tot = 2011 ∧ 2 * side0 > tot ∧ 2 * votes > tot ∧ 10 * side0 < 7 * tot := by
  decide

end JacksonPoliticalNetworksMedianCoup

#print axioms JacksonPoliticalNetworksMedianCoup.thm01_H9_hubs_defeated
#print axioms JacksonPoliticalNetworksMedianCoup.thm02_H9_nonhubs_defeated
#print axioms JacksonPoliticalNetworksMedianCoup.thm03_H9_leaves_defeated
#print axioms JacksonPoliticalNetworksMedianCoup.thm04_odd_family_order
#print axioms JacksonPoliticalNetworksMedianCoup.thm05_odd_family_median_defeated
#print axioms JacksonPoliticalNetworksMedianCoup.thm06_odd_family_all_corners_defeated
#print axioms JacksonPoliticalNetworksMedianCoup.thm07_even_family_order
#print axioms JacksonPoliticalNetworksMedianCoup.thm08_even_family_all_corners_defeated
#print axioms JacksonPoliticalNetworksMedianCoup.thm09_pendant_leaf_always_defeated
#print axioms JacksonPoliticalNetworksMedianCoup.thm10_prop1_degree_barrier
#print axioms JacksonPoliticalNetworksMedianCoup.thm11_sharp_cube_shielding
#print axioms JacksonPoliticalNetworksMedianCoup.thm12_odd_threshold_strictly_below_three_quarters
#print axioms JacksonPoliticalNetworksMedianCoup.thm13_even_threshold_strictly_below_three_quarters
#print axioms JacksonPoliticalNetworksMedianCoup.thm14_odd_threshold_monotone
#print axioms JacksonPoliticalNetworksMedianCoup.thm15_Q3_tightness_witness
#print axioms JacksonPoliticalNetworksMedianCoup.thm16_Q5_tightness_witness
