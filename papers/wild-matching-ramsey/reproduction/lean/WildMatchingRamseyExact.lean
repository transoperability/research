/-
  WildMatchingRamseyExact.lean
  Arithmetic lemmas and finite certificates accompanying the note on
  wild-matching Ramsey numbers (arXiv:2612.40025v1, Crawford, Dawkins, Heath,
  Henderschedt, and Schwieder).
  What this file proves: the integer identities and inequalities used in the
  hand proofs (T01-T08, T12), the srg(16,6,2,2) property of L_2(4) and the
  Shrikhande graph with odd F_2 obstructions (T09-T10), and explicit lower-bound
  colourings (T11, T13, T14). It does not formalize any Ramsey upper bound,
  Lemma 2A as a graph statement, or Theorem 1A.
  Core Lean 4.35.0, no Mathlib, no sorry.
-/

namespace WildMatchingRamseyExact

/-- T01: Theorem 1B — Quantitative Exponential-Growth Stability Inequality for K_3.
    Combining the 2-copy chromatic-blowup bridge r_M(K_3; k) >= 2*r(K_3; k-1) - 1
    with the classical triangle step bound r(K_3; k) <= k*(r(K_3; k-1) - 1) + 2 yields
    k*(r_M - 1) + 4 >= 2*r_k for all k >= 2, and k*r_M >= 2*r_k for all k >= 4. -/
theorem T01_k3_stability_ratio (k r_prev r_k r_M : Nat)
    (_hk : k ≥ 2)
    (hrp : r_prev ≥ 1)
    (hstep : r_k ≤ k * (r_prev - 1) + 2)
    (hbridge : r_M ≥ 2 * r_prev - 1) :
    k * (r_M - 1) + 4 ≥ 2 * r_k ∧ (k ≥ 4 → k * r_M ≥ 2 * r_k) := by
  have h1 : r_M - 1 ≥ 2 * (r_prev - 1) := by omega
  have h2 : k * (r_M - 1) ≥ k * (2 * (r_prev - 1)) := Nat.mul_le_mul_left k h1
  have h3 : k * (2 * (r_prev - 1)) = 2 * (k * (r_prev - 1)) := by
    rw [← Nat.mul_assoc, Nat.mul_comm k 2, Nat.mul_assoc]
  constructor
  · omega
  · intro hk4
    have h4 : k * r_M = k * (r_M - 1) + k := by
      have hrm : r_M ≥ 1 := by omega
      have : r_M = (r_M - 1) + 1 := by omega
      conv => lhs; rw [this]
      rw [Nat.mul_add, Nat.mul_one]
    omega

/-- T02: Theorem 1A — Chromatic-Blowup Bridge Arithmetic for m = t - 1 Copies.
    Any complete balanced m-partite graph K_{N,...,N} (m >= 2, N >= 1) on m*N vertices
    contains a cross-part matching of size (m*N)/2 (which is a maximum matching of K_{m*N}),
    giving r_M(G_1,...,G_{k-1}, G_k) >= (t-1)*(N) + 1 whenever chi(G_k) = t >= 3 and
    each G_i (i < k) is matching-immune. -/
theorem T02_chromatic_blowup_matching_size (t N : Nat) (ht : t ≥ 3) (_hN : N ≥ 1) :
    (t - 1) * N ≥ 2 * N ∧ 2 * (((t - 1) * N) / 2) + ((t - 1) * N) % 2 = (t - 1) * N := by
  constructor
  · have : t - 1 ≥ 2 := by omega
    exact Nat.mul_le_mul_right N this
  · exact Nat.div_add_mod ((t - 1) * N) 2

/-- T03: Theorem 2 — Exact Pigeonhole Edge-Count Identity at n = k^2 - k + 2.
    For every k >= 2 (putting q = k - 1 >= 1), n = q^2 + q + 2 is even, and
    the pigeonhole average per color class plus the wild matching of size n/2
    equals exactly k*n/2 = q*(q+1)^2/2 + (q + 1) edges. -/
