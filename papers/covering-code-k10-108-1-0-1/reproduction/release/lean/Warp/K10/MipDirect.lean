import Mathlib

/-!
# Direct certificates on the covering rows of the 10-cube (soundness)

Words of length 10 are the naturals `0 ≤ x < 1024`; `hd` is the Hamming distance of their
ten low bits. `E` is the even-weight part of the half `x < 512`, `F` its complement.
For integer row weights `w ≥ 0` and `D > 0`, with `p j = ∑_{v ∈ B(j)} w v`,

  `bound A w D = D|A| + ∑_v w v (1 - |B(v) ∩ A|) + ∑_{j ∈ F} min 0 (D - p j)`

and every radius-one cover `C` with `C ∩ E = A` satisfies `bound A w D ≤ D |C|` (`sound`).
-/

namespace Warp.K10.Mip

open Finset

/-- Hamming distance of the ten low bits. -/
def hd (u v : ℕ) : ℕ := ((List.range 10).filter (fun i => u.testBit i ≠ v.testBit i)).length

lemma hd_comm (u v : ℕ) : hd u v = hd v u := by
  unfold hd; congr 1; apply List.filter_congr; intro i _; simp [ne_comm]

@[irreducible] def V : Finset ℕ := range 1024

/-- Closed radius-one ball inside the 10-cube. -/
def ball (v : ℕ) : Finset ℕ := V.filter (fun u => hd u v ≤ 1)

def isEven9 (x : ℕ) : Bool :=
  decide (x < 512) && (((List.range 9).filter (fun i => x.testBit i)).length % 2 == 0)

def E : Finset ℕ := V.filter (fun x => isEven9 x = true)
def F : Finset ℕ := V.filter (fun x => isEven9 x = false)

def p (w : ℕ → ℕ) (j : ℕ) : ℕ := ∑ v ∈ ball j, w v

def bound (A : Finset ℕ) (w : ℕ → ℕ) (D : ℕ) : ℤ :=
  (D : ℤ) * A.card + ∑ v ∈ V, (w v : ℤ) * (1 - ((ball v ∩ A).card : ℤ))
    + ∑ j ∈ F, min 0 ((D : ℤ) - p w j)

lemma mem_ball_symm {u v : ℕ} (hu : u ∈ V) (hv : v ∈ V) : u ∈ ball v ↔ v ∈ ball u := by
  simp [ball, hu, hv, hd_comm]

/-- Exchange of summation: rows weighted by how many points of `S` they contain. -/
lemma swap (w : ℕ → ℕ) (S : Finset ℕ) (hS : S ⊆ V) :
    ∑ v ∈ V, (w v : ℤ) * ((ball v ∩ S).card : ℤ) = ∑ j ∈ S, (p w j : ℤ) := by
  have h1 : ∀ v ∈ V, (w v : ℤ) * ((ball v ∩ S).card : ℤ)
      = ∑ j ∈ S, if j ∈ ball v then (w v : ℤ) else 0 := by
    intro v _
    rw [← Finset.sum_filter, Finset.sum_const, Finset.filter_mem_eq_inter, nsmul_eq_mul,
      Finset.inter_comm S (ball v)]
    ring
  rw [Finset.sum_congr rfl h1, Finset.sum_comm]
  refine Finset.sum_congr rfl (fun j hj => ?_)
  have hjV := hS hj
  unfold p
  push_cast
  rw [← Finset.sum_filter]
  refine Finset.sum_congr ?_ (fun _ _ => rfl)
  ext v
  simp only [Finset.mem_filter]
  constructor
  · rintro ⟨hv, hjv⟩; exact (mem_ball_symm hjV hv).mp hjv
  · intro hv
    have hvV : v ∈ V := (Finset.mem_filter.mp hv).1
    exact ⟨hvV, (mem_ball_symm hjV hvV).mpr hv⟩

