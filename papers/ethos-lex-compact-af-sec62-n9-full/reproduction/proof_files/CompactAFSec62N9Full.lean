/-!
Pure Lean 4 (Init-only, 0 sorryAx) formalization for `COMPACT_AF_SEC62_N9`:
  Convention: `att u` encodes the OUTGOING attack bitmask of argument `u`, i.e.,
    `afAtt att u v = bitHas (att u) v` means `u` attacks `v`.
  1. Compact AF structural collapse, canonical symmetric completion (`canonical_sym_soundness`).
  2. Constructive `1-Blocker` Dual-Obstruction Theorems (`one_blocker_not_stb` and `one_blocker_not_stg`):
     If `E in S`, `b < n` (`b not in E`) belongs to some extension in `S` (`coOccur fam b b`),
     and `b` shares a co-occurring extension in `S` with every `u in E`,
     then for ANY AF `att` (no global loopless assumption needed!) satisfying `S subseteq cf(att)`,
     `E not in stb(att)` AND `E not in stg(att)` (`E union {b}` is cf in `att` and strictly range-dominates `E`).
  3. Kernel-checked `n = 9` minimal separation witnesses (`F_prf9_t5`, `F_prf9_t4`, `F_prf9_t2`),
     proving `Sigma^prf_CAF(9) != Sigma^stb_CAF(9)` (sharp minimum order `n_min = 9`) and `fam not in Sigma^stg_CAF(9)`.
-/

namespace CompactAFSec62N9

def bitHas (mask v : Nat) : Bool :=
  mask.testBit v

def setBit (mask v : Nat) : Nat :=
  mask ||| (1 <<< v)

/-- `afAtt att u v = true` iff argument `u` attacks argument `v` (outgoing bitmask convention). -/
def afAtt (att : Nat -> Nat) (u v : Nat) : Bool :=
  bitHas (att u) v

def checkCF (n : Nat) (att : Nat -> Nat) (s : Nat) : Bool :=
  (List.range n).all fun u =>
    if bitHas s u then
      (List.range n).all fun v =>
        if bitHas s v then !(afAtt att u v) else true
    else true

def afRange (n : Nat) (att : Nat -> Nat) (s : Nat) (b : Nat) : Bool :=
  bitHas s b || (List.range n).any fun u => bitHas s u && afAtt att u b

def checkStb (n : Nat) (att : Nat -> Nat) (s : Nat) : Bool :=
  checkCF n att s &&
  (List.range n).all fun b => afRange n att s b

def checkAdm (n : Nat) (att : Nat -> Nat) (s : Nat) : Bool :=
  checkCF n att s &&
  (List.range n).all fun b =>
    if (List.range n).any fun u => bitHas s u && afAtt att b u then
      (List.range n).any fun u => bitHas s u && afAtt att u b
    else true

def isSubMask (n : Nat) (a b : Nat) : Bool :=
  (List.range n).all fun v => if bitHas a v then bitHas b v else true

def checkPrf (n : Nat) (att : Nat -> Nat) (s : Nat) : Bool :=
  checkAdm n att s &&
  (List.range (1 <<< n)).all fun t =>
    if t != s && isSubMask n s t then !(checkAdm n att t) else true

def checkStg (n : Nat) (att : Nat -> Nat) (s : Nat) : Bool :=
  checkCF n att s &&
  (List.range (1 <<< n)).all fun t =>
    if checkCF n att t then
      let subRng := (List.range n).all fun b =>
        if afRange n att s b then afRange n att t b else true
      let sameRng := (List.range n).all fun b =>
        afRange n att s b == afRange n att t b
      !(subRng && !sameRng)
    else true

def listMemNat (xs : List Nat) (x : Nat) : Bool :=
  xs.any (fun y => y == x)

def coOccur (fam : List Nat) (u v : Nat) : Bool :=
  fam.any fun E => bitHas E u && bitHas E v

def oneBlocker (n : Nat) (fam : List Nat) (E b : Nat) : Bool :=
  decide (b < n) &&
  listMemNat fam E &&
  !(bitHas E b) &&
  coOccur fam b b &&
  (List.range n).all fun u => if bitHas E u then coOccur fam u b else true

theorem bitHas_setBit_self (m b : Nat) : bitHas (setBit m b) b = true := by
  simp [bitHas, setBit, Nat.testBit_or, Nat.testBit_shiftLeft]

theorem bitHas_setBit_of_bitHas (m b u : Nat) (hu : bitHas m u = true) :
    bitHas (setBit m b) u = true := by
  simp only [bitHas, setBit, Nat.testBit_or, Bool.or_eq_true]
  exact Or.inl hu

theorem bitHas_setBit_cases (m b v : Nat) (hv : bitHas (setBit m b) v = true) :
    bitHas m v = true ∨ v = b := by
  by_cases hvb : v = b
  · exact Or.inr hvb
  · left
    simp only [bitHas, setBit, Nat.testBit_or, Nat.testBit_shiftLeft, Bool.or_eq_true,
      Bool.and_eq_true, decide_eq_true_eq] at hv
    rcases hv with h | ⟨hle, htb⟩
    · exact h
    · exfalso
      have hpos : 0 < v - b := by omega
      have hpow : 1 < 2 ^ (v - b) := by
        calc 1 = 2 ^ 0 := by decide
          _ < 2 ^ (v - b) := Nat.pow_lt_pow_right (by decide) hpos
      have hdiv : 1 / 2 ^ (v - b) = 0 := Nat.div_eq_of_lt hpow
      have hfalse : Nat.testBit 1 (v - b) = false := by
        simp [Nat.testBit_eq_decide_div_mod_eq, hdiv]
      rw [hfalse] at htb
      cases htb

theorem setBit_lt_shiftLeft (E b n : Nat) (hE : E < 1 <<< n) (hb : b < n) :
    setBit E b < 1 <<< n := by
  have h1 : (1 <<< n) = 2 ^ n := by rw [Nat.shiftLeft_eq, Nat.one_mul]
  have h2 : (1 <<< b) = 2 ^ b := by rw [Nat.shiftLeft_eq, Nat.one_mul]
  have hlt : 1 <<< b < 1 <<< n := by
    rw [h1, h2]
    exact Nat.pow_lt_pow_right (by decide) hb
  rw [h1] at hE hlt ⊢
  exact Nat.or_lt_two_pow hE hlt

theorem coOccur_symm (fam : List Nat) (u v : Nat) (h : coOccur fam u v = true) :
    coOccur fam v u = true := by
  simp only [coOccur, List.any_eq_true, Bool.and_eq_true] at h ⊢
  rcases h with ⟨E, hmem, hu, hv⟩
  exact ⟨E, hmem, hv, hu⟩