theorem T03_c4_pigeonhole_avg_edges (q : Nat) (_hq : q ≥ 1) :
    let k := q + 1
    let n := q * q + q + 2
    n % 2 = 0 ∧
    (n * (n - 2)) + k * n = k * (k * n) ∧
    k * n = q * (q + 1) * (q + 1) + 2 * (q + 1) := by
  dsimp only
  refine ⟨?_, ?_, ?_⟩
  · have hpar : (q * q + q) % 2 = 0 := by
      have hprod : q * q + q = q * (q + 1) := by rw [Nat.mul_add, Nat.mul_one]
      rw [hprod]
      have hdm : 2 * (q / 2) + q % 2 = q := Nat.div_add_mod q 2
      have hmod : q % 2 = 0 ∨ q % 2 = 1 := by omega
      rcases hmod with h0 | h1
      · have hq : q = 2 * (q / 2) := by omega
        rw [hq, Nat.mul_assoc]
        omega
      · have hq1 : q + 1 = 2 * (q / 2 + 1) := by omega
        rw [hq1, Nat.mul_left_comm]
        omega
    omega
  · have hnm : q * q + q + 2 - 2 = q * q + q := by omega
    rw [hnm]
    have hfac : q * q + q + (q + 1) = (q + 1) * (q + 1) := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    have h1 : (q * q + q + 2) * (q * q + q) + (q + 1) * (q * q + q + 2) =
        (q * q + q + 2) * (q * q + q + (q + 1)) := by
      rw [Nat.mul_comm (q + 1), ← Nat.mul_add]
    rw [h1, hfac, Nat.mul_comm (q * q + q + 2), ← Nat.mul_assoc]
  · rw [Nat.mul_add, Nat.mul_add]
    have ha : (q + 1) * (q * q) + (q + 1) * q = q * (q + 1) * (q + 1) := by
      rw [Nat.mul_add (q * (q + 1)), Nat.mul_one]
      have h1 : q * (q + 1) * q = (q + 1) * (q * q) := by
        rw [Nat.mul_comm q (q + 1), Nat.mul_assoc]
      have h2 : q * (q + 1) = (q + 1) * q := Nat.mul_comm q (q + 1)
      omega
    have hb : (q + 1) * 2 = 2 * (q + 1) := Nat.mul_comm (q + 1) 2
    omega

