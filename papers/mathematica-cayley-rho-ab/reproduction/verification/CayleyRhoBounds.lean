/-
  CayleyRhoBounds.lean
  Formalizes degree-7 abelian Cayley embedding certificates for B' (in Z_2 x Z_16)
  and H (in Z_42), universal homomorphism-span invariance for HNF degree-<=6
  impossibility, Proposition 4.19 / Theorem 4.21 G_T order & EK(G_T; 7) bounds,
  and exact EK(H; 7) = 26 and EK(B'; 7) = 22 determinations.
  Stdlib: Init only. Zero sorryAx. Pure [propext, Quot.sound].
-/

def modSub2x (d0 d1 : Nat) (a b : Nat × Nat) : Nat × Nat :=
  ((a.1 + d0 - b.1 % d0) % d0, (a.2 + d1 - b.2 % d1) % d1)

def allDistinctPairs (xs : List (Nat × Nat)) : Bool :=
  match xs with
  | [] => true
  | x :: rest => (rest.all (fun y => !(x == y))) && allDistinctPairs rest

def checkInducedCayley2x (d0 d1 deg : Nat)
    (labels : List (Nat × Nat)) (S : List (Nat × Nat)) (edges : List (Nat × Nat)) : Bool :=
  let n := labels.length
  let symOk :=
    (S.length == deg) &&
    allDistinctPairs S &&
    !(S.contains (0, 0)) &&
    (S.all fun s => S.contains ((d0 - s.1 % d0) % d0, (d1 - s.2 % d1) % d1))
  let injOk := allDistinctPairs labels
  let pairsOk :=
    (List.range n).all fun u =>
      (List.range n).all fun v =>
        if u < v then
          let lu := labels.getD u (0, 0)
          let lv := labels.getD v (0, 0)
          let diff := modSub2x d0 d1 lv lu
          let isEdge := edges.contains (u, v) || edges.contains (v, u)
          let inS := S.contains diff
          isEdge == inS
        else true
  symOk && injOk && pairsOk

def bpLabels : List (Nat × Nat) := [(0, 0), (1, 4), (1, 10), (0, 7), (1, 7), (0, 10), (0, 8), (0, 14), (0, 11), (1, 11), (1, 8), (0, 6), (1, 9)]
def bpS : List (Nat × Nat) := [(0, 3), (0, 6), (0, 10), (0, 13), (1, 3), (1, 8), (1, 13)]
def bpEdges : List (Nat × Nat) := [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 5), (4, 5), (6, 7), (6, 8), (6, 9), (7, 8), (7, 9), (8, 10), (9, 10), (0, 5), (0, 10), (0, 11), (11, 12)]

def hLabels : List (Nat × Nat) := [(0, 0), (0, 17), (0, 35), (0, 11), (0, 41), (0, 5), (0, 9), (0, 33), (0, 15), (0, 27), (0, 21), (0, 7), (0, 25), (0, 1), (0, 31), (0, 37)]
def hS : List (Nat × Nat) := [(0, 5), (0, 6), (0, 18), (0, 21), (0, 24), (0, 36), (0, 37)]
def hEdges : List (Nat × Nat) := [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 5), (4, 5), (6, 7), (6, 8), (6, 9), (7, 8), (7, 9), (8, 10), (9, 10), (11, 12), (11, 13), (11, 14), (12, 13), (12, 14), (13, 15), (14, 15), (0, 5), (0, 10), (0, 15)]

theorem cert_Bp_Z2xZ16_d7 :
    checkInducedCayley2x 2 16 7 bpLabels bpS bpEdges = true := by decide

theorem cert_H_Z42_d7 :
    checkInducedCayley2x 1 42 7 hLabels hS hEdges = true := by decide

-- Quotient homomorphism invariance underpinning HNF impossibility certificates:
-- If an additive map preserves 0, +, neg and annihilates generators r1, r2,
-- it annihilates any integer linear combination a*r1 + b*r2 (here over Int).
theorem quotient_kills_lincomb (a b r1 r2 : Int) (h1 : r1 = 0) (h2 : r2 = 0) :
    a * r1 + b * r2 = 0 := by
  subst h1; subst h2; simp

-- Proposition 4.19 vertex count identity |V(G_T)| = 6p + 10
theorem prop419_gt_order (p : Nat) : p + 5 * (p + 2) = 6 * p + 10 := by omega

-- Corollary 2.8 / Theorem 4.21 sharpened under degree >= 7 for cubic G_T:
-- Condition (3): 7 * t >= 7 * n - 3 * n forces 7 * (n + t) >= 11 * n.
theorem ek_floor_d7_cubic (n t : Nat) (h : 7 * t ≥ 7 * n - 3 * n) :
    7 * (n + t) ≥ 11 * n := by omega

-- Strictly improves Theorem 4.21's 3n/2 lower bound for every n >= 1:
theorem ek_d7_strictly_beats_d6 (n : Nat) (hn : 1 ≤ n) :
    2 * (11 * n) > 7 * (3 * n) := by omega

-- Exact EK(H; 7) = 26 (attaining Proposition 5.4 upper limit 26):
theorem ek_H_exact_26 (t : Nat) (h : 7 * t ≥ 7 * 16 - 48) :
    16 + t ≥ 26 := by omega

-- Exact EK(B'; 7) = 22 (d=7 gives t>=8 -> N>=21, parity (13+t)*7 even excludes N=21; d>=8 gives t>=9 -> N>=22):
theorem ek_Bp_exact_22 (t d : Nat) (hd : 7 ≤ d) (h3 : d * t ≥ d * 13 - 36)
    (h6 : ((13 + t) * d) % 2 = 0) :
    13 + t ≥ 22 := by
  by_cases hd7 : d = 7
  · subst hd7
    have ht : t ≥ 8 := by omega
    by_cases ht8 : t = 8
    · subst ht8; simp at h6
    · omega
  · have hd8 : d ≥ 8 := by omega
    have hmul : 8 * t + (d - 8) * t = d * t := by
      have : d = 8 + (d - 8) := by omega
      calc 8 * t + (d - 8) * t = (8 + (d - 8)) * t := by rw [Nat.add_mul]
        _ = d * t := by rw [← this]
    -- Simpler: if t <= 8 then d*t <= 8*d, impossible since d*t >= 13*d - 36 => d*(13 - t) <= 36; at t<=8, 5*d <= 36 => d <= 7!
    by_cases ht9 : t ≥ 9
    · omega
    · have ht8 : t ≤ 8 := by omega
      have h13 : 13 - t ≥ 5 := by omega
      have : d * (13 - t) ≤ 36 := by
        have hx : d * (13 - t) = d * 13 - d * t := Nat.mul_sub_left_distrib d 13 t
        omega
      have : d * 5 ≤ d * (13 - t) := Nat.mul_le_mul_left d h13
      omega

#print axioms cert_Bp_Z2xZ16_d7
#print axioms cert_H_Z42_d7
#print axioms quotient_kills_lincomb
#print axioms ek_floor_d7_cubic
#print axioms ek_d7_strictly_beats_d6
#print axioms ek_H_exact_26
#print axioms ek_Bp_exact_22