theorem no_edge_of_coOccur (n : Nat) (att : Nat -> Nat) (fam : List Nat)
    (hcf : ∀ E, listMemNat fam E = true -> checkCF n att E = true)
    (u v : Nat) (hu : u < n) (hv : v < n) (hco : coOccur fam u v = true) :
    afAtt att u v = false := by
  simp only [coOccur, List.any_eq_true, Bool.and_eq_true] at hco
  rcases hco with ⟨E, hmem, hEu, hEv⟩
  have hmem' : listMemNat fam E = true := by
    simp only [listMemNat, List.any_eq_true, beq_iff_eq]
    exact ⟨E, hmem, rfl⟩
  have hcfE := hcf E hmem'
  simp only [checkCF, List.all_eq_true, List.mem_range] at hcfE
  have h1 := hcfE u hu
  simp only [hEu, ↓reduceIte, List.all_eq_true, List.mem_range] at h1
  have h2 := h1 v hv
  simp only [hEv, ↓reduceIte, Bool.not_eq_true'] at h2
  exact h2

/-- Theorem (1-Blocker Obstruction to `stb`). -/
theorem one_blocker_not_stb (n : Nat) (att : Nat -> Nat) (fam : List Nat)
    (hcf : ∀ E', listMemNat fam E' = true -> checkCF n att E' = true)
    (E b : Nat) (hb : oneBlocker n fam E b = true) :
    checkStb n att E = false := by
  simp only [oneBlocker, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true,
    List.mem_range, Bool.not_eq_true'] at hb
  rcases hb with ⟨⟨⟨⟨hbn, _hEmem⟩, hEb⟩, _hbb⟩, hcoAll⟩
  by_cases hstb : checkStb n att E = true
  · exfalso
    simp only [checkStb, Bool.and_eq_true, List.all_eq_true, List.mem_range] at hstb
    have hrb := hstb.2 b hbn
    simp only [afRange, hEb, Bool.false_or, List.any_eq_true, List.mem_range, Bool.and_eq_true] at hrb
    rcases hrb with ⟨u, hun, hEu, hatt⟩
    have hco := hcoAll u hun
    simp only [hEu, ↓reduceIte] at hco
    have hno := no_edge_of_coOccur n att fam hcf u b hun hbn hco
    rw [hno] at hatt
    cases hatt
  · cases h : checkStb n att E
    · rfl
    · exact absurd h hstb

/-- Theorem (1-Blocker Obstruction to `stg`, no looplessness hypothesis required). -/
theorem one_blocker_not_stg (n : Nat) (att : Nat -> Nat) (fam : List Nat)
    (hcf : ∀ E', listMemNat fam E' = true -> checkCF n att E' = true)
    (E b : Nat) (hEn : E < 1 <<< n) (hb : oneBlocker n fam E b = true) :
    checkStg n att E = false := by
  simp only [oneBlocker, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true,
    List.mem_range, Bool.not_eq_true'] at hb
  rcases hb with ⟨⟨⟨⟨hbn, hEmem⟩, hEb⟩, hbb⟩, hcoAll⟩
  let T := setBit E b
  have hcfE := hcf E hEmem
  have hcfT : checkCF n att T = true := by
    simp only [checkCF, List.all_eq_true, List.mem_range]
    intro u hun
    by_cases hTu : bitHas T u = true
    · simp only [hTu, ↓reduceIte, List.all_eq_true, List.mem_range]
      intro v hvn
      by_cases hTv : bitHas T v = true
      · simp only [hTv, ↓reduceIte, Bool.not_eq_true']
        rcases bitHas_setBit_cases E b u hTu with hEu | hub
        · rcases bitHas_setBit_cases E b v hTv with hEv | hvb
          · simp only [checkCF, List.all_eq_true, List.mem_range] at hcfE
            have h1 := hcfE u hun
            simp only [hEu, ↓reduceIte, List.all_eq_true, List.mem_range] at h1
            have h2 := h1 v hvn
            simp only [hEv, ↓reduceIte, Bool.not_eq_true'] at h2
            exact h2
          · rw [hvb]
            have hco := hcoAll u hun
            simp only [hEu, ↓reduceIte] at hco
            exact no_edge_of_coOccur n att fam hcf u b hun hbn hco
        · rw [hub]
          rcases bitHas_setBit_cases E b v hTv with hEv | hvb
          · have hco := hcoAll v hvn
            simp only [hEv, ↓reduceIte] at hco
            exact no_edge_of_coOccur n att fam hcf b v hbn hvn (coOccur_symm fam v b hco)
          · rw [hvb]
            exact no_edge_of_coOccur n att fam hcf b b hbn hbn hbb
      · simp [hTv]
    · simp [hTu]
  have hb_not_rngE : afRange n att E b = false := by
    simp only [afRange, hEb, Bool.false_or]
    by_cases hex : (List.range n).any (fun u => bitHas E u && afAtt att u b) = true
    · exfalso
      simp only [List.any_eq_true, List.mem_range, Bool.and_eq_true] at hex
      rcases hex with ⟨u, hun, hEu, hatt⟩
      have hco := hcoAll u hun
      simp only [hEu, ↓reduceIte] at hco
      have hno := no_edge_of_coOccur n att fam hcf u b hun hbn hco
      rw [hno] at hatt
      cases hatt
    · cases h : (List.range n).any (fun u => bitHas E u && afAtt att u b)
      · rfl
      · exact absurd h hex
  have hb_in_rngT : afRange n att T b = true := by
    simp [afRange, T, bitHas_setBit_self]
  have hrng_sub : ∀ x, x < n -> afRange n att E x = true -> afRange n att T x = true := by
    intro x _ hrx
    simp only [afRange, Bool.or_eq_true, List.any_eq_true, List.mem_range, Bool.and_eq_true] at hrx ⊢
    rcases hrx with hEx | ⟨u, hun, hEu, hatt⟩
    · exact Or.inl (bitHas_setBit_of_bitHas E b x hEx)
    · exact Or.inr ⟨u, hun, bitHas_setBit_of_bitHas E b u hEu, hatt⟩
  by_cases hstg : checkStg n att E = true
  · exfalso
    simp only [checkStg, Bool.and_eq_true, List.all_eq_true, List.mem_range] at hstg
    have hTN : T < 1 <<< n := setBit_lt_shiftLeft E b n hEn hbn
    have hTdom := hstg.2 T hTN
    simp only [hcfT, ↓reduceIte] at hTdom
    have hsubTrue : ((List.range n).all fun x =>
        if afRange n att E x then afRange n att T x else true) = true := by
      simp only [List.all_eq_true, List.mem_range]
      intro x hxn
      by_cases hrx : afRange n att E x = true
      · simp [hrx, hrng_sub x hxn hrx]
      · simp [hrx]
    have hneq : ((List.range n).all fun x =>
        afRange n att E x == afRange n att T x) = false := by
      by_cases hsame : ((List.range n).all fun x =>
          afRange n att E x == afRange n att T x) = true
      · exfalso
        simp only [List.all_eq_true, List.mem_range, beq_iff_eq] at hsame
        have hbx := hsame b hbn
        rw [hb_not_rngE, hb_in_rngT] at hbx
        cases hbx
      · cases h : ((List.range n).all fun x => afRange n att E x == afRange n att T x)
        · rfl
        · exact absurd h hsame
    simp only [hsubTrue, hneq, Bool.not_false, Bool.and_self, Bool.not_true] at hTdom
    cases hTdom
  · cases h : checkStg n att E
    · rfl
    · exact absurd h hstg

def isCompact (n : Nat) (att : Nat -> Nat) : Prop :=
  ∀ x, x < n -> ∃ s, s < 1 <<< n ∧ bitHas s x = true ∧ checkPrf n att s = true

theorem compact_loopless (n : Nat) (att : Nat -> Nat) (hc : isCompact n att) :
    ∀ x, x < n -> afAtt att x x = false := by
  intro x hxn
  rcases hc x hxn with ⟨s, _, hsx, hprf⟩
  simp only [checkPrf, checkAdm, Bool.and_eq_true] at hprf
  have hcf := hprf.1.1
  simp only [checkCF, List.all_eq_true, List.mem_range] at hcf
  have h1 := hcf x hxn
  simp only [hsx, ↓reduceIte, List.all_eq_true, List.mem_range] at h1
  have h2 := h1 x hxn
  simp only [hsx, ↓reduceIte, Bool.not_eq_true'] at h2
  exact h2

theorem stb_is_adm (n : Nat) (att : Nat -> Nat) (s : Nat)
    (h : checkStb n att s = true) : checkAdm n att s = true := by
  simp only [checkStb, Bool.and_eq_true, List.all_eq_true, List.mem_range] at h
  simp only [checkAdm, h.1, Bool.true_and, List.all_eq_true, List.mem_range]
  intro b hbn
  by_cases hcond : ((List.range n).any fun u => bitHas s u && afAtt att b u) = true
  · simp only [hcond, ↓reduceIte]
    have hrb := h.2 b hbn
    simp only [afRange, Bool.or_eq_true] at hrb
    rcases hrb with hsb | hhit
    · exfalso
      simp only [List.any_eq_true, List.mem_range, Bool.and_eq_true] at hcond
      rcases hcond with ⟨u, hun, hsu, hbu⟩
      have hcf := h.1
      simp only [checkCF, List.all_eq_true, List.mem_range] at hcf
      have h1 := hcf b hbn
      simp only [hsb, ↓reduceIte, List.all_eq_true, List.mem_range] at h1
      have h2 := h1 u hun
      simp only [hsu, ↓reduceIte, Bool.not_eq_true'] at h2
      rw [h2] at hbu
      cases hbu
    · exact hhit
  · simp [hcond]

theorem stg_domination_when_stb (n : Nat) (att : Nat -> Nat) (e0 s : Nat)
    (he0 : e0 < 1 <<< n)
    (hstb0 : checkStb n att e0 = true)
    (hstg : checkStg n att s = true) :
    checkStb n att s = true := by
  simp only [checkStb, checkStg, Bool.and_eq_true, List.all_eq_true, List.mem_range] at hstb0 hstg ⊢
  refine ⟨hstg.1, ?_⟩
  intro b hbn
  by_cases hrb : afRange n att s b = true
  · exact hrb
  · exfalso
    have he0_dom := hstg.2 e0 he0
    simp only [hstb0.1, ↓reduceIte] at he0_dom
    have hsub : ((List.range n).all fun x =>
        if afRange n att s x then afRange n att e0 x else true) = true := by
      simp only [List.all_eq_true, List.mem_range]
      intro x hxn
      by_cases hxs : afRange n att s x = true
      · simp [hxs, hstb0.2 x hxn]
      · simp [hxs]
    have hneq : ((List.range n).all fun x =>
        afRange n att s x == afRange n att e0 x) = false := by
      by_cases hsame : ((List.range n).all fun x =>
          afRange n att s x == afRange n att e0 x) = true
      · exfalso
        simp only [List.all_eq_true, List.mem_range, beq_iff_eq] at hsame
        have hbx := hsame b hbn
        rw [hstb0.2 b hbn] at hbx
        exact hrb hbx
      · cases h : ((List.range n).all fun x => afRange n att s x == afRange n att e0 x)
        · rfl
        · exact absurd h hsame
    simp only [hsub, hneq, Bool.not_false, Bool.and_self, Bool.not_true] at he0_dom
    cases he0_dom

def canonicalSym (_n : Nat) (fam : List Nat) (u v : Nat) : Bool :=
  u != v && !(coOccur fam u v)

def canonicalSymAtt (n : Nat) (fam : List Nat) (u : Nat) : Nat :=
  (List.range n).foldl (fun acc v => if canonicalSym n fam u v then setBit acc v else acc) 0

theorem foldl_setBit_bitHas (xs : List Nat) (f : Nat -> Bool) (acc k : Nat) :
    bitHas (xs.foldl (fun a v => if f v then setBit a v else a) acc) k =
      (bitHas acc k || (listMemNat xs k && f k)) := by
  induction xs generalizing acc with
  | nil => simp [listMemNat]
  | cons x xs ih =>
    simp only [List.foldl_cons, listMemNat, List.any_cons]
    rw [ih]
    by_cases hfx : f x = true
    · simp only [hfx, ↓reduceIte]
      by_cases hkx : (k == x) = true
      · have heq : k = x := beq_iff_eq.mp hkx
        subst heq
        simp [bitHas_setBit_self, hfx, listMemNat]
      · have hne : k ≠ x := fun h => hkx (beq_iff_eq.mpr h)
        have hxk : (x == k) = false := by
          cases h : (x == k)
          · rfl
          · exact absurd (beq_iff_eq.mp h).symm hne
        have hb : bitHas (setBit acc x) k = bitHas acc k := by
          apply Bool.eq_iff_iff.mpr
          constructor
          · intro h
            rcases bitHas_setBit_cases acc x k h with h1 | h2
            · exact h1
            · exact absurd h2 hne
          · intro h
            exact bitHas_setBit_of_bitHas acc x k h
        simp [hb, hxk, listMemNat]
    · have hfxF : f x = false := by cases h : f x <;> simp_all
      by_cases hxk : (x == k) = true
      · have heq : x = k := beq_iff_eq.mp hxk
        subst heq
        simp [hfxF, listMemNat]
      · have hxkF : (x == k) = false := by cases h : (x == k) <;> simp_all
        simp [hfxF, hxkF, listMemNat]

theorem canonicalSymAtt_afAtt (n : Nat) (fam : List Nat) (u v : Nat) (hv : v < n) :
    afAtt (canonicalSymAtt n fam) u v = canonicalSym n fam u v := by
  simp only [afAtt, canonicalSymAtt]
  rw [foldl_setBit_bitHas]
  have h0 : bitHas 0 v = false := by simp [bitHas]
  have hmem : listMemNat (List.range n) v = true := by
    simp only [listMemNat, List.any_eq_true, List.mem_range, beq_iff_eq]
    exact ⟨v, hv, rfl⟩
  simp [h0, hmem]

def symAllCo (n : Nat) (fam : List Nat) (m : Nat) : Bool :=
  (List.range n).all fun u =>
    if bitHas m u then
      (List.range n).all fun v =>
        if bitHas m v && u != v then coOccur fam u v else true
    else true

def symIsMax (n : Nat) (fam : List Nat) (m : Nat) : Bool :=
  (List.range n).all fun b =>
    if !(bitHas m b) then
      (List.range n).any fun u => bitHas m u && !(coOccur fam u b)
    else true

def isSymClosed (n : Nat) (fam : List Nat) : Bool :=
  (List.range (1 <<< n)).all fun m =>
    if symAllCo n fam m then
      if symIsMax n fam m then listMemNat fam m else true
    else true

theorem canonical_sym_soundness (n : Nat) (fam : List Nat)
    (hsym : isSymClosed n fam = true)
    (hmax : ∀ E, listMemNat fam E = true -> ∀ b, b < n -> bitHas E b = false ->
      ∃ u, u < n ∧ bitHas E u = true ∧ coOccur fam u b = false)
    (m : Nat) (hm : m < 1 <<< n) :
    checkStb n (canonicalSymAtt n fam) m = listMemNat fam m := by
  apply Bool.eq_iff_iff.mpr
  constructor
  · intro hstb
    simp only [checkStb, Bool.and_eq_true, checkCF, List.all_eq_true, List.mem_range] at hstb
    rcases hstb with ⟨hcf, hrng⟩
    simp only [isSymClosed, List.all_eq_true, List.mem_range] at hsym
    have hsm := hsym m hm
    have hallCo : symAllCo n fam m = true := by
      simp only [symAllCo, List.all_eq_true, List.mem_range]
      intro u hun
      by_cases hmu : bitHas m u = true
      · simp only [hmu, ↓reduceIte, List.all_eq_true, List.mem_range]
        intro v hvn
        by_cases hcond : (bitHas m v && u != v) = true
        · simp only [hcond, ↓reduceIte]
          simp only [Bool.and_eq_true, bne_iff_ne] at hcond
          have h1 := hcf u hun
          simp only [hmu, ↓reduceIte, List.all_eq_true, List.mem_range] at h1
          have h2 := h1 v hvn
          simp only [hcond.1, ↓reduceIte, Bool.not_eq_true'] at h2
          rw [canonicalSymAtt_afAtt n fam u v hvn, canonicalSym] at h2
          have hne : (u != v) = true := by simp [bne_iff_ne, hcond.2]
          simp only [hne, Bool.true_and, Bool.not_eq_false'] at h2
          exact h2
        · simp [hcond]
      · simp [hmu]
    have hisMax : symIsMax n fam m = true := by
      simp only [symIsMax, List.all_eq_true, List.mem_range]
      intro b hbn
      by_cases hmb : bitHas m b = true
      · simp [hmb]
      · have hmbF : bitHas m b = false := by cases h : bitHas m b <;> simp_all
        simp only [hmbF, Bool.not_false, ↓reduceIte,
          List.any_eq_true, List.mem_range, Bool.and_eq_true, Bool.not_eq_true']
        have hrb := hrng b hbn
        simp only [afRange, hmbF, Bool.false_or, List.any_eq_true, List.mem_range,
          Bool.and_eq_true] at hrb
        rcases hrb with ⟨u, hun, hmu, hatt⟩
        rw [canonicalSymAtt_afAtt n fam u b hbn, canonicalSym] at hatt
        simp only [Bool.and_eq_true, Bool.not_eq_true'] at hatt
        exact ⟨u, hun, hmu, hatt.2⟩
    simp only [hallCo, ↓reduceIte, hisMax] at hsm
    exact hsm
  · intro hmem
    simp only [checkStb, Bool.and_eq_true, checkCF, List.all_eq_true, List.mem_range]
    refine ⟨?_, ?_⟩
    · intro u _
      by_cases hmu : bitHas m u = true
      · simp only [hmu, ↓reduceIte, List.all_eq_true, List.mem_range]
        intro v hvn
        by_cases hmv : bitHas m v = true
        · simp only [hmv, ↓reduceIte, Bool.not_eq_true']
          rw [canonicalSymAtt_afAtt n fam u v hvn, canonicalSym]
          have hco : coOccur fam u v = true := by
            simp only [listMemNat, List.any_eq_true, beq_iff_eq] at hmem
            rcases hmem with ⟨E, hEmem, hEm⟩
            subst hEm
            simp only [coOccur, List.any_eq_true, Bool.and_eq_true]
            exact ⟨E, hEmem, hmu, hmv⟩
          simp [hco]
        · simp [hmv]
      · simp [hmu]
    · intro b hbn
      by_cases hmb : bitHas m b = true
      · simp [afRange, hmb]
      · have hmbF : bitHas m b = false := by cases h : bitHas m b <;> simp_all
        rcases hmax m hmem b hbn hmbF with ⟨u, hun, hmu, hnco⟩
        have hne : (u != b) = true := by
          simp only [bne_iff_ne]
          intro heq
          subst heq
          rw [hmu] at hmbF
          cases hmbF
        simp only [afRange, hmbF, Bool.false_or, List.any_eq_true, List.mem_range,
          Bool.and_eq_true]
        refine ⟨u, hun, hmu, ?_⟩
        rw [canonicalSymAtt_afAtt n fam u b hbn, canonicalSym]
        simp only [hne, hnco, Bool.not_false, Bool.and_self]

def fPrf9T5 : Nat -> Nat
  | 0 => 128 | 1 => 256 | 2 => 384 | 3 => 96 | 4 => 448
  | 5 => 14 | 6 => 24 | 7 => 61 | 8 => 50 | _ => 0

def fam9T5 : List Nat := [31, 49, 65, 194, 448]

def fPrf9T4 : Nat -> Nat
  | 0 => 64 | 1 => 256 | 2 => 464 | 3 => 160 | 4 => 140
  | 5 => 10 | 6 => 169 | 7 => 90 | 8 => 36 | _ => 0

def fam9T4 : List Nat := [15, 17, 37, 82, 385]

def fPrf9T2 : Nat -> Nat
  | 0 => 364 | 1 => 208 | 2 => 81 | 3 => 48 | 4 => 14
  | 5 => 73 | 6 => 134 | 7 => 34 | 8 => 1 | _ => 0

def fam9T2 : List Nat := [3, 145, 270, 272, 294, 328, 396]

def all512 (p : Nat -> Bool) : Bool :=
  (List.range 32).all fun a =>
    (List.range 16).all fun b => p (a * 16 + b)

theorem all512_eq (p : Nat -> Bool) (h : all512 p = true) :
    ∀ s, s < 512 -> p s = true := by
  intro s hs
  have h1 := h
  simp only [all512, List.all_eq_true, List.mem_range] at h1
  have ha : s / 16 < 32 := by omega
  have hb : s % 16 < 16 := by omega
  have hres := h1 (s / 16) ha (s % 16) hb
  have hdiv : (s / 16) * 16 + s % 16 = s := by omega
  rw [hdiv] at hres
  exact hres

def checkPrf9 (att : Nat -> Nat) (s : Nat) : Bool :=
  checkAdm 9 att s &&
  all512 fun t =>
    if t != s && isSubMask 9 s t then !(checkAdm 9 att t) else true

theorem all512_eq_range (p : Nat -> Bool) :
    all512 p = (List.range 512).all p := by
  apply Bool.eq_iff_iff.mpr
  constructor
  · intro h
    have hall := all512_eq p h
    simp only [List.all_eq_true, List.mem_range]
    exact hall
  · intro h
    simp only [List.all_eq_true, List.mem_range] at h
    simp only [all512, List.all_eq_true, List.mem_range]
    intro a ha b hb
    exact h (a * 16 + b) (by omega)

theorem checkPrf9_eq_checkPrf (att : Nat -> Nat) (s : Nat) :
    checkPrf9 att s = checkPrf 9 att s := by
  have hpow : (1 <<< 9) = 512 := by decide
  rw [checkPrf9, checkPrf, hpow, all512_eq_range]

theorem fPrf9T5_witness :
    ((List.range 9).all fun u => !(afAtt fPrf9T5 u u)) &&
    (checkStb 9 fPrf9T5 31) &&
    (all512 fun s => checkPrf9 fPrf9T5 s == listMemNat fam9T5 s) &&
    (oneBlocker 9 fam9T5 65 1) = true := by decide

theorem fPrf9T4_witness :
    ((List.range 9).all fun u => !(afAtt fPrf9T4 u u)) &&
    (checkStb 9 fPrf9T4 15) &&
    (all512 fun s => checkPrf9 fPrf9T4 s == listMemNat fam9T4 s) &&
    (oneBlocker 9 fam9T4 17 1) = true := by decide

theorem fPrf9T2_witness :
    ((List.range 9).all fun u => !(afAtt fPrf9T2 u u)) &&
    (checkStb 9 fPrf9T2 3) &&
    (all512 fun s => checkPrf9 fPrf9T2 s == listMemNat fam9T2 s) &&
    (oneBlocker 9 fam9T2 272 7) = true := by decide

/-- Consequence of `one_blocker_not_stb` and `one_blocker_not_stg` for `fam9T5`:
    `fam9T5` is prf-compact with nonempty stable extension `{0,1,2,3,4}`, yet lies in NEITHER
    `Sigma^stb_CAF(9)` NOR `Sigma^stg_CAF(9)` (for ANY AF with `fam9T5 subseteq cf(att)`). -/
theorem fam9T5_neither_stb_nor_stg (att : Nat -> Nat)
    (hcf : ∀ E', listMemNat fam9T5 E' = true -> checkCF 9 att E' = true) :
    checkStb 9 att 65 = false ∧ checkStg 9 att 65 = false := by
  have hb : oneBlocker 9 fam9T5 65 1 = true := by decide
  exact ⟨one_blocker_not_stb 9 att fam9T5 hcf 65 1 hb,
         one_blocker_not_stg 9 att fam9T5 hcf 65 1 (by decide) hb⟩

theorem fam9T4_neither_stb_nor_stg (att : Nat -> Nat)
    (hcf : ∀ E', listMemNat fam9T4 E' = true -> checkCF 9 att E' = true) :
    checkStb 9 att 17 = false ∧ checkStg 9 att 17 = false := by
  have hb : oneBlocker 9 fam9T4 17 1 = true := by decide
  exact ⟨one_blocker_not_stb 9 att fam9T4 hcf 17 1 hb,
         one_blocker_not_stg 9 att fam9T4 hcf 17 1 (by decide) hb⟩

theorem fam9T2_neither_stb_nor_stg (att : Nat -> Nat)
    (hcf : ∀ E', listMemNat fam9T2 E' = true -> checkCF 9 att E' = true) :
    checkStb 9 att 272 = false ∧ checkStg 9 att 272 = false := by
  have hb : oneBlocker 9 fam9T2 272 7 = true := by decide
  exact ⟨one_blocker_not_stb 9 att fam9T2 hcf 272 7 hb,
         one_blocker_not_stg 9 att fam9T2 hcf 272 7 (by decide) hb⟩

def pEdgeSym (fam : List Nat) (u v : Nat) : Bool :=
  coOccur fam u v

def killWitnessAtt (n : Nat) (fam : List Nat) (M : Nat) (b : Nat) (u : Nat) : Nat :=
  (List.range n).foldl
    (fun acc v =>
      if (!pEdgeSym fam u v && !(bitHas M u && v == b)) = true then setBit acc v else acc)
    0

theorem bitHas_setBit_iff (mask v w : Nat) :
    bitHas (setBit mask v) w = (bitHas mask w || (v == w)) := by
  simp only [bitHas, setBit, Nat.testBit_or, Nat.testBit_shiftLeft]
  by_cases hvw : v = w
  · subst hvw
    simp
  · have hbeq : (v == w) = false := beq_false_of_ne hvw
    by_cases hlt : w < v
    · have hnot : ¬(v ≤ w) := by omega
      simp [hnot, hbeq]
    · have hle : v ≤ w := by omega
      have hpos : w - v ≠ 0 := by omega
      obtain ⟨k, hk⟩ := Nat.exists_eq_succ_of_ne_zero hpos
      simp [hle, hk, hbeq, Nat.testBit_succ]

theorem bitHas_foldl_setBit (P : Nat -> Bool) (l : List Nat) (acc : Nat) (w : Nat) :
    bitHas (l.foldl (fun a v => if P v = true then setBit a v else a) acc) w =
      (bitHas acc w || l.any (fun v => P v && (v == w))) := by
  induction l generalizing acc with
  | nil => simp
  | cons x xs ih =>
    simp only [List.foldl_cons, List.any_cons]
    by_cases hx : P x = true
    · simp only [hx, Bool.true_and, ite_true, ih, bitHas_setBit_iff]
      cases bitHas acc w <;> cases (x == w) <;> cases xs.any (fun v => P v && (v == w)) <;> rfl
    · have hxf : P x = false := by cases h : P x <;> simp_all
      simp only [hxf, Bool.false_and, Bool.false_or, Bool.false_eq_true, ite_false, ih]

theorem killWitnessAtt_iff (n : Nat) (fam : List Nat) (M b u v : Nat) (hvn : v < n) :
    afAtt (killWitnessAtt n fam M b) u v =
      (!pEdgeSym fam u v && !(bitHas M u && v == b)) := by
  simp only [afAtt, killWitnessAtt]
  rw [bitHas_foldl_setBit]
  simp only [bitHas, Nat.zero_testBit, Bool.false_or]
  apply Bool.eq_iff_iff.mpr
  simp only [List.any_eq_true, List.mem_range, Bool.and_eq_true]
  constructor
  · rintro ⟨w, _, hP, hwe⟩
    have hweq : w = v := by simpa [beq_iff_eq] using hwe
    subst hweq
    exact hP
  · intro h
    exact ⟨v, hvn, h, by simp⟩

/-- Constructive `|W| = 1` + `¬(A)` soundness theorem (all `n`):
    If every extension in `fam` is a maximal `P`-clique (`P = coOccur fam`),
    `M` is a maximal `P`-clique not in `fam`, every maximal `P`-clique `≠ M` is in `fam`,
    and `M` fails `(A)` at witness `b < n` (`b ∉ M`), then `att0 := killWitnessAtt n fam M b`
    realizes `stb(att0) = fam` (`fam ∈ Σ^stb_CAF(n)`). -/
theorem w1_notA_realizable_stb (n : Nat) (fam : List Nat) (M b : Nat)
    (hbn : b < n)
    (hMb : bitHas M b = false)
    (hfam_cf : ∀ E, listMemNat fam E = true -> ∀ u v, u < n -> v < n -> bitHas E u = true -> bitHas E v = true -> pEdgeSym fam u v = true)
    (hfam_max : ∀ E, listMemNat fam E = true -> ∀ w, w < n -> bitHas E w = false -> ∃ u, u < n ∧ bitHas E u = true ∧ pEdgeSym fam u w = false)
    (hW1 : ∀ C, C < 1 <<< n -> C ≠ M ->
      (∀ u v, u < n -> v < n -> bitHas C u = true -> bitHas C v = true -> pEdgeSym fam u v = true) ->
      (∀ w, w < n -> bitHas C w = false -> ∃ u, u < n ∧ bitHas C u = true ∧ pEdgeSym fam u w = false) ->
      listMemNat fam C = true)
    (hnotA : ∀ E, listMemNat fam E = true -> bitHas E b = false ->
      ∃ u, u < n ∧ bitHas E u = true ∧ bitHas M u = false ∧ pEdgeSym fam u b = false) :
    ∀ s, s < 1 <<< n -> (checkStb n (killWitnessAtt n fam M b) s = true ↔ listMemNat fam s = true) := by
  let att0 := killWitnessAtt n fam M b
  have hcf_of_p : ∀ s, (∀ u v, u < n -> v < n -> bitHas s u = true -> bitHas s v = true -> pEdgeSym fam u v = true) ->
      checkCF n att0 s = true := by
    intro s hs
    simp only [checkCF, List.all_eq_true, List.mem_range]
    intro u hu
    by_cases hsu : bitHas s u = true
    · simp only [hsu, ite_true, List.all_eq_true, List.mem_range]
      intro v hv
      by_cases hsv : bitHas s v = true
      · simp only [hsv, ite_true, Bool.not_eq_true']
        change afAtt att0 u v = false
        dsimp only [att0]
        rw [killWitnessAtt_iff n fam M b u v hv]
        simp [hs u v hu hv hsu hsv]
      · simp [hsv]
    · simp [hsu]
  intro s hs
  constructor
  · intro hstb
    simp only [checkStb, Bool.and_eq_true] at hstb
    rcases hstb with ⟨hcf, hrng⟩
    simp only [checkCF, List.all_eq_true, List.mem_range] at hcf
    simp only [afRange, List.all_eq_true, List.mem_range, Bool.or_eq_true, List.any_eq_true, Bool.and_eq_true] at hrng
    have hP_sym : ∀ u v, pEdgeSym fam u v = pEdgeSym fam v u := by
      intro u v
      apply Bool.eq_iff_iff.mpr
      simp only [pEdgeSym, coOccur, List.any_eq_true, Bool.and_eq_true]
      constructor
      · rintro ⟨E, hE, hu, hv⟩; exact ⟨E, hE, hv, hu⟩
      · rintro ⟨E, hE, hv, hu⟩; exact ⟨E, hE, hu, hv⟩
    have hs_cfP : ∀ u v, u < n -> v < n -> bitHas s u = true -> bitHas s v = true -> pEdgeSym fam u v = true := by
      intro u v hu hv hsu hsv
      by_cases hP : pEdgeSym fam u v = true
      · exact hP
      · have hPf : pEdgeSym fam u v = false := by cases h : pEdgeSym fam u v <;> simp_all
        have hPf2 : pEdgeSym fam v u = false := by rw [← hP_sym u v]; exact hPf
        by_cases hMu : bitHas M u = true
        · have hub : u ≠ b := by
            intro heq
            rw [heq, hMb] at hMu
            cases hMu
          have hub_f : (u == b) = false := beq_false_of_ne hub
          have h1 := hcf v hv
          simp only [hsv, ite_true, List.all_eq_true, List.mem_range] at h1
          have h2 := h1 u hu
          simp only [hsu, ite_true, Bool.not_eq_true'] at h2
          change afAtt att0 v u = false at h2
          dsimp only [att0] at h2
          rw [killWitnessAtt_iff n fam M b v u hu] at h2
          simp [hPf2, hub_f] at h2
        · have hMuf : bitHas M u = false := by cases h : bitHas M u <;> simp_all
          have h1 := hcf u hu
          simp only [hsu, ite_true, List.all_eq_true, List.mem_range] at h1
          have h2 := h1 v hv
          simp only [hsv, ite_true, Bool.not_eq_true'] at h2
          change afAtt att0 u v = false at h2
          dsimp only [att0] at h2
          rw [killWitnessAtt_iff n fam M b u v hv] at h2
          simp [hPf, hMuf] at h2
    have hs_maxP : ∀ w, w < n -> bitHas s w = false -> ∃ u, u < n ∧ bitHas s u = true ∧ pEdgeSym fam u w = false := by
      intro w hw hsw
      rcases hrng w hw with htrue | ⟨u, hu, hsu, hatt⟩
      · rw [hsw] at htrue; cases htrue
      · change afAtt att0 u w = true at hatt
        dsimp only [att0] at hatt
        rw [killWitnessAtt_iff n fam M b u w hw] at hatt
        simp only [Bool.and_eq_true, Bool.not_eq_true'] at hatt
        exact ⟨u, hu, hsu, hatt.1⟩
    have hs_neM : s ≠ M := by
      intro heq
      rcases hrng b hbn with htrue | ⟨u, hu, hMu, hatt⟩
      · rw [heq, hMb] at htrue; cases htrue
      · rw [heq] at hMu
        change afAtt att0 u b = true at hatt
        dsimp only [att0] at hatt
        rw [killWitnessAtt_iff n fam M b u b hbn] at hatt
        simp [hMu] at hatt
    exact hW1 s hs hs_neM hs_cfP hs_maxP
  · intro hmem
    simp only [checkStb, Bool.and_eq_true]
    refine ⟨hcf_of_p s (hfam_cf s hmem), ?_⟩
    simp only [afRange, List.all_eq_true, List.mem_range, Bool.or_eq_true, List.any_eq_true, Bool.and_eq_true]
    intro w hw
    by_cases hsw : bitHas s w = true
    · exact Or.inl hsw
    · have hswf : bitHas s w = false := by cases h : bitHas s w <;> simp_all
      by_cases hwb : w = b
      · rcases hnotA s hmem (by rw [← hwb]; exact hswf) with ⟨u, hu, hsu, hMu, hPf⟩
        refine Or.inr ⟨u, hu, hsu, ?_⟩
        change afAtt att0 u w = true
        dsimp only [att0]
        rw [killWitnessAtt_iff n fam M b u w hw, hwb]
        simp [hPf, hMu]
      · rcases hfam_max s hmem w hw hswf with ⟨u, hu, hsu, hPf⟩
        refine Or.inr ⟨u, hu, hsu, ?_⟩
        change afAtt att0 u w = true
        dsimp only [att0]
        rw [killWitnessAtt_iff n fam M b u w hw]
        have hne : (w == b) = false := beq_false_of_ne hwb
        simp [hPf, hne]

def swapAdj (k x : Nat) : Nat :=
  if x == k then k + 1 else if x == k + 1 then k else x

theorem swapAdj_invol (k x : Nat) : swapAdj k (swapAdj k x) = x := by
  by_cases h1 : x = k
  · have h2b : (k + 1 == k) = false := beq_false_of_ne (by omega : k + 1 ≠ k)
    simp [swapAdj, h1, h2b]
  · have h1b : (x == k) = false := beq_false_of_ne h1
    by_cases h2 : x = k + 1
    · simp [swapAdj, h2]
    · have h2b : (x == k + 1) = false := beq_false_of_ne h2
      simp [swapAdj, h1b, h2b]

theorem swapAdj_preserves_block (t n k x : Nat) (ht : t ≤ n)
    (hk : (k + 1 < t) ∨ (t ≤ k ∧ k + 1 < n)) :
    (x < t ↔ swapAdj k x < t) ∧ (x < n ↔ swapAdj k x < n) := by
  simp only [swapAdj]
  by_cases h1 : x = k
  · have h1b : (x == k) = true := beq_iff_eq.mpr h1
    simp only [h1b, ite_true]
    rcases hk with ht1 | ⟨htk, hkn⟩ <;> constructor <;> omega
  · have h1b : (x == k) = false := beq_false_of_ne h1
    by_cases h2 : x = k + 1
    · have h2b : (x == k + 1) = true := beq_iff_eq.mpr h2
      simp only [h1b, Bool.false_eq_true, ite_false, h2b, ite_true]
      rcases hk with ht1 | ⟨htk, hkn⟩ <;> constructor <;> omega
    · have h2b : (x == k + 1) = false := beq_false_of_ne h2
      simp [h1b, h2b]

def allPairsUpper (n : Nat) : List (Nat × Nat) :=
  (List.range n).flatMap fun i =>
    (List.range n).filterMap fun j => if i < j then some (i, j) else none

def graphCodeAux (P : Nat -> Nat -> Bool) : List (Nat × Nat) -> Nat
  | [] => 0
  | (i, j) :: rest => (if P i j then 1 <<< rest.length else 0) + graphCodeAux P rest

theorem graphCodeAux_lt (P : Nat -> Nat -> Bool) (ps : List (Nat × Nat)) :
    graphCodeAux P ps < 1 <<< ps.length := by
  induction ps with
  | nil => simp [graphCodeAux]
  | cons p ps ih =>
    rcases p with ⟨i, j⟩
    simp only [graphCodeAux, List.length_cons]
    have hpow : 1 <<< (ps.length + 1) = 1 <<< ps.length + 1 <<< ps.length := by
      simp [Nat.shiftLeft_eq, Nat.pow_succ]
      omega
    by_cases hP : P i j = true
    · simp only [hP, ite_true]; omega
    · have hPf : P i j = false := by cases h : P i j <;> simp_all
      simp only [hPf, Bool.false_eq_true, ite_false]; omega

def upperSorted (n : Nat) : List (Nat × Nat) -> Prop
  | [] => True
  | (i, j) :: tl =>
    i < j ∧ j < n ∧ (∀ q ∈ tl, i * n + j < q.1 * n + q.2) ∧ upperSorted n tl

theorem upperSorted_tail (n : Nat) (x : Nat × Nat) (tl : List (Nat × Nat))
    (hs : upperSorted n (x :: tl)) : upperSorted n tl := by
  rcases x with ⟨i, j⟩
  exact hs.2.2.2

theorem graphCodeAux_lt_of_first_diff (n : Nat) (P Q : Nat -> Nat -> Bool)
    (ps : List (Nat × Nat)) (hs : upperSorted n ps)
    (hdiff : ∃ a b, (a, b) ∈ ps ∧ P a b = true ∧ Q a b = false ∧
      ∀ p ∈ ps, p.1 * n + p.2 < a * n + b → P p.1 p.2 = Q p.1 p.2) :
    graphCodeAux Q ps < graphCodeAux P ps := by
  induction ps with
  | nil =>
    rcases hdiff with ⟨a, b, hmem, _⟩
    simp at hmem
  | cons hd tl ih =>
    rcases hd with ⟨i, j⟩
    rcases hdiff with ⟨a, b, hmem, hPab, hQab, hpre⟩
    simp only [List.mem_cons] at hmem
    by_cases heq : (i, j) = (a, b)
    · have hia : i = a := congrArg Prod.fst heq
      have hjb : j = b := congrArg Prod.snd heq
      subst hia; subst hjb
      simp only [graphCodeAux, hPab, hQab, ite_true, Bool.false_eq_true, ite_false, Nat.zero_add]
      have hlt_tl := graphCodeAux_lt Q tl
      omega
    · have hmem_tl : (a, b) ∈ tl := by
        rcases hmem with h1 | h2
        · exact False.elim (heq h1.symm)
        · exact h2
      have hord : i * n + j < a * n + b := hs.2.2.1 (a, b) hmem_tl
      have hij_eq : P i j = Q i j := hpre (i, j) (by simp) hord
      simp only [graphCodeAux, hij_eq]
      have ih_res := ih (upperSorted_tail n (i, j) tl hs)
        ⟨a, b, hmem_tl, hPab, hQab, fun p hp hlt => hpre p (by simp [hp]) hlt⟩
      omega

theorem allPairsUpper_mem (n i j : Nat) :
    (i, j) ∈ allPairsUpper n ↔ i < j ∧ j < n := by
  simp only [allPairsUpper, List.mem_flatMap, List.mem_filterMap, List.mem_range]
  constructor
  · rintro ⟨a, ha, b, hb, hif⟩
    by_cases hab : a < b
    · simp only [hab, ite_true, Option.some.injEq] at hif
      have h1 : a = i := congrArg Prod.fst hif
      have h2 : b = j := congrArg Prod.snd hif
      subst h1; subst h2
      exact ⟨hab, hb⟩
    · simp [hab] at hif
  · rintro ⟨hij, hjn⟩
    exact ⟨i, Nat.lt_trans hij hjn, j, hjn, by simp [hij]⟩

theorem upperSorted_flatMap_helper (n : Nat) (l : List Nat) (hl : ∀ i ∈ l, i < n)
    (hs_l : List.Pairwise (· < ·) l) :
    upperSorted n (l.flatMap fun i => (List.range n).filterMap fun j => if i < j then some (i, j) else none) := by
  have hrow : ∀ i, i < n ->
      upperSorted n ((List.range n).filterMap fun j => if i < j then some (i, j) else none) := by
    intro i hi
    have hgen : ∀ l2 : List Nat, (∀ j ∈ l2, j < n) -> List.Pairwise (· < ·) l2 ->
        upperSorted n (l2.filterMap fun j => if i < j then some (i, j) else none) := by
      intro l2 hl2 hpw2
      induction l2 with
      | nil => simp [upperSorted]
      | cons j js ih2 =>
        have hjs_lt : ∀ x ∈ js, x < n := fun x hx => hl2 x (by simp [hx])
        have hpw_js : List.Pairwise (· < ·) js := (List.pairwise_cons.mp hpw2).2
        have hlt_js : ∀ x ∈ js, j < x := (List.pairwise_cons.mp hpw2).1
        have iht := ih2 hjs_lt hpw_js
        simp only [List.filterMap_cons]
        by_cases hij : i < j
        · simp only [hij, ite_true, upperSorted]
          refine ⟨trivial, hl2 j (by simp), ?_, iht⟩
          intro q hq
          simp only [List.mem_filterMap] at hq
          rcases hq with ⟨y, hy, hyif⟩
          by_cases hiy : i < y
          · simp only [hiy, ite_true, Option.some.injEq] at hyif
            have hq1 : q = (i, y) := hyif.symm
            rw [hq1]
            have hlt_jy := hlt_js y hy
            dsimp only
            omega
          · simp [hiy] at hyif
        · simp only [hij, ite_false]
          exact iht
    have hpw_range : ∀ m : Nat, List.Pairwise (· < ·) (List.range m) := by
      intro m
      induction m with
      | zero => simp
      | succ k ihk =>
        rw [List.range_succ]
        refine List.pairwise_append.mpr ⟨ihk, List.pairwise_singleton _ _, ?_⟩
        intro a ha b hb
        simp only [List.mem_singleton] at hb
        simp only [List.mem_range] at ha
        subst hb
        exact ha
    exact hgen (List.range n) (fun j hj => by simpa [List.mem_range] using hj) (hpw_range n)
  induction l with
  | nil => simp [upperSorted]
  | cons i is ih =>
    simp only [List.flatMap_cons]
    have his_lt : ∀ x ∈ is, x < n := fun x hx => hl x (by simp [hx])
    have hpw_is : List.Pairwise (· < ·) is := (List.pairwise_cons.mp hs_l).2
    have hlt_is : ∀ x ∈ is, i < x := (List.pairwise_cons.mp hs_l).1
    have hcons : ∀ lA lB, upperSorted n lA -> upperSorted n lB ->
        (∀ p ∈ lA, ∀ q ∈ lB, p.1 * n + p.2 < q.1 * n + q.2) ->
        upperSorted n (lA ++ lB) := by
      intro lA lB hA hB hAB
      induction lA with
      | nil => simpa using hB
      | cons hd tl ihA =>
        rcases hd with ⟨a, b⟩
        simp only [List.cons_append, upperSorted]
        refine ⟨hA.1, hA.2.1, ?_, ihA hA.2.2.2 (fun p hp q hq => hAB p (by simp [hp]) q hq)⟩
        intro q hq
        simp only [List.mem_append] at hq
        rcases hq with h1 | h2
        · exact hA.2.2.1 q h1
        · exact hAB (a, b) (by simp) q h2
    refine hcons _ _ (hrow i (hl i (by simp))) (ih his_lt hpw_is) ?_
    intro p hp q hq
    simp only [List.mem_filterMap, List.mem_range] at hp
    rcases hp with ⟨j, hj, hjif⟩
    by_cases hij : i < j
    · simp only [hij, ite_true, Option.some.injEq] at hjif
      have hp_eq : p = (i, j) := hjif.symm
      rw [hp_eq]
      simp only [List.mem_flatMap, List.mem_filterMap, List.mem_range] at hq
      rcases hq with ⟨a, ha, b, hb, hqif⟩
      by_cases hab : a < b
      · simp only [hab, ite_true, Option.some.injEq] at hqif
        have hq_eq : q = (a, b) := hqif.symm
        rw [hq_eq]
        have hia : i < a := hlt_is a ha
        have hlt_mul : i * n + n ≤ a * n := by
          have h1 : (i + 1) * n = i * n + n := Nat.succ_mul i n
          have h2 : (i + 1) * n ≤ a * n := Nat.mul_le_mul_right n hia
          omega
        dsimp only
        omega
      · simp [hab] at hqif
    · simp [hij] at hjif

theorem upperSorted_allPairsUpper (n : Nat) : upperSorted n (allPairsUpper n) := by
  have hpw_range : ∀ m : Nat, List.Pairwise (· < ·) (List.range m) := by
    intro m
    induction m with
    | zero => simp
    | succ k ihk =>
      rw [List.range_succ]
      refine List.pairwise_append.mpr ⟨ihk, List.pairwise_singleton _ _, ?_⟩
      intro a ha b hb
      simp only [List.mem_singleton] at hb
      simp only [List.mem_range] at ha
      subst hb
      exact ha
  exact upperSorted_flatMap_helper n (List.range n)
    (fun i hi => by simpa [List.mem_range] using hi) (hpw_range n)

def isLexLeAdj (n : Nat) (P : Nat -> Nat -> Bool) (k : Nat) : Bool :=
  let rec go (x : Nat) : Bool :=
    if x ≥ n then true
    else if x == k || x == k + 1 then go (x + 1)
    else if P k x == P (k + 1) x then go (x + 1)
    else !P k x
  go 0

def applyPerm (perm : Nat -> Nat) (P : Nat -> Nat -> Bool) (u v : Nat) : Bool :=
  P (perm u) (perm v)

theorem pLexLeader_exists (n t : Nat) (ht : t ≤ n)
    (P : Nat -> Nat -> Bool) (hPsym : ∀ u v, P u v = P v u) :
    ∃ perm : Nat -> Nat,
      (∀ x, x < t ↔ perm x < t) ∧
      (∀ x, x < n ↔ perm x < n) ∧
      (∀ x y, x < n -> y < n -> perm x = perm y -> x = y) ∧
      (∀ k, (k + 1 < t ∨ (t ≤ k ∧ k + 1 < n)) ->
        isLexLeAdj n (applyPerm perm P) k = true) := by
  -- Strong induction on graphCodeAux (applyPerm perm P) (allPairsUpper n)
  have hmain : ∀ bound : Nat, ∀ perm : Nat -> Nat,
      (∀ x, x < t ↔ perm x < t) ->
      (∀ x, x < n ↔ perm x < n) ->
      (∀ x y, x < n -> y < n -> perm x = perm y -> x = y) ->
      graphCodeAux (applyPerm perm P) (allPairsUpper n) < bound ->
      ∃ perm' : Nat -> Nat,
        (∀ x, x < t ↔ perm' x < t) ∧
        (∀ x, x < n ↔ perm' x < n) ∧
        (∀ x y, x < n -> y < n -> perm' x = perm' y -> x = y) ∧
        (∀ k, (k + 1 < t ∨ (t ≤ k ∧ k + 1 < n)) ->
          isLexLeAdj n (applyPerm perm' P) k = true) := by
    intro bound
    induction bound with
    | zero => intro _ _ _ _ h; omega
    | succ b ih =>
      intro perm ht_p hn_p hinj_p hcode
      -- Check if any valid k violates isLexLeAdj
      let badKs := (List.range n).filter fun k =>
        (decide (k + 1 < t) || decide (t ≤ k && k + 1 < n)) &&
        !isLexLeAdj n (applyPerm perm P) k
      cases hbk : badKs with
      | nil =>
        refine ⟨perm, ht_p, hn_p, hinj_p, ?_⟩
        intro k hk
        cases hkf : isLexLeAdj n (applyPerm perm P) k with
        | true => rfl
        | false =>
          have hkn : k < n := by omega
          have hmem : k ∈ badKs := by
            simp only [badKs, List.mem_filter, List.mem_range, Bool.and_eq_true, Bool.or_eq_true,
              decide_eq_true_eq, Bool.not_eq_true']
            refine ⟨hkn, ⟨?_, hkf⟩⟩
            rcases hk with h1 | ⟨h2, h3⟩
            · exact Or.inl h1
            · exact Or.inr ⟨h2, h3⟩
          rw [hbk] at hmem
          simp at hmem
      | cons k rest =>
        have hk_mem : k ∈ badKs := by rw [hbk]; simp
        simp only [badKs, List.mem_filter, List.mem_range, Bool.and_eq_true, Bool.or_eq_true,
          decide_eq_true_eq, Bool.not_eq_true'] at hk_mem
        rcases hk_mem with ⟨hkn, hblk, hnotlex⟩
        have hblk' : k + 1 < t ∨ (t ≤ k ∧ k + 1 < n) := by
          rcases hblk with h1 | ⟨h2, h3⟩
          · exact Or.inl h1
          · exact Or.inr ⟨h2, h3⟩
        let perm2 := fun x => perm (swapAdj k x)
        have ht2 : ∀ x, x < t ↔ perm2 x < t := fun x =>
          Iff.trans (swapAdj_preserves_block t n k x ht hblk').1 (ht_p (swapAdj k x))
        have hn2 : ∀ x, x < n ↔ perm2 x < n := fun x =>
          Iff.trans (swapAdj_preserves_block t n k x ht hblk').2 (hn_p (swapAdj k x))
        have hinj2 : ∀ x y, x < n -> y < n -> perm2 x = perm2 y -> x = y := by
          intro x y hx hy heq
          have hx' : swapAdj k x < n := (swapAdj_preserves_block t n k x ht hblk').2.mp hx
          have hy' : swapAdj k y < n := (swapAdj_preserves_block t n k y ht hblk').2.mp hy
          have hsw := hinj_p (swapAdj k x) (swapAdj k y) hx' hy' heq
          have := congrArg (swapAdj k) hsw
          simpa [swapAdj_invol] using this
        -- Extract first x0 < n where P'(k, x0) != P'(k+1, x0) from isLexLeAdj = false
        let Q1 := applyPerm perm P
        let Q2 := applyPerm perm2 P
        have hQ1sym : ∀ u v, Q1 u v = Q1 v u := fun u v => hPsym (perm u) (perm v)
        have hgo : ∀ d x, n - x = d ->
            (∀ y, y < x -> y ≠ k -> y ≠ k + 1 -> Q1 k y = Q1 (k + 1) y) ->
            isLexLeAdj.go n Q1 k x = false ->
            ∃ x0, x ≤ x0 ∧ x0 < n ∧ x0 ≠ k ∧ x0 ≠ k + 1 ∧
              Q1 k x0 = true ∧ Q1 (k + 1) x0 = false ∧
              ∀ y, y < x0 -> y ≠ k -> y ≠ k + 1 -> Q1 k y = Q1 (k + 1) y := by
          intro d
          induction d with
          | zero =>
            intro x hdx _ hf
            have : x ≥ n := by omega
            simp [isLexLeAdj.go, this] at hf
          | succ d ihg =>
            intro x hdx hpre hf
            have hxn : ¬(x ≥ n) := by omega
            unfold isLexLeAdj.go at hf
            simp only [hxn, ite_false] at hf
            by_cases hxk : (x == k || x == k + 1) = true
            · simp only [hxk, ite_true] at hf
              have hpre1 : ∀ y, y < x + 1 -> y ≠ k -> y ≠ k + 1 -> Q1 k y = Q1 (k + 1) y := by
                intro y hy hy1 hy2
                have hyx : y < x := by
                  have : x = k ∨ x = k + 1 := by simpa [Bool.or_eq_true, beq_iff_eq] using hxk
                  omega
                exact hpre y hyx hy1 hy2
              rcases ihg (x + 1) (by omega) hpre1 hf with ⟨x0, hx0, hx0n, hx0k, hx0k1, ht0, hff0, hall0⟩
              exact ⟨x0, by omega, hx0n, hx0k, hx0k1, ht0, hff0, hall0⟩
            · have hxkf : (x == k || x == k + 1) = false := by
                cases h : (x == k || x == k + 1) with
                | true => exact False.elim (hxk h)
                | false => rfl
              have hxnk : x ≠ k := by
                intro heq
                rw [heq, beq_self_eq_true, Bool.true_or] at hxkf
                cases hxkf
              have hxnk1 : x ≠ k + 1 := by
                intro heq
                rw [heq, beq_self_eq_true, Bool.or_true] at hxkf
                cases hxkf
              simp only [hxkf, Bool.false_eq_true, ite_false] at hf
              by_cases heqQ : (Q1 k x == Q1 (k + 1) x) = true
              · simp only [heqQ, ite_true] at hf
                have heqQ' : Q1 k x = Q1 (k + 1) x := by simpa [beq_iff_eq] using heqQ
                have hpre1 : ∀ y, y < x + 1 -> y ≠ k -> y ≠ k + 1 -> Q1 k y = Q1 (k + 1) y := by
                  intro y hy hy1 hy2
                  by_cases hyx : y = x
                  · subst hyx; exact heqQ'
                  · exact hpre y (by omega) hy1 hy2
                rcases ihg (x + 1) (by omega) hpre1 hf with ⟨x0, hx0, hx0n, hx0k, hx0k1, ht0, hff0, hall0⟩
                exact ⟨x0, by omega, hx0n, hx0k, hx0k1, ht0, hff0, hall0⟩
              · have hneqQ : (Q1 k x == Q1 (k + 1) x) = false := by
                  cases h : (Q1 k x == Q1 (k + 1) x) with
                  | true => exact False.elim (heqQ h)
                  | false => rfl
                simp only [hneqQ, Bool.false_eq_true, ite_false] at hf
                have hQkx : Q1 k x = true := by
                  cases h1 : Q1 k x with
                  | true => rfl
                  | false =>
                    cases h2 : Q1 (k + 1) x with
                    | false => rw [h1, h2] at hneqQ; cases hneqQ
                    | true => rw [h1] at hf; cases hf
                have hQk1x : Q1 (k + 1) x = false := by
                  cases h2 : Q1 (k + 1) x with
                  | false => rfl
                  | true => rw [hQkx, h2] at hneqQ; cases hneqQ
                exact ⟨x, Nat.le_refl x, by omega, hxnk, hxnk1, hQkx, hQk1x, hpre⟩
        rcases hgo n 0 (by omega) (fun y hy => by omega) hnotlex with ⟨x0, _, hx0n, hx0k, hx0k1, hQkx0, hQk1x0, hpre_x0⟩
        -- Build (a, b) in allPairsUpper n with Q1 a b = true and Q2 a b = false
        have hlt_code : graphCodeAux Q2 (allPairsUpper n) < graphCodeAux Q1 (allPairsUpper n) := by
          apply graphCodeAux_lt_of_first_diff n Q1 Q2 (allPairsUpper n) (upperSorted_allPairsUpper n)
          have hQ2_eq : ∀ u v, Q2 u v = Q1 (swapAdj k u) (swapAdj k v) := fun u v => rfl
          have h_unchanged_other : ∀ u v, u ≠ k -> u ≠ k + 1 -> v ≠ k -> v ≠ k + 1 -> Q1 u v = Q2 u v := by
            intro u v hu1 hu2 hv1 hv2
            rw [hQ2_eq]
            have hsu : swapAdj k u = u := by simp [swapAdj, beq_false_of_ne hu1, beq_false_of_ne hu2]
            have hsv : swapAdj k v = v := by simp [swapAdj, beq_false_of_ne hv1, beq_false_of_ne hv2]
            rw [hsu, hsv]
          have h_swap_kk1 : Q1 k (k + 1) = Q2 k (k + 1) := by
            rw [hQ2_eq]
            have hs1 : swapAdj k k = k + 1 := by simp [swapAdj]
            have hs2 : swapAdj k (k + 1) = k := by simp [swapAdj, beq_false_of_ne (by omega : k + 1 ≠ k)]
            rw [hs1, hs2, hQ1sym]
          by_cases hx0_lt : x0 < k
          · refine ⟨x0, k, (allPairsUpper_mem n x0 k).mpr ⟨hx0_lt, by omega⟩, ?_, ?_, ?_⟩
            · rw [hQ1sym]; exact hQkx0
            · rw [hQ2_eq]
              have hs1 : swapAdj k x0 = x0 := by simp [swapAdj, beq_false_of_ne hx0k, beq_false_of_ne hx0k1]
              have hs2 : swapAdj k k = k + 1 := by simp [swapAdj]
              rw [hs1, hs2, hQ1sym]; exact hQk1x0
            · intro p hp hltp
              rcases p with ⟨u, v⟩
              rcases (allPairsUpper_mem n u v).mp hp with ⟨huv, hvn⟩
              have hun : u < n := Nat.lt_trans huv hvn
              dsimp only at hltp
              by_cases hu_x0 : u = x0
              · have hvk_lt : v < k := by rw [hu_x0] at hltp; omega
                exact h_unchanged_other u v (by rw [hu_x0]; exact hx0k) (by rw [hu_x0]; exact hx0k1)
                  (by omega) (by omega)
              · have huk : u < x0 := by
                  by_cases hltux : u < x0
                  · exact hltux
                  · have hx0u : x0 + 1 ≤ u := by omega
                    have h1 : (x0 + 1) * n = x0 * n + n := Nat.succ_mul x0 n
                    have h2 : (x0 + 1) * n ≤ u * n := Nat.mul_le_mul_right n hx0u
                    omega
                have huk1 : u ≠ k := by omega
                have huk2 : u ≠ k + 1 := by omega
                by_cases hvk : v = k
                · rw [hvk, hQ2_eq]
                  have hsu : swapAdj k u = u := by simp [swapAdj, beq_false_of_ne huk1, beq_false_of_ne huk2]
                  have hsk : swapAdj k k = k + 1 := by simp [swapAdj]
                  rw [hsu, hsk, hQ1sym u k, hQ1sym u (k + 1)]
                  exact hpre_x0 u huk huk1 huk2
                · by_cases hvk1 : v = k + 1
                  · rw [hvk1, hQ2_eq]
                    have hsu : swapAdj k u = u := by simp [swapAdj, beq_false_of_ne huk1, beq_false_of_ne huk2]
                    have hsk1 : swapAdj k (k + 1) = k := by simp [swapAdj, beq_false_of_ne (by omega : k + 1 ≠ k)]
                    rw [hsu, hsk1, hQ1sym u (k + 1), hQ1sym u k]
                    exact (hpre_x0 u huk huk1 huk2).symm
                  · exact h_unchanged_other u v huk1 huk2 hvk hvk1
          · have hx0_gt : k + 1 < x0 := by omega
            refine ⟨k, x0, (allPairsUpper_mem n k x0).mpr ⟨by omega, hx0n⟩, hQkx0, ?_, ?_⟩
            · rw [hQ2_eq]
              have hs1 : swapAdj k k = k + 1 := by simp [swapAdj]
              have hs2 : swapAdj k x0 = x0 := by simp [swapAdj, beq_false_of_ne hx0k, beq_false_of_ne hx0k1]
              rw [hs1, hs2]; exact hQk1x0
            · intro p hp hltp
              rcases p with ⟨u, v⟩
              rcases (allPairsUpper_mem n u v).mp hp with ⟨huv, hvn⟩
              dsimp only at hltp
              have huk_le : u ≤ k := by
                by_cases hltuk : u ≤ k
                · exact hltuk
                · have hk1u : k + 1 ≤ u := by omega
                  have h1 : (k + 1) * n = k * n + n := Nat.succ_mul k n
                  have h2 : (k + 1) * n ≤ u * n := Nat.mul_le_mul_right n hk1u
                  omega
              by_cases huk : u = k
              · have hvx0 : v < x0 := by rw [huk] at hltp; omega
                by_cases hvk1 : v = k + 1
                · rw [huk, hvk1]; exact h_swap_kk1
                · rw [huk, hQ2_eq]
                  have hvk_ne : v ≠ k := by omega
                  have hs1 : swapAdj k k = k + 1 := by simp [swapAdj]
                  have hs2 : swapAdj k v = v := by simp [swapAdj, beq_false_of_ne hvk_ne, beq_false_of_ne hvk1]
                  rw [hs1, hs2]
                  exact hpre_x0 v hvx0 hvk_ne hvk1
              · have huk1 : u < k := by omega
                by_cases hvk : v = k
                · rw [hvk, hQ2_eq]
                  have hsu : swapAdj k u = u := by simp [swapAdj, beq_false_of_ne (by omega : u ≠ k), beq_false_of_ne (by omega : u ≠ k + 1)]
                  have hsk : swapAdj k k = k + 1 := by simp [swapAdj]
                  rw [hsu, hsk, hQ1sym u k, hQ1sym u (k + 1)]
                  exact hpre_x0 u (by omega) (by omega) (by omega)
                · by_cases hvk1 : v = k + 1
                  · rw [hvk1, hQ2_eq]
                    have hsu : swapAdj k u = u := by simp [swapAdj, beq_false_of_ne (by omega : u ≠ k), beq_false_of_ne (by omega : u ≠ k + 1)]
                    have hsk1 : swapAdj k (k + 1) = k := by simp [swapAdj, beq_false_of_ne (by omega : k + 1 ≠ k)]
                    rw [hsu, hsk1, hQ1sym u (k + 1), hQ1sym u k]
                    exact (hpre_x0 u (by omega) (by omega) (by omega)).symm
                  · exact h_unchanged_other u v (by omega) (by omega) hvk hvk1
        have hlt_code' : graphCodeAux (applyPerm perm2 P) (allPairsUpper n) < graphCodeAux (applyPerm perm P) (allPairsUpper n) := hlt_code
        exact ih perm2 ht2 hn2 hinj2 (by omega)
  exact hmain (graphCodeAux P (allPairsUpper n) + 1) id
    (fun _ => Iff.rfl) (fun _ => Iff.rfl) (fun _ _ _ _ h => h)
    (by have h : applyPerm id P = P := rfl; rw [h]; omega)

theorem filter_length_le_of_sub {α : Type} (l : List α) (p q : α -> Bool)
    (hsub : ∀ x ∈ l, p x = true -> q x = true) :
    (l.filter p).length ≤ (l.filter q).length := by
  induction l with
  | nil => simp
  | cons y ys ih =>
    have hsub_tl : ∀ x ∈ ys, p x = true -> q x = true := fun x hx => hsub x (by simp [hx])
    have hy : p y = true -> q y = true := hsub y (by simp)
    have iht := ih hsub_tl
    simp only [List.filter_cons]
    cases hp : p y <;> cases hq : q y
    · simp; exact iht
    · simp; omega
    · exfalso; have := hy hp; rw [hq] at this; cases this
    · simp; exact iht

theorem filter_eq_of_sub_le_length {α : Type} (l : List α) (p q : α -> Bool)
    (hsub : ∀ x ∈ l, p x = true -> q x = true)
    (hlen : (l.filter q).length ≤ (l.filter p).length) :
    ∀ x ∈ l, p x = q x := by
  induction l with
  | nil => intro x hx; cases hx
  | cons a tl ih =>
    have hsub_tl : ∀ x ∈ tl, p x = true -> q x = true := fun x hx => hsub x (by simp [hx])
    have hsub_a : p a = true -> q a = true := hsub a (by simp)
    have hle_tl_pq : (tl.filter p).length ≤ (tl.filter q).length :=
      filter_length_le_of_sub tl p q hsub_tl
    have hlen' : (List.filter q (a :: tl)).length ≤ (List.filter p (a :: tl)).length := hlen
    simp only [List.filter_cons] at hlen'
    have hpa : p a = q a := by
      cases hp : p a <;> cases hq : q a
      · rfl
      · simp [hp, hq] at hlen'; omega
      · have := hsub_a hp; rw [hq] at this; cases this
      · rfl
    have hlen_tl2 : (tl.filter q).length ≤ (tl.filter p).length := by
      cases hp : p a <;> cases hq : q a <;> simp_all <;> omega
    intro x hx
    simp only [List.mem_cons] at hx
    rcases hx with rfl | hxtl
    · exact hpa
    · exact ih hsub_tl hlen_tl2 x hxtl

def argmaxBy (f : Nat -> Nat) : List Nat -> Nat -> Nat
  | [], best => best
  | x :: xs, best => argmaxBy f xs (if f best < f x then x else best)

theorem argmaxBy_spec (f : Nat -> Nat) (xs : List Nat) (best : Nat) (P : Nat -> Prop)
    (hbest : P best) (hxs : ∀ x ∈ xs, P x) :
    P (argmaxBy f xs best) ∧ f best ≤ f (argmaxBy f xs best) ∧ ∀ x ∈ xs, f x ≤ f (argmaxBy f xs best) := by
  induction xs generalizing best with
  | nil => exact ⟨hbest, Nat.le_refl _, fun _ hx => by cases hx⟩
  | cons y ys ih =>
    have hy : P y := hxs y (by simp)
    have hys : ∀ x ∈ ys, P x := fun x hx => hxs x (by simp [hx])
    simp only [argmaxBy]
    by_cases hlt : f best < f y
    · simp only [hlt, ite_true]
      rcases ih y hy hys with ⟨hP, hle1, hle2⟩
      refine ⟨hP, Nat.le_trans (Nat.le_of_lt hlt) hle1, ?_⟩
      intro x hx
      simp only [List.mem_cons] at hx
      rcases hx with rfl | hx2
      · exact hle1
      · exact hle2 x hx2
    · simp only [hlt, ite_false]
      rcases ih best hbest hys with ⟨hP, hle1, hle2⟩
      refine ⟨hP, hle1, ?_⟩
      intro x hx
      simp only [List.mem_cons] at hx
      rcases hx with rfl | hx2
      · exact Nat.le_trans (Nat.le_of_not_lt hlt) hle1
      · exact hle2 x hx2

def rangeCard (n : Nat) (att : Nat -> Nat) (s : Nat) : Nat :=
  ((List.range n).filter (afRange n att s)).length

/-- Constructive Stage Domination Theorem (all `n`):
    Every `cf(att)` mask `c < 2^n` has its range `range_{att}(c)` contained in `range_{att}(E)`
    for some `E < 2^n` with `checkStg n att E = true` (hence `E ∈ fam` when `stg(att) = fam`). -/
theorem stg_dom_exists_of_cf (n : Nat) (att : Nat -> Nat) (c : Nat)
    (hc_ub : c < 1 <<< n) (hc_cf : checkCF n att c = true) :
    ∃ E, E < 1 <<< n ∧ checkStg n att E = true ∧
      ∀ b, b < n -> afRange n att c b = true -> afRange n att E b = true := by
  let sub := fun s t => (List.range n).all fun b => if afRange n att s b then afRange n att t b else true
  let cands := (List.range (1 <<< n)).filter fun t => checkCF n att t && sub c t
  have hP : ∀ t, t ∈ cands ↔ t < 1 <<< n ∧ checkCF n att t = true ∧
      ∀ b, b < n -> afRange n att c b = true -> afRange n att t b = true := by
    intro t
    simp only [cands, List.mem_filter, List.mem_range, Bool.and_eq_true, sub, List.all_eq_true]
    constructor
    · rintro ⟨ht_ub, hcf, hsub⟩
      refine ⟨ht_ub, hcf, fun b hb hcb => ?_⟩
      have := hsub b hb
      simpa [hcb] using this
    · rintro ⟨ht_ub, hcf, hsub⟩
      refine ⟨ht_ub, hcf, fun b hb => ?_⟩
      by_cases hcb : afRange n att c b = true
      · simp [hcb, hsub b hb hcb]
      · simp [hcb]
  have hc_in : c ∈ cands := (hP c).mpr ⟨hc_ub, hc_cf, fun _ _ h => h⟩
  let E := argmaxBy (rangeCard n att) cands c
  have hspec := argmaxBy_spec (rangeCard n att) cands c
    (fun t => t < 1 <<< n ∧ checkCF n att t = true ∧ ∀ b, b < n -> afRange n att c b = true -> afRange n att t b = true)
    ((hP c).mp hc_in) (fun t ht => (hP t).mp ht)
  rcases hspec with ⟨⟨hE_ub, hE_cf, hE_sub⟩, _, hE_max⟩
  refine ⟨E, hE_ub, ?_, hE_sub⟩
  simp only [checkStg, Bool.and_eq_true, List.all_eq_true, List.mem_range]
  refine ⟨hE_cf, fun t ht_ub => ?_⟩
  by_cases ht_cf : checkCF n att t = true
  · simp only [ht_cf, ite_true, Bool.not_and, Bool.not_not, Bool.or_eq_true]
    by_cases hsubEt : ((List.range n).all fun b => if afRange n att E b = true then afRange n att t b else true) = true
    · right
      have ht_in : t ∈ cands := by
        apply (hP t).mpr
        refine ⟨ht_ub, ht_cf, fun b hb hcb => ?_⟩
        have h1 := hE_sub b hb hcb
        simp only [List.all_eq_true, List.mem_range] at hsubEt
        have h2 := hsubEt b hb
        rw [h1] at h2
        simpa using h2
      have hle := hE_max t ht_in
      have heq_rng := filter_eq_of_sub_le_length (List.range n) (afRange n att E) (afRange n att t)
        (fun b hb hEb => by
          simp only [List.all_eq_true, List.mem_range] at hsubEt
          have h2 := hsubEt b (by simpa [List.mem_range] using hb)
          rw [hEb] at h2
          simpa using h2)
        hle
      simp only [List.all_eq_true, List.mem_range, beq_iff_eq]
      intro b hb
      exact heq_rng b (by simpa [List.mem_range] using hb)
    · left
      cases h : ((List.range n).all fun b => if afRange n att E b = true then afRange n att t b else true) with
      | true => exact False.elim (hsubEt h)
      | false => rfl
  · simp [ht_cf]

/-- If `fam` is `stg`-realized by `attH` and not `stb`-realizable, then `stb(attH) = ∅`. -/
theorem stg_empty_stb_of_nonstb (n : Nat) (fam : List Nat) (attH : Nat -> Nat)
    (hstg : ∀ s, s < 1 <<< n -> (checkStg n attH s = true ↔ listMemNat fam s = true))
    (hnot_stb : ∀ att0, ¬ (∀ s, s < 1 <<< n -> (checkStb n att0 s = true ↔ listMemNat fam s = true))) :
    ∀ s, s < 1 <<< n -> checkStb n attH s = false := by
  intro s hs
  cases hstb_s : checkStb n attH s with
  | false => rfl
  | true =>
    exfalso
    apply hnot_stb attH
    intro t ht
    rw [← hstg t ht]
    simp only [checkStb, Bool.and_eq_true, List.all_eq_true, List.mem_range] at hstb_s
    rcases hstb_s with ⟨hs_cf, hs_rng⟩
    constructor
    · intro htb
      simp only [checkStb, Bool.and_eq_true, List.all_eq_true, List.mem_range] at htb
      rcases htb with ⟨ht_cf, ht_rng⟩
      simp only [checkStg, Bool.and_eq_true, List.all_eq_true, List.mem_range]
      refine ⟨ht_cf, fun u _ => ?_⟩
      by_cases hu_cf : checkCF n attH u = true
      · simp only [hu_cf, ite_true, Bool.not_and, Bool.not_not, Bool.or_eq_true]
        by_cases hsub_tu : ((List.range n).all fun b => if afRange n attH t b = true then afRange n attH u b else true) = true
        · right
          simp only [List.all_eq_true, List.mem_range, beq_iff_eq]
          intro b hb
          have htb_b := ht_rng b hb
          simp only [List.all_eq_true, List.mem_range] at hsub_tu
          have h2 := hsub_tu b hb
          rw [htb_b] at h2
          have hub_b : afRange n attH u b = true := by simpa using h2
          rw [htb_b, hub_b]
        · left
          cases h : ((List.range n).all fun b => if afRange n attH t b = true then afRange n attH u b else true) with
          | true => exact False.elim (hsub_tu h)
          | false => rfl
      · simp [hu_cf]
    · intro htg
      simp only [checkStg, Bool.and_eq_true, List.all_eq_true, List.mem_range] at htg
      rcases htg with ⟨ht_cf, ht_max⟩
      simp only [checkStb, Bool.and_eq_true, List.all_eq_true, List.mem_range]
      refine ⟨ht_cf, fun b hb => ?_⟩
      have h_vs_s := ht_max s hs
      simp only [hs_cf, ite_true, Bool.not_and, Bool.not_not, Bool.or_eq_true] at h_vs_s
      have hsub_ts : ((List.range n).all fun x => if afRange n attH t x = true then afRange n attH s x else true) = true := by
        simp only [List.all_eq_true, List.mem_range]
        intro x hx
        by_cases htx : afRange n attH t x = true
        · simp [htx, hs_rng x hx]
        · simp [htx]
      rcases h_vs_s with hbad | hsame
      · rw [hsub_ts] at hbad; cases hbad
      · simp only [List.all_eq_true, List.mem_range, beq_iff_eq] at hsame
        rw [hsame b hb, hs_rng b hb]

inductive CubeTree
  | leaf (id : Nat)
  | node (v : Nat) (t f : CubeTree)

def CubeTree.covers (assign : Nat -> Bool) : CubeTree -> Prop
  | .leaf _ => True
  | .node v t f => if assign v then t.covers assign else f.covers assign

theorem cubeTree_exhaustive (assign : Nat -> Bool) (ct : CubeTree) :
    ∃ _lid : Nat, ct.covers assign := by
  induction ct with
  | leaf _id => exact ⟨_id, trivial⟩
  | node v t f iht ihf =>
    by_cases hv : assign v = true
    · rcases iht with ⟨lid, hc⟩; exact ⟨lid, by simp [CubeTree.covers, hv, hc]⟩
    · have hvf : assign v = false := by cases h : assign v <;> simp_all
      rcases ihf with ⟨lid, hc⟩; exact ⟨lid, by simp [CubeTree.covers, hvf, hc]⟩

#print axioms stg_dom_exists_of_cf
#print axioms stg_empty_stb_of_nonstb
#print axioms cubeTree_exhaustive
#print axioms pLexLeader_exists
#print axioms w1_notA_realizable_stb
#print axioms compact_loopless
#print axioms stb_is_adm
#print axioms stg_domination_when_stb
#print axioms canonical_sym_soundness
#print axioms checkPrf9_eq_checkPrf
#print axioms one_blocker_not_stb
#print axioms one_blocker_not_stg
#print axioms fPrf9T5_witness
#print axioms fam9T5_neither_stb_nor_stg
#print axioms fam9T4_neither_stb_nor_stg
#print axioms fam9T2_neither_stb_nor_stg

end CompactAFSec62N9