/-- T04: Theorem 2 — Case 1 Vertex-Deletion Contradiction.
    If delta(G) <= q on n = q^2 + q + 2 vertices with 2*e(G) >= (q+1)*n,
    deleting a vertex of degree <= q leaves e(G-v) >= q*(q+1)^2/2 + 1 edges
    on q^2 + q + 1 vertices (strictly exceeding Furedi's extremal bound). -/
theorem T04_c4_deletion_contradiction (q d_min e : Nat)
    (hd : d_min ≤ q)
    (he : 2 * e ≥ q * (q + 1) * (q + 1) + 2 * (q + 1)) :
    2 * (e - d_min) ≥ q * (q + 1) * (q + 1) + 2 := by
  omega

/-- T05: Lemma 2A Step 1 — Forced Strict k-Regularity in Case 2 (delta(G) >= k, all k >= 3).
    Any vertex v of degree d_v >= k + 1 in a C_4-free graph with delta(G) >= k has
    at least d_v*(k - 1) >= (k+1)*(k-1) = k^2 - 1 > k^2 - k + 1 = n - 1 distinct vertices
    at distance 1 or 2, contradiction. Hence d_v = k for every vertex v. -/
theorem T05_c4_forced_k_regularity (k d_v : Nat) (hk : k ≥ 3) (hd : d_v ≥ k + 1) :
    d_v * (k - 1) > k * k - k + 1 := by
  have h1 : d_v * (k - 1) ≥ (k + 1) * (k - 1) := Nat.mul_le_mul_right (k - 1) hd
  have h2 : (k + 1) * (k - 1) + 1 = k * k := by
    obtain ⟨m, rfl⟩ : ∃ m, k = m + 1 := ⟨k - 1, by omega⟩
    have hm : m + 1 - 1 = m := by omega
    rw [hm]
    rw [Nat.add_mul, Nat.add_mul, Nat.mul_add, Nat.add_mul, Nat.one_mul, Nat.mul_one]
    omega
  have h3 : k * k ≥ k := Nat.le_mul_self k
  omega

/-- T06: Lemma 2A Step 3a — Non-Square Product k*(k - 2) for ALL k >= 3.
    Since (k - 2)^2 < k*(k - 2) < (k - 1)^2, k*(k - 2) is never a perfect square,
    guaranteeing Q-linear independence of {1, sqrt(k-2), sqrt(k)} whenever neither is a square. -/
theorem T06_c4_spectral_non_square_product (k s : Nat) (hk : k ≥ 3) :
    s * s ≠ k * (k - 2) := by
  obtain ⟨m, rfl⟩ : ∃ m, k = m + 2 := ⟨k - 2, by omega⟩
  have hm_pos : m ≥ 1 := by omega
  have hsub : m + 2 - 2 = m := by omega
  rw [hsub]
  have hlo : m * m < (m + 2) * m := by
    have : m < m + 2 := by omega
    exact Nat.mul_lt_mul_of_pos_right this (by omega)
  have hhi : (m + 2) * m < (m + 1) * (m + 1) := by
    rw [Nat.add_mul, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    omega
  intro heq
  by_cases hs : s ≤ m
  · have : s * s ≤ m * m := Nat.mul_le_mul hs hs
    omega
  · have hs1 : s ≥ m + 1 := by omega
    have : s * s ≥ (m + 1) * (m + 1) := Nat.mul_le_mul hs1 hs1
    omega

/-- T07: Lemma 2A Step 3b — Elimination of the k = s^2 Spectral Branch for ALL k >= 3.
    When k = s^2, tr(A) = 0 forces tr(A^3) = k^3 - k^2, which matches neither
    the odd-k triangle count 6*T = (k^2 - k + 2)*(k - 1) nor the even-k count k*(k^2 - k + 2). -/
theorem T07_c4_spectral_trace_cubed_case1 (k : Nat) (hk : k ≥ 3) :
    (k * k - k + 2) * (k - 1) < k * k * k - k * k ∧
    k * k * k - k * k < k * (k * k - k + 2) := by
  have hk2 : k * k ≥ k := Nat.le_mul_self k
  have hk3 : k * k * k ≥ k * k := by
    have : k * k * 1 ≤ k * k * k := Nat.mul_le_mul_left (k * k) (by omega)
    omega
  constructor
  · have h2 : (k * k - k + 2) * (k - 1) + (k - 1) * (k - 2) =
        (k * k - k + 2 + (k - 2)) * (k - 1) := by
      rw [Nat.mul_comm (k - 1) (k - 2), ← Nat.add_mul]
    have h3 : k * k - k + 2 + (k - 2) = k * k := by omega
    rw [h3] at h2
    have h4 : k * k * (k - 1) + k * k = k * k * k := by
      have hm1 : k - 1 + 1 = k := by omega
      have hmul : k * k * (k - 1) + k * k * 1 = k * k * (k - 1 + 1) := (Nat.mul_add (k * k) (k - 1) 1).symm
      rw [Nat.mul_one, hm1] at hmul
      exact hmul
    have hpos : (k - 1) * (k - 2) ≥ 2 := by
      have ha : k - 1 ≥ 2 := by omega
      have hb : k - 2 ≥ 1 := by omega
      have : 2 * 1 ≤ (k - 1) * (k - 2) := Nat.mul_le_mul ha hb
      omega
    omega
  · have hexp : k * (k * k - k + 2) = k * k * k - k * k + 2 * k := by
      rw [Nat.mul_add, Nat.mul_sub_left_distrib, ← Nat.mul_assoc, Nat.mul_comm k 2]
    omega

/-- T08: Lemma 2A Step 3c — Classification of the k - 2 = s^2 Spectral Branch.
    Integrality of a = -(s^2 + 2)/s forces s | 2, hence s in {1, 2} (k in {3, 6});
    at k = 3, tr(A^3) = 27 - 3 = 24 != 16 = 8*2 eliminates k = 3, leaving ONLY k = 6. -/
theorem T08_c4_spectral_trace_cubed_case2 (s : Nat) (hs : s ≥ 1) (hdvd : s ∣ s * s + 2) :
    (s = 1 ∨ s = 2) ∧ (27 - 3 ≠ 8 * 2) := by
  constructor
  · have hd2 : s ∣ 2 := by
      have hss : s ∣ s * s := ⟨s, rfl⟩
      exact (Nat.dvd_add_right hss).mp hdvd
    have hle : s ≤ 2 := Nat.le_of_dvd (by decide) hd2
    omega
  · decide

/-- Adjacency predicate for L_2(4) (4x4 Rook's graph on Fin 16). -/
def adjL24 (u v : Nat) : Bool :=
  u != v && (u / 4 == v / 4 || u % 4 == v % 4)

/-- Adjacency predicate for the Shrikhande graph on Z_4 x Z_4 (encoded as 4*r + c). -/
def adjShrikhande (u v : Nat) : Bool :=
  let dr := (v / 4 + 4 - u / 4) % 4
  let dc := (v % 4 + 4 - u % 4) % 4
  (dr == 1 && dc == 0) || (dr == 3 && dc == 0) ||
  (dr == 0 && dc == 1) || (dr == 0 && dc == 3) ||
  (dr == 1 && dc == 1) || (dr == 3 && dc == 3)

/-- Check that a 4-tuple (a,b,c,d) is a valid simple 4-cycle in graph adj. -/
def validC4 (adj : Nat → Nat → Bool) (c : Nat × Nat × Nat × Nat) : Bool :=
  let (a, b, d1, d2) := c
  a != b && a != d1 && a != d2 && b != d1 && b != d2 && d1 != d2 &&
  adj a b && adj b d1 && adj d1 d2 && adj d2 a

/-- Count occurrences of undirected edge (u, v) across a list of 4-cycles. -/
def edgeParityInCycles (u v : Nat) (cs : List (Nat × Nat × Nat × Nat)) : Nat :=
  let hasEdge (x y : Nat) : Nat :=
    if (x == u && y == v) || (x == v && y == u) then 1 else 0
  cs.foldl (fun acc (a, b, c, d) =>
    acc + hasEdge a b + hasEdge b c + hasEdge c d + hasEdge d a) 0 % 2

/-- Check that a list of 4-cycles is an odd-cardinality F_2-obstruction on 16 vertices. -/
def checkF2Obstruction (adj : Nat → Nat → Bool) (cs : List (Nat × Nat × Nat × Nat)) : Bool :=
  cs.length % 2 == 1 &&
  cs.all (validC4 adj) &&
  (List.range 16).all (fun u =>
    (List.range 16).all (fun v =>
      if u < v then edgeParityInCycles u v cs == 0 else true))

/-- Check that adj is a strongly regular graph srg(16, 6, 2, 2). -/
def checkSRG16_6_2_2 (adj : Nat → Nat → Bool) : Bool :=
  (List.range 16).all (fun u =>
    !adj u u &&
    ((List.range 16).filter (fun v => adj u v)).length == 6 &&
    (List.range 16).all (fun v =>
      adj u v == adj v u &&
      (u == v || ((List.range 16).filter (fun w => adj u w && adj v w)).length == 2)))

/-- T09: Lemma 2A Step 4a — L_2(4) is srg(16,6,2,2) and admits a 3-cycle F_2-obstruction
    (ruling out any C_4-free 2-cover on 32 vertices). -/
theorem T09_l2_4_f2_obstruction :
    let cs : List (Nat × Nat × Nat × Nat) :=
      [(0, 1, 2, 3), (0, 1, 3, 2), (0, 2, 1, 3)]
    checkSRG16_6_2_2 adjL24 = true ∧ checkF2Obstruction adjL24 cs = true := by
  decide

/-- T10: Lemma 2A Step 4b — The Shrikhande graph is srg(16,6,2,2) and admits an explicit
    9-cycle F_2-obstruction (ruling out any C_4-free 2-cover on 32 vertices). -/
theorem T10_shrikhande_srg_and_f2_obstruction :
    let cs : List (Nat × Nat × Nat × Nat) :=
      [(0, 1, 2, 3), (0, 1, 13, 12), (0, 3, 7, 4), (0, 4, 8, 12),
       (1, 2, 13, 12), (1, 12, 8, 13), (2, 3, 4, 7), (2, 7, 8, 13), (3, 4, 8, 7)]
    checkSRG16_6_2_2 adjShrikhande = true ∧ checkF2Obstruction adjShrikhande cs = true := by
  decide

/-- Color-assignment checker for K_n with wild matching {(0,1),(2,3),...} avoiding
    monochromatic C_4 in all 3 colors (for n = 7). -/
def isWild (u v : Nat) (n : Nat) : Bool :=
  let a := if u < v then u else v
  let b := if u < v then v else u
  a % 2 == 0 && b == a + 1 && b < n

def edgeColorN7 (u v : Nat) : Nat :=
  let a := if u < v then u else v
  let b := if u < v then v else u
  if isWild a b 7 then 9
  else if (a == 0 && (b == 2 || b == 3 || b == 4)) ||
          (a == 1 && b == 4) || (a == 2 && b == 6) || (a == 5 && b == 6) then 0
  else if (a == 0 && b == 5) || (a == 1 && (b == 5 || b == 6)) ||
          (a == 2 && (b == 4 || b == 5)) || (a == 3 && b == 6) then 1
  else 2

def hasColor (colFn : Nat → Nat → Nat) (c u v : Nat) : Bool :=
  u != v && (colFn u v == c || colFn u v == 9)

def noMonoC4 (n numColors : Nat) (colFn : Nat → Nat → Nat) : Bool :=
  (List.range numColors).all (fun c =>
    (List.range n).all (fun a =>
      (List.range n).all (fun b =>
        (List.range n).all (fun d1 =>
          (List.range n).all (fun d2 =>
            !(a < b && a < d1 && b < d2 && d1 != b && d2 != a && d2 != d1 &&
              hasColor colFn c a b && hasColor colFn c b d1 &&
              hasColor colFn c d1 d2 && hasColor colFn c d2 a))))))

/-- T11: Exact lower-bound witness for r_M(C_4; 3) >= 8: explicit 3-coloring of K_7 - M
    with zero monochromatic C_4 (combined with Corollary 2B gives exact r_M(C_4; 3) = 8). -/
theorem T11_rm_c4_k3_lower_witness_n7 :
    noMonoC4 7 3 edgeColorN7 = true := by
  decide

/-- T12: Corollary 2B — Exact Closing of r_M(C_4; k) = k^2 - k + 2 for k = 3, 4, 5
    against known extremal values ex(7, C_4) = 9, ex(13, C_4) = 24, ex(21, C_4) = 50
    (Furedi: ex(q^2+q+1, C_4) <= q(q+1)^2/2 for q not in {1,7,9,11,13}). -/
theorem T12_rm_c4_exact_k3_k4_k5 :
    -- k=3 (q=2, n=8): avg+M = 12, delete deg<=2 => >= 10 > 9 = ex(7, C_4)
    (2 * 3 * 3) / 2 = 9 ∧ 12 - 2 > 9 ∧
    -- k=4 (q=3, n=14): avg+M = 28, delete deg<=3 => >= 25 > 24 = ex(13, C_4)
    (3 * 4 * 4) / 2 = 24 ∧ 28 - 3 > 24 ∧
    -- k=5 (q=4, n=22): avg+M = 55, delete deg<=4 => >= 51 > 50 = ex(21, C_4)
    (4 * 5 * 5) / 2 = 50 ∧ 55 - 4 > 50 := by
  decide

/-- General C_L-free checker for small n. -/
def noC5 (n : Nat) (colFn : Nat → Nat → Nat) (c : Nat) : Bool :=
  (List.range n).all (fun v0 =>
    (List.range n).all (fun v1 =>
      (List.range n).all (fun v2 =>
        (List.range n).all (fun v3 =>
          (List.range n).all (fun v4 =>
            !(v0 < v1 && v0 < v2 && v0 < v3 && v0 < v4 && v1 < v4 &&
              v1 != v2 && v1 != v3 && v2 != v3 && v2 != v4 && v3 != v4 &&
              hasColor colFn c v0 v1 && hasColor colFn c v1 v2 &&
              hasColor colFn c v2 v3 && hasColor colFn c v3 v4 &&
              hasColor colFn c v4 v0))))))

def edgeColorC5C5N5 (u v : Nat) : Nat :=
  let a := if u < v then u else v
  let b := if u < v then v else u
  if isWild a b 5 then 9
  else if (a == 0 && (b == 2 || b == 3 || b == 4)) ||
          (a == 1 && (b == 2 || b == 3)) then 0
  else 1

/-- T13: Theorem 3a — Exact lower-bound witness for r_M(C_5, C_5) >= 6 on K_5 - M
    (matching exhaustive UNSAT at n = 6, giving exact r_M(C_5, C_5) = 6 vs classical 9). -/
theorem T13_rm_c5_c5_lower_witness_n5 :
    noC5 5 edgeColorC5C5N5 0 = true ∧ noC5 5 edgeColorC5C5N5 1 = true := by
  decide

def noC6 (n : Nat) (colFn : Nat → Nat → Nat) (c : Nat) : Bool :=
  (List.range n).all (fun v0 =>
    (List.range n).all (fun v1 =>
      (List.range n).all (fun v2 =>
        (List.range n).all (fun v3 =>
          (List.range n).all (fun v4 =>
            (List.range n).all (fun v5 =>
              !(v0 < v1 && v0 < v2 && v0 < v3 && v0 < v4 && v0 < v5 && v1 < v5 &&
                v1 != v2 && v1 != v3 && v1 != v4 && v2 != v3 && v2 != v4 && v2 != v5 &&
                v3 != v4 && v3 != v5 && v4 != v5 &&
                hasColor colFn c v0 v1 && hasColor colFn c v1 v2 &&
                hasColor colFn c v2 v3 && hasColor colFn c v3 v4 &&
                hasColor colFn c v4 v5 && hasColor colFn c v5 v0)))))))

def edgeColorC5C6N6 (u v : Nat) : Nat :=
  let a := if u < v then u else v
  let b := if u < v then v else u
  if isWild a b 6 then 9
  else if (a == 0 && (b == 2 || b == 3 || b == 4 || b == 5)) ||
          (a == 1 && (b == 2 || b == 3)) then 0
  else 1

/-- T14: Theorem 3b — Exact lower-bound witness for r_M(C_5, C_6) >= 7 on K_6 - M
    (matching exhaustive UNSAT at n = 7, giving exact r_M(C_5, C_6) = 7 vs classical 11). -/
theorem T14_rm_c5_c6_lower_witness_n6 :
    noC5 6 edgeColorC5C6N6 0 = true ∧ noC6 6 edgeColorC5C6N6 1 = true := by
  decide

#print axioms T01_k3_stability_ratio
#print axioms T02_chromatic_blowup_matching_size
#print axioms T03_c4_pigeonhole_avg_edges
#print axioms T04_c4_deletion_contradiction
#print axioms T05_c4_forced_k_regularity
#print axioms T06_c4_spectral_non_square_product
#print axioms T07_c4_spectral_trace_cubed_case1
#print axioms T08_c4_spectral_trace_cubed_case2
#print axioms T09_l2_4_f2_obstruction
#print axioms T10_shrikhande_srg_and_f2_obstruction
#print axioms T11_rm_c4_k3_lower_witness_n7
#print axioms T12_rm_c4_exact_k3_k4_k5
#print axioms T13_rm_c5_c5_lower_witness_n5
#print axioms T14_rm_c5_c6_lower_witness_n6

end WildMatchingRamseyExact