theorem sound (C A : Finset ℕ) (w : ℕ → ℕ) (D : ℕ) (hC : C ⊆ V)
    (hcov : ∀ v ∈ V, (ball v ∩ C).Nonempty) (hA : C ∩ E = A) :
    bound A w D ≤ (D : ℤ) * C.card := by
  have hAC : A ⊆ C := by rw [← hA]; exact Finset.inter_subset_left
  have hAV : A ⊆ V := hAC.trans hC
  -- every row is covered
  have hcov' : ∑ v ∈ V, (w v : ℤ) ≤ ∑ v ∈ V, (w v : ℤ) * ((ball v ∩ C).card : ℤ) := by
    refine Finset.sum_le_sum (fun v hv => ?_)
    have : (1 : ℤ) ≤ ((ball v ∩ C).card : ℤ) := by
      exact_mod_cast Finset.card_pos.mpr (hcov v hv)
    nlinarith [(Int.natCast_nonneg (w v))]
  rw [swap w C hC] at hcov'
  -- split C = A ∪ (C \ A)
  have hsplit : ∑ j ∈ C, (p w j : ℤ) = ∑ j ∈ A, (p w j : ℤ) + ∑ j ∈ C \ A, (p w j : ℤ) := by
    rw [add_comm, Finset.sum_sdiff hAC]
  have hCA_F : C \ A ⊆ F := by
    intro j hj
    obtain ⟨hjC, hjA⟩ := Finset.mem_sdiff.mp hj
    have hjV := hC hjC
    simp only [F, Finset.mem_filter]
    refine ⟨hjV, ?_⟩
    by_contra hne
    have hev : isEven9 j = true := by simpa using hne
    exact hjA (hA ▸ Finset.mem_inter.mpr ⟨hjC, Finset.mem_filter.mpr ⟨hjV, hev⟩⟩)
  -- a free centre costs D minus its (nonpositive) slack
  have hfree : ∑ j ∈ C \ A, (p w j : ℤ)
      ≤ (D : ℤ) * (C \ A).card - ∑ j ∈ F, min 0 ((D : ℤ) - p w j) := by
    have h1 : ∑ j ∈ C \ A, (p w j : ℤ) ≤ ∑ j ∈ C \ A, ((D : ℤ) - min 0 ((D : ℤ) - p w j)) :=
      Finset.sum_le_sum (fun j _ => by have := min_le_right (0 : ℤ) ((D : ℤ) - p w j); linarith)
    have h2 : ∑ j ∈ F, min 0 ((D : ℤ) - p w j) ≤ ∑ j ∈ C \ A, min 0 ((D : ℤ) - p w j) :=
      Finset.sum_le_sum_of_subset_of_nonpos hCA_F (fun j _ _ => min_le_left _ _)
    rw [Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul] at h1
    linarith [h1, h2, mul_comm ((C \ A).card : ℤ) (D : ℤ)]
  have hcard : (C.card : ℤ) = A.card + (C \ A).card := by
    rw [← Finset.card_sdiff_add_card_eq_card hAC]; push_cast; ring
  have hrow : ∑ v ∈ V, (w v : ℤ) * (1 - ((ball v ∩ A).card : ℤ))
      = ∑ v ∈ V, (w v : ℤ) - ∑ j ∈ A, (p w j : ℤ) := by
    rw [← swap w A hAV, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl (fun v _ => by ring)
  unfold bound
  rw [hrow, hcard]
  nlinarith [hcov', hsplit, hfree]

/-- A certificate: section `A`, row weights `ws` (row index, weight), denominator `D`, value `N`. -/
structure Cert where
  A : List ℕ
  ws : List (ℕ × ℕ)
  D : ℕ
  N : ℤ

def Cert.w (c : Cert) (v : ℕ) : ℕ := (c.ws.lookup v).getD 0

/-- What is computed for each certificate. -/
def Cert.ok (c : Cert) : Bool :=
  decide (0 < c.D) && decide (bound c.A.toFinset c.w c.D = c.N) && decide ((107 : ℤ) * c.D < c.N)

/-- If a certificate passes, every radius-one cover of the 10-cube whose centres in `E`
are exactly `A` has more than 107 words. -/
theorem Cert.exclude (c : Cert) (h : c.ok = true) (C : Finset ℕ) (hC : C ⊆ V)
    (hcov : ∀ v ∈ V, (ball v ∩ C).Nonempty) (hA : C ∩ E = c.A.toFinset) : 107 < C.card := by
  simp only [Cert.ok, Bool.and_eq_true, decide_eq_true_eq] at h
  obtain ⟨⟨hD, hN⟩, hlt⟩ := h
  have hs := sound C c.A.toFinset c.w c.D hC hcov hA
  rw [hN] at hs
  have hD' : (0 : ℤ) < c.D := by exact_mod_cast hD
  by_contra hle
  rw [not_lt] at hle
  have : (c.D : ℤ) * C.card ≤ (c.D : ℤ) * 107 := by
    exact mul_le_mul_of_nonneg_left (by exact_mod_cast hle) hD'.le
  linarith

end Warp.K10.Mip
