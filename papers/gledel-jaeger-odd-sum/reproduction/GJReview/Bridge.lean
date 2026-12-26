import GJReview.Statement
import GJReview.OddFull

/-!
  # From `Resolves` to the metric dimension

  The vertices of `K_a □ K_b □ K_c` are the legal words, and the distance between two vertices of a
  Cartesian product of complete graphs is the number of coordinates in which they differ (Hamming
  distance). This file states that distance, proves `score q x + hamming q x = 3`, shows that
  "distinct legal secrets have distinct distance vectors" is the same as `Resolves`, and restates
  Theorem 2 for resolving sets (lists without repetition) and for the metric dimension.
  Core Lean 4 only.
-/

namespace GJReview
namespace Bridge

/-- Hamming distance on three coordinates. -/
def hamming (q x : Word) : Nat :=
  (if q.1 = x.1 then 0 else 1) + (if q.2.1 = x.2.1 then 0 else 1) +
    (if q.2.2 = x.2.2 then 0 else 1)

theorem score_add_hamming (q x : Word) : score q x + hamming q x = 3 := by
  unfold score hamming
  by_cases h1 : q.1 = x.1 <;> by_cases h2 : q.2.1 = x.2.1 <;> by_cases h3 : q.2.2 = x.2.2 <;>
    simp [h1, h2, h3]

/-- Distance vector of a vertex `x` to the list `qs`. -/
def distances (qs : List Word) (x : Word) : List Nat := qs.map (fun q => hamming q x)

/-- `qs` resolves the graph: its vertices are legal and distinct legal vertices have distinct
    distance vectors. -/
def ResolvesG (a b c : Nat) (qs : List Word) : Prop :=
  (∀ q ∈ qs, Legal a b c q) ∧
    ∀ x y, Legal a b c x → Legal a b c y → distances qs x = distances qs y → x = y

theorem answers_eq_iff (qs : List Word) (x y : Word) :
    answers qs x = answers qs y ↔ distances qs x = distances qs y := by
  induction qs with
  | nil => simp [answers, distances]
  | cons q t ih =>
    simp only [answers, distances, List.map_cons, List.cons.injEq] at *
    have hx := score_add_hamming q x
    have hy := score_add_hamming q y
    constructor
    · rintro ⟨h1, h2⟩; exact ⟨by omega, ih.mp h2⟩
    · rintro ⟨h1, h2⟩; exact ⟨by omega, ih.mpr h2⟩

theorem resolvesG_iff (a b c : Nat) (qs : List Word) : ResolvesG a b c qs ↔ Resolves a b c qs := by
  constructor
  · rintro ⟨hl, hs⟩
    exact ⟨hl, fun x y hx hy h => hs x y hx hy ((answers_eq_iff qs x y).mp h)⟩
  · rintro ⟨hl, hs⟩
    exact ⟨hl, fun x y hx hy h => hs x y hx hy ((answers_eq_iff qs x y).mpr h)⟩

/-- `k` is the metric dimension of `K_a □ K_b □ K_c`: some resolving set of `k` vertices exists
    (a list without repetition), and every resolving set has at least `k` vertices. -/
def IsMetricDim (a b c k : Nat) : Prop :=
  (∃ qs : List Word, qs.Nodup ∧ qs.length = k ∧ ResolvesG a b c qs) ∧
    ∀ qs : List Word, qs.Nodup → ResolvesG a b c qs → k ≤ qs.length

/-- Theorem 2 for resolving sets of the graph. -/
theorem odd_lower_sets (a b c : Nat) (ha : 1 ≤ a) (hb : 1 ≤ b) (hc : 1 ≤ c)
    (hodd : (a + b + c) % 2 = 1) (h5 : 5 ≤ a + b + c) (qs : List Word)
    (hR : ResolvesG a b c qs) : (a + b + c) / 2 ≤ qs.length :=
  OddFull.odd_lower a b c ha hb hc hodd h5 qs ((resolvesG_iff a b c qs).mp hR)

/-- Theorem 2 as stated in the paper: `f(a,b,c) ≥ ⌊s/2⌋`. -/
theorem odd_metric_dim (a b c k : Nat) (ha : 1 ≤ a) (hb : 1 ≤ b) (hc : 1 ≤ c)
    (hodd : (a + b + c) % 2 = 1) (h5 : 5 ≤ a + b + c) (h : IsMetricDim a b c k) :
    (a + b + c) / 2 ≤ k := by
  obtain ⟨⟨qs, _, hlen, hR⟩, _⟩ := h
  rw [← hlen]
  exact odd_lower_sets a b c ha hb hc hodd h5 qs hR

end Bridge
end GJReview
