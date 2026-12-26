/-
  Non7EntropicIdentities.lean — Companion Lean 4 file (pure Init, 0 imports).
  Covers finite identities only (generalized associativity isotopy for M(K_4),
  Cauchy Z_7 rigidity, non-Pappus K != 0 mod 7, and T_8 determinant mod 7 vs mod 3).
-/

namespace Non7EntropicIdentities


/-! ## Section 1: Generalized Associativity (Aczel-Belousov Isotopy for M(K_4)) -/

structure Quasigroup (Q : Type) where
  op : Q → Q → Q
  ldiv : Q → Q → Q
  rdiv : Q → Q → Q
  op_ldiv : ∀ a b, op a (ldiv a b) = b
  ldiv_op : ∀ a b, ldiv a (op a b) = b
  op_rdiv : ∀ a b, op (rdiv a b) b = a
  rdiv_op : ∀ a b, rdiv (op a b) b = a

structure MK4System (Q : Type) where
  e : Q
  f1 : Quasigroup Q
  f2 : Quasigroup Q
  f3 : Quasigroup Q
  f4 : Quasigroup Q
  gen_assoc : ∀ x y z, f3.op x (f2.op y z) = f4.op (f1.op x y) z

def MK4System.L {Q : Type} (S : MK4System Q) (x : Q) : Q :=
  S.f3.op x (S.f2.op S.e S.e)

def MK4System.Linv {Q : Type} (S : MK4System Q) (u : Q) : Q :=
  S.f3.rdiv u (S.f2.op S.e S.e)

def MK4System.R {Q : Type} (S : MK4System Q) (z : Q) : Q :=
  S.f4.op (S.f1.op S.e S.e) z

def MK4System.Rinv {Q : Type} (S : MK4System Q) (v : Q) : Q :=
  S.f4.ldiv (S.f1.op S.e S.e) v

def MK4System.idElem {Q : Type} (S : MK4System Q) : Q :=
  S.f3.op S.e (S.f2.op S.e S.e)

def MK4System.mul {Q : Type} (S : MK4System Q) (u v : Q) : Q :=
  S.f4.op (S.f1.op (S.Linv u) S.e) (S.Rinv v)

theorem MK4System.L_Linv {Q : Type} (S : MK4System Q) (u : Q) :
    S.L (S.Linv u) = u := S.f3.op_rdiv u (S.f2.op S.e S.e)

theorem MK4System.Linv_L {Q : Type} (S : MK4System Q) (x : Q) :
    S.Linv (S.L x) = x := S.f3.rdiv_op x (S.f2.op S.e S.e)

theorem MK4System.R_Rinv {Q : Type} (S : MK4System Q) (v : Q) :
    S.R (S.Rinv v) = v := S.f4.op_ldiv (S.f1.op S.e S.e) v

theorem MK4System.Rinv_R {Q : Type} (S : MK4System Q) (z : Q) :
    S.Rinv (S.R z) = z := S.f4.ldiv_op (S.f1.op S.e S.e) z

theorem MK4System.L_eq_f4 {Q : Type} (S : MK4System Q) (x : Q) :
    S.L x = S.f4.op (S.f1.op x S.e) S.e := S.gen_assoc x S.e S.e

theorem MK4System.R_eq_f3 {Q : Type} (S : MK4System Q) (z : Q) :
    S.R z = S.f3.op S.e (S.f2.op S.e z) := (S.gen_assoc S.e S.e z).symm

theorem MK4System.mul_id_right {Q : Type} (S : MK4System Q) (u : Q) :
    S.mul u S.idElem = u := by
  unfold MK4System.mul MK4System.idElem
  have hrid : S.R S.e = S.f3.op S.e (S.f2.op S.e S.e) := S.R_eq_f3 S.e
  rw [← hrid, S.Rinv_R, ← S.L_eq_f4, S.L_Linv]

theorem MK4System.mul_id_left {Q : Type} (S : MK4System Q) (v : Q) :
    S.mul S.idElem v = v := by
  unfold MK4System.mul MK4System.idElem
  have hlid : S.L S.e = S.f3.op S.e (S.f2.op S.e S.e) := rfl
  rw [← hlid, S.Linv_L]
  exact S.R_Rinv v

theorem MK4System.f3_f2_eq_mul {Q : Type} (S : MK4System Q) (x z : Q) :
    S.f3.op x (S.f2.op S.e z) = S.mul (S.L x) (S.R z) := by
  unfold MK4System.mul
  rw [S.Linv_L, S.Rinv_R]
  exact S.gen_assoc x S.e z

def MK4System.M {Q : Type} (S : MK4System Q) (y : Q) : Q :=
  S.f3.op S.e (S.f2.op y S.e)

theorem MK4System.f1_reduces {Q : Type} (S : MK4System Q) (x y : Q) :
    S.f4.op (S.f1.op x y) S.e = S.mul (S.L x) (S.M y) := by
  let z := S.f2.ldiv S.e (S.f2.op y S.e)
  have hz : S.f2.op S.e z = S.f2.op y S.e := S.f2.op_ldiv S.e (S.f2.op y S.e)
  have hM : S.R z = S.M y := by rw [S.R_eq_f3, hz]; rfl
  calc S.f4.op (S.f1.op x y) S.e
      = S.f3.op x (S.f2.op y S.e) := (S.gen_assoc x y S.e).symm
    _ = S.f3.op x (S.f2.op S.e z) := by rw [hz]
    _ = S.mul (S.L x) (S.R z) := S.f3_f2_eq_mul x z
    _ = S.mul (S.L x) (S.M y) := by rw [hM]

theorem MK4System.f2_reduces {Q : Type} (S : MK4System Q) (y z : Q) :
    S.f3.op S.e (S.f2.op y z) = S.mul (S.M y) (S.R z) := by
  let x := S.f1.rdiv (S.f1.op S.e y) S.e
  have hx : S.f1.op x S.e = S.f1.op S.e y := S.f1.op_rdiv (S.f1.op S.e y) S.e
  have hM : S.L x = S.M y := by
    rw [S.L_eq_f4, hx]
    exact (S.gen_assoc S.e y S.e).symm
  calc S.f3.op S.e (S.f2.op y z)
      = S.f4.op (S.f1.op S.e y) z := S.gen_assoc S.e y z
    _ = S.f4.op (S.f1.op x S.e) z := by rw [hx]
    _ = S.f3.op x (S.f2.op S.e z) := (S.gen_assoc x S.e z).symm
    _ = S.mul (S.L x) (S.R z) := S.f3_f2_eq_mul x z
    _ = S.mul (S.M y) (S.R z) := by rw [hM]

theorem MK4System.mul_assoc {Q : Type} (S : MK4System Q) (u v w : Q) :
    S.mul (S.mul u v) w = S.mul u (S.mul v w) := by
  let x := S.Linv u
  let z := S.Rinv w
  let y := S.f2.rdiv (S.f3.ldiv S.e v) S.e
  have hx : S.L x = u := S.L_Linv u
  have hz : S.R z = w := S.R_Rinv w
  have hy : S.M y = v := by unfold MK4System.M; rw [S.f2.op_rdiv, S.f3.op_ldiv]
  let x' := S.f1.rdiv (S.f1.op x y) S.e
  have hx' : S.f1.op x' S.e = S.f1.op x y := S.f1.op_rdiv (S.f1.op x y) S.e
  have hLx' : S.L x' = S.mul u v := by rw [S.L_eq_f4, hx', S.f1_reduces, hx, hy]
  let z' := S.f2.ldiv S.e (S.f2.op y z)
  have hz' : S.f2.op S.e z' = S.f2.op y z := S.f2.op_ldiv S.e (S.f2.op y z)
  have hRz' : S.R z' = S.mul v w := by rw [S.R_eq_f3, hz', S.f2_reduces, hy, hz]
  calc S.mul (S.mul u v) w
      = S.mul (S.L x') (S.R z) := by rw [hLx', hz]
    _ = S.f3.op x' (S.f2.op S.e z) := (S.f3_f2_eq_mul x' z).symm
    _ = S.f4.op (S.f1.op x' S.e) z := S.gen_assoc x' S.e z
    _ = S.f4.op (S.f1.op x y) z := by rw [hx']
    _ = S.f3.op x (S.f2.op y z) := (S.gen_assoc x y z).symm
    _ = S.f3.op x (S.f2.op S.e z') := by rw [hz']
    _ = S.mul (S.L x) (S.R z') := S.f3_f2_eq_mul x z'
    _ = S.mul u (S.mul v w) := by rw [hx, hRz']

/-! ## Section 2: Universal Cauchy Linearity on Z_7 (Zero Bijection Enumeration Needed!) -/

/-- Every additive map g : Fin 7 → Fin 7 is strictly F_7-linear: g(x) = (g(1) * x) mod 7. -/
theorem cauchy_z7_universal (g : Fin 7 → Fin 7)
    (hadd : ∀ x y : Fin 7, (g ⟨(x.val + y.val) % 7, by omega⟩).val = ((g x).val + (g y).val) % 7) :
    ∀ x : Fin 7, (g x).val = ((g ⟨1, by decide⟩).val * x.val) % 7 := by
  have h0 : (g ⟨0, by decide⟩).val = 0 := by
    have h00 := hadd ⟨0, by decide⟩ ⟨0, by decide⟩
    have hlt := (g ⟨0, by decide⟩).isLt
    change (g ⟨0, by decide⟩).val = ((g ⟨0, by decide⟩).val + (g ⟨0, by decide⟩).val) % 7 at h00
    omega
  have h1 : (g ⟨1, by decide⟩).val = ((g ⟨1, by decide⟩).val * 1) % 7 := by
    have hlt := (g ⟨1, by decide⟩).isLt; omega
  have h2 : (g ⟨2, by decide⟩).val = ((g ⟨1, by decide⟩).val * 2) % 7 := by
    have h := hadd ⟨1, by decide⟩ ⟨1, by decide⟩
    change (g ⟨2, by decide⟩).val = ((g ⟨1, by decide⟩).val + (g ⟨1, by decide⟩).val) % 7 at h
    omega
  have h3 : (g ⟨3, by decide⟩).val = ((g ⟨1, by decide⟩).val * 3) % 7 := by
    have h := hadd ⟨2, by decide⟩ ⟨1, by decide⟩
    change (g ⟨3, by decide⟩).val = ((g ⟨2, by decide⟩).val + (g ⟨1, by decide⟩).val) % 7 at h
    omega
  have h4 : (g ⟨4, by decide⟩).val = ((g ⟨1, by decide⟩).val * 4) % 7 := by
    have h := hadd ⟨3, by decide⟩ ⟨1, by decide⟩
    change (g ⟨4, by decide⟩).val = ((g ⟨3, by decide⟩).val + (g ⟨1, by decide⟩).val) % 7 at h
    omega
  have h5 : (g ⟨5, by decide⟩).val = ((g ⟨1, by decide⟩).val * 5) % 7 := by
    have h := hadd ⟨4, by decide⟩ ⟨1, by decide⟩
    change (g ⟨5, by decide⟩).val = ((g ⟨4, by decide⟩).val + (g ⟨1, by decide⟩).val) % 7 at h
    omega
  have h6 : (g ⟨6, by decide⟩).val = ((g ⟨1, by decide⟩).val * 6) % 7 := by
    have h := hadd ⟨5, by decide⟩ ⟨1, by decide⟩
    change (g ⟨6, by decide⟩).val = ((g ⟨5, by decide⟩).val + (g ⟨1, by decide⟩).val) % 7 at h
    omega
  intro ⟨v, hv⟩
  match v, hv with
  | 0, _ => simpa using h0
  | 1, _ => exact h1
  | 2, _ => exact h2
  | 3, _ => exact h3
  | 4, _ => exact h4
  | 5, _ => exact h5
  | 6, _ => exact h6

/-! ## Section 3: Non-Pappus Fiber-Gluing Invariant K != 0 mod 7 (60/60) vs Pappus K = 0 (20/20) -/

def inv7 (a : Nat) : Nat := (a % 7) ^ 5 % 7

theorem inv7_mul_self : ∀ a : Fin 7, a.val ≠ 0 → (a.val * inv7 a.val) % 7 = 1 := by
  decide

/-- Exact fiber-gluing invariant K = 1 - a8/(a8-1) - 1/(1-a7) mod 7 = (a7-a8)/((a8-1)(1-a7)) mod 7. -/
def nonpappusK (a7 a8 : Nat) : Nat :=
  (7 + 7 + 1 - (a8 * inv7 ((a8 + 6) % 7)) % 7 - inv7 ((1 + 7 - a7 % 7) % 7)) % 7

def nonpappusKClosed (a7 a8 : Nat) : Nat :=
  (((a7 + 7 - a8 % 7) % 7) * inv7 (((a8 + 6) % 7 * ((1 + 7 - a7 % 7) % 7)) % 7)) % 7

theorem nonpappus_K_identity_and_nonzero :
    ∀ a5 a7 a8 : Fin 7,
      2 ≤ a5.val → 2 ≤ a7.val → 2 ≤ a8.val →
      a5 ≠ a7 → a5 ≠ a8 → a7 ≠ a8 →
      nonpappusK a7.val a8.val = nonpappusKClosed a7.val a8.val ∧
      nonpappusK a7.val a8.val ≠ 0 := by
  decide

/-- Positive control: Pappus (a7 = a8) has K = 0 mod 7 for all 20 valid pairs. -/
theorem pappus_K_zero_all :
    ∀ a5 a7 : Fin 7,
      2 ≤ a5.val → 2 ≤ a7.val → a5 ≠ a7 →
      nonpappusK a7.val a7.val = 0 := by
  decide

/-- Line (0,5,7) affine lock: pi((d*x + w) % 7) = (delta*x + pi(w)) % 7 holds for all 252 (d, delta, s0). -/
theorem affine_lock_252 :
    ∀ d delta s0 x w : Fin 7,
      d.val ≠ 0 → delta.val ≠ 0 →
      let q := (delta.val * inv7 d.val) % 7
      (q * ((d.val * x.val + w.val) % 7) + s0.val) % 7 =
      (delta.val * x.val + (q * w.val + s0.val) % 7) % 7 := by
  decide

/-! ## Section 4: Char-2 (F_7, F_7^*), Char-3 (T_8), and Algebraic (M(i), M(phi)) Obstructions -/

theorem two_mul_eq_zero_iff_fin7 :
    ∀ y : Fin 7, (2 * y.val) % 7 = 0 ↔ y.val = 0 := by
  decide

theorem fano_no_uniform_linear_fin7 :
    ¬ (∃ f : Fin 7 → Fin 7 → Fin 7,
      (∀ x y z : Fin 7, f x z = f ⟨(x.val + y.val) % 7, by omega⟩ ⟨(y.val + z.val) % 7, by omega⟩) ∧
      f ⟨0, by decide⟩ ⟨0, by decide⟩ ≠ f ⟨1, by decide⟩ ⟨1, by decide⟩) := by
  rintro ⟨f, hlin, hne⟩
  exact hne (hlin ⟨0, by decide⟩ ⟨1, by decide⟩ ⟨0, by decide⟩)

theorem dual_fano_obstruction_fin7 :
    ¬ (∃ g : Fin 7 → Fin 7 → Fin 7 → Fin 7,
      ∀ a b c d : Fin 7,
        g b ⟨(a.val + b.val + d.val) % 7, by omega⟩ ⟨(a.val + b.val + c.val) % 7, by omega⟩
          = ⟨(b.val + c.val + d.val) % 7, by omega⟩) := by
  rintro ⟨g, hg⟩
  have h1 := hg ⟨0, by decide⟩ ⟨0, by decide⟩ ⟨0, by decide⟩ ⟨0, by decide⟩
  have h2 := hg ⟨1, by decide⟩ ⟨0, by decide⟩ ⟨6, by decide⟩ ⟨6, by decide⟩
  have h3 : (⟨0, by decide⟩ : Fin 7) = ⟨5, by decide⟩ := Eq.trans h1.symm h2
  exact absurd h3 (by decide)

theorem qnr_neg_one_fin7 : ∀ x : Fin 7, (x.val * x.val) % 7 ≠ 6 := by decide
theorem qnr_five_fin7 : ∀ x : Fin 7, (x.val * x.val) % 7 ≠ 5 := by decide

theorem mi_poly_no_root_fin7 :
    ∀ lam : Fin 7, (2 * lam.val * lam.val + 2 * lam.val + 1) % 7 ≠ 0 := by decide

theorem mphi_poly_no_root_fin7 :
    ∀ lam : Fin 7, (lam.val * lam.val + 6 * lam.val + 6) % 7 ≠ 0 := by decide

/-- T_8 characteristic-3 vs characteristic-7 obstruction:
    det(J_4 - I_4) = -3 vanishes mod 3 (T_8 realizable over F_3) but is 4 != 0 mod 7. -/
theorem t8_char3_vs_char7 :
    ((-3 : Int) % 3 = 0) ∧ ((-3 : Int) % 7 ≠ 0) ∧
    (∀ y : Fin 7, (3 * y.val) % 7 = 0 ↔ y.val = 0) := by
  decide

theorem fano_positive_control_fin2 :
    ∀ x y z : Fin 2,
      (x.val + z.val) % 2 = ((x.val + y.val) % 2 + (y.val + z.val) % 2) % 2 ∧
      (x.val + z.val) % 2 = (y.val + (x.val + y.val + z.val) % 2) % 2 := by
  decide

theorem dual_fano_positive_control_fin2 :
    ∀ a b c d : Fin 2,
      (b.val + ((a.val + b.val + d.val) % 2) + ((a.val + b.val + c.val) % 2)) % 2
        = (b.val + c.val + d.val) % 2 := by
  decide

#print axioms MK4System.mul_assoc
#print axioms cauchy_z7_universal
#print axioms nonpappus_K_identity_and_nonzero
#print axioms pappus_K_zero_all
#print axioms affine_lock_252
#print axioms fano_no_uniform_linear_fin7
#print axioms dual_fano_obstruction_fin7
#print axioms mi_poly_no_root_fin7
#print axioms mphi_poly_no_root_fin7
#print axioms t8_char3_vs_char7

end Non7EntropicIdentities
