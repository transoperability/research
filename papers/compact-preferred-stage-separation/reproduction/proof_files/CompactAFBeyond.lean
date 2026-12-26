/-!
Pure Lean 4 (Init-only, 0 sorryAx) proofs for compact AF signatures
beyond the computable case:
  1. `nonstb_escape_exists`: If `E ∈ adm(F) \ stb(F)`, its escape set `U(E)` is non-empty.
  2. `prf_nonstb_induced_adm_empty`: For ANY finite AF `(n, att)` and ANY `E ∈ prf(F) \ stb(F)`,
     no non-empty conflict-free subset `T ⊆ U(E)` can be admissible in the induced sub-AF `F[U(E)]`.
  3. `prf_nonstb_every_escape_strict_attacker`: If `F` is loopless and `E ∈ prf(F)`,
     every `x ∈ U(E)` has a strict uncountered attacker `y ∈ U(E)` (`y ≠ x`, `y -> x`, `¬(x -> y)`).
  4. `prf_nonstb_escape_three_distinct`: If `F` is loopless and `E ∈ prf(F) \ stb(F)`,
     there exist three distinct arguments `x0, x1, x2 ∈ U(E)` forming `x2 -> x1 -> x0` with `¬(x0 -> x1)`, `¬(x1 -> x2)`
     (so `|U(E)| ≥ 3`, and `U(E)` cannot be conflict-free in `F` or a clique of `coOccur fam`).
  5. `no_one_blocker_iff_subset_canonical_stb`: For any compact family `fam` and `E ∈ fam` (`E < 2^n`),
     `E` has no 1-blocker in `fam` iff `E ∈ stb(H_fam)` (combining with `one_blocker_not_stg` to force
     `S ⊆ stb(H_S)` for all `S ∈ Σ^stg_CAF(n)`).
-/

namespace CompactAFBeyond

def bitHas (mask v : Nat) : Bool :=
  mask.testBit v

def afAtt (att : Nat -> Nat) (u v : Nat) : Bool :=
  bitHas (att u) v

def afLoopless (n : Nat) (att : Nat -> Nat) : Prop :=
  ∀ u, u < n -> afAtt att u u = false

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

def inEscape (n : Nat) (att : Nat -> Nat) (E x : Nat) : Bool :=
  decide (x < n) && !(bitHas E x) &&
  (List.range n).all fun u =>
    if bitHas E u then !(afAtt att u x) && !(afAtt att x u) else true

def listMemNat (xs : List Nat) (x : Nat) : Bool :=
  xs.any (fun y => y == x)

def coOccur (fam : List Nat) (u v : Nat) : Bool :=
  fam.any fun E => bitHas E u && bitHas E v

def oneBlocker (n : Nat) (fam : List Nat) (E b : Nat) : Bool :=
  listMemNat fam E &&
  decide (b < n) &&
  !(bitHas E b) &&
  coOccur fam b b &&
  (List.range n).all fun u =>
    if bitHas E u then coOccur fam b u else true

def canonicalSymAtt (n : Nat) (fam : List Nat) (u : Nat) : Nat :=
  (List.range n).foldl
    (fun acc v => if u != v && !(coOccur fam u v) then acc ||| (1 <<< v) else acc) 0

theorem coOccur_symm (fam : List Nat) (u v : Nat) (h : coOccur fam u v = true) :
    coOccur fam v u = true := by
  simp only [coOccur, List.any_eq_true, Bool.and_eq_true] at h ⊢
  rcases h with ⟨E, hmem, hu, hv⟩
  exact ⟨E, hmem, hv, hu⟩

theorem bitHas_or (a b v : Nat) :
    bitHas (a ||| b) v = (bitHas a v || bitHas b v) := by
  simp [bitHas, Nat.testBit_or]

theorem bitHas_one_shift_self (x : Nat) :
    bitHas (1 <<< x) x = true := by
  simp [bitHas, Nat.testBit_shiftLeft]

theorem bitHas_one_shift_eq {x y : Nat} (hy : bitHas (1 <<< x) y = true) : y = x := by
  simp only [bitHas, Nat.testBit_shiftLeft, Bool.and_eq_true, decide_eq_true_eq] at hy
  rcases hy with ⟨hxy, htb⟩
  by_cases hne : y = x
  · exact hne
  · exfalso
    have hpos : 0 < y - x := by omega
    have hpow : 1 < 2 ^ (y - x) := by
      calc 1 = 2 ^ 0 := by decide
        _ < 2 ^ (y - x) := Nat.pow_lt_pow_right (by decide) hpos
    have hdiv : 1 / 2 ^ (y - x) = 0 := Nat.div_eq_of_lt hpow
    have hfalse : Nat.testBit 1 (y - x) = false := by
      simp [Nat.testBit_eq_decide_div_mod_eq, hdiv]
    rw [hfalse] at htb
    cases htb

theorem one_shift_lt {x n : Nat} (hx : x < n) : (1 <<< x) < (1 <<< n) := by
  have h1 : (1 <<< n) = 2 ^ n := by rw [Nat.shiftLeft_eq, Nat.one_mul]
  have h2 : (1 <<< x) = 2 ^ x := by rw [Nat.shiftLeft_eq, Nat.one_mul]
  rw [h1, h2]
  exact Nat.pow_lt_pow_right (by decide) hx

theorem or_lt_shiftLeft {a b n : Nat} (ha : a < 1 <<< n) (hb : b < 1 <<< n) :
    (a ||| b) < (1 <<< n) := by
  have h1 : (1 <<< n) = 2 ^ n := by rw [Nat.shiftLeft_eq, Nat.one_mul]
  rw [h1] at ha hb ⊢
  exact Nat.or_lt_two_pow ha hb

theorem checkCF_elim {n : Nat} {att : Nat -> Nat} {s : Nat}
    (hcf : checkCF n att s = true) {u v : Nat} (hu : u < n) (hv : v < n)
    (hsu : bitHas s u = true) (hsv : bitHas s v = true) :
    afAtt att u v = false := by
  simp only [checkCF, List.all_eq_true, List.mem_range] at hcf
  have h1 := hcf u hu
  simp only [hsu, ↓reduceIte, List.all_eq_true, List.mem_range] at h1
  have h2 := h1 v hv
  simp only [hsv, ↓reduceIte, Bool.not_eq_true'] at h2
  exact h2

theorem checkAdm_elim {n : Nat} {att : Nat -> Nat} {s : Nat}
    (hadm : checkAdm n att s = true) {b u : Nat} (hb : b < n) (hu : u < n)
    (hsu : bitHas s u = true) (hatt : afAtt att b u = true) :
    ∃ u' < n, bitHas s u' = true ∧ afAtt att u' b = true := by
  simp only [checkAdm, Bool.and_eq_true, List.all_eq_true, List.mem_range] at hadm
  have hdef := hadm.2 b hb
  have hex : ((List.range n).any fun w => bitHas s w && afAtt att b w) = true := by
    simp only [List.any_eq_true, List.mem_range, Bool.and_eq_true]
    exact ⟨u, hu, hsu, hatt⟩
  simp only [hex, ↓reduceIte, List.any_eq_true, List.mem_range, Bool.and_eq_true] at hdef
  exact hdef

theorem inEscape_spec {n : Nat} {att : Nat -> Nat} {E x : Nat}
    (hx : inEscape n att E x = true) :
    x < n ∧ bitHas E x = false ∧
    ∀ u < n, bitHas E u = true -> afAtt att u x = false ∧ afAtt att x u = false := by
  simp only [inEscape, Bool.and_eq_true, decide_eq_true_eq, Bool.not_eq_true',
    List.all_eq_true, List.mem_range] at hx
  rcases hx with ⟨⟨hxn, hxE⟩, hall⟩
  refine ⟨hxn, hxE, fun u hu hEu => ?_⟩
  have := hall u hu
  simp only [hEu, ↓reduceIte, Bool.and_eq_true, Bool.not_eq_true'] at this
  exact this

theorem nonstb_escape_exists (n : Nat) (att : Nat -> Nat) (E : Nat)
    (hadm : checkAdm n att E = true) (hnstb : checkStb n att E = false) :
    ∃ x < n, inEscape n att E x = true := by
  have hcf : checkCF n att E = true := (Bool.and_eq_true _ _ |>.mp hadm).1
  simp only [checkStb, hcf, Bool.true_and, List.all_eq_false, List.mem_range] at hnstb
  rcases hnstb with ⟨x, hxn, hnr⟩
  have hxE : bitHas E x = false := by
    by_cases h : bitHas E x = true
    · exfalso; apply hnr; simp [afRange, h]
    · exact Bool.eq_false_iff.mpr h
  have hnoatt : ∀ u < n, bitHas E u = true -> afAtt att u x = false := by
    intro u hu hEu
    by_cases h : afAtt att u x = true
    · exfalso; apply hnr
      simp only [afRange, Bool.or_eq_true, List.any_eq_true, List.mem_range, Bool.and_eq_true]
      exact Or.inr ⟨u, hu, hEu, h⟩
    · exact Bool.eq_false_iff.mpr h
  refine ⟨x, hxn, ?_⟩
  simp only [inEscape, Bool.and_eq_true, decide_eq_true_eq, hxE, Bool.not_false,
    List.all_eq_true, List.mem_range]
  refine ⟨⟨hxn, trivial⟩, fun u hu => ?_⟩
  by_cases hEu : bitHas E u = true
  · simp only [hEu, ↓reduceIte, Bool.and_eq_true, Bool.not_eq_true']
    have hu_not_x : afAtt att u x = false := hnoatt u hu hEu
    have hx_not_u : afAtt att x u = false := by
      by_cases hxu : afAtt att x u = true
      · exfalso
        rcases checkAdm_elim hadm hxn hu hEu hxu with ⟨u', hu', hEu', hu'x⟩
        have hfalse := hnoatt u' hu' hEu'
        rw [hu'x] at hfalse
        cases hfalse
      · exact Bool.eq_false_iff.mpr hxu
    exact ⟨hu_not_x, hx_not_u⟩
  · have hEu' : bitHas E u = false := Bool.eq_false_iff.mpr hEu
    simp [hEu']

theorem prf_nonstb_induced_adm_empty (n : Nat) (att : Nat -> Nat) (E T : Nat)
    (hE : E < 1 <<< n) (hT : T < 1 <<< n)
    (hprf : checkPrf n att E = true)
    (hne : ∃ w < n, bitHas T w = true)
    (hTsubU : ∀ x < n, bitHas T x = true -> inEscape n att E x = true)
    (hcfT : checkCF n att T = true)
    (hadmT_U : ∀ z < n, inEscape n att E z = true ->
      (∃ t < n, bitHas T t = true ∧ afAtt att z t = true) ->
      (∃ t' < n, bitHas T t' = true ∧ afAtt att t' z = true)) :
    False := by
  have hadmE : checkAdm n att E = true := (Bool.and_eq_true _ _ |>.mp hprf).1
  have hcfE : checkCF n att E = true := (Bool.and_eq_true _ _ |>.mp hadmE).1
  have hmax : ∀ t, t < 1 <<< n -> t != E -> isSubMask n E t = true -> checkAdm n att t = false := by
    have hp := (Bool.and_eq_true _ _ |>.mp hprf).2
    simp only [List.all_eq_true, List.mem_range] at hp
    intro t ht hneE hsub
    have hpt := hp t ht
    simp only [hneE, hsub, Bool.and_self, ↓reduceIte, Bool.not_eq_true'] at hpt
    exact hpt
  let ET := E ||| T
  have hET_lt : ET < 1 <<< n := or_lt_shiftLeft hE hT
  have hET_sub : isSubMask n E ET = true := by
    simp only [isSubMask, List.all_eq_true, List.mem_range]
    intro v _
    by_cases hv : bitHas E v = true
    · simp [ET, bitHas_or, hv]
    · have hv' : bitHas E v = false := Bool.eq_false_iff.mpr hv
      simp [hv']
  have hET_ne : (ET != E) = true := by
    rcases hne with ⟨w, hwn, hTw⟩
    have hwU := inEscape_spec (hTsubU w hwn hTw)
    have hEw : bitHas E w = false := hwU.2.1
    have hETw : bitHas ET w = true := by simp [ET, bitHas_or, hTw]
    simp only [bne_iff_ne]
    intro heq
    have := congrArg (fun m => bitHas m w) heq
    rw [hETw, hEw] at this
    cases this
  have hcfET : checkCF n att ET = true := by
    simp only [checkCF, List.all_eq_true, List.mem_range]
    intro u hu
    by_cases hETu : bitHas ET u = true
    · simp only [hETu, ↓reduceIte, List.all_eq_true, List.mem_range]
      intro v hv
      by_cases hETv : bitHas ET v = true
      · simp only [hETv, ↓reduceIte, Bool.not_eq_true']
        rw [bitHas_or, Bool.or_eq_true] at hETu hETv
        rcases hETu with hEu | hTu <;> rcases hETv with hEv | hTv
        · exact checkCF_elim hcfE hu hv hEu hEv
        · exact ((inEscape_spec (hTsubU v hv hTv)).2.2 u hu hEu).1
        · exact ((inEscape_spec (hTsubU u hu hTu)).2.2 v hv hEv).2
        · exact checkCF_elim hcfT hu hv hTu hTv
      · have hETv' : bitHas ET v = false := Bool.eq_false_iff.mpr hETv
        simp [hETv']
    · have hETu' : bitHas ET u = false := Bool.eq_false_iff.mpr hETu
      simp [hETu']
  have hadmET : checkAdm n att ET = true := by
    simp only [checkAdm, hcfET, Bool.true_and, List.all_eq_true, List.mem_range]
    intro z hz
    by_cases hAtt : ((List.range n).any fun w => bitHas ET w && afAtt att z w) = true
    · simp only [hAtt, ↓reduceIte, List.any_eq_true, List.mem_range, Bool.and_eq_true]
      simp only [List.any_eq_true, List.mem_range, Bool.and_eq_true] at hAtt
      rcases hAtt with ⟨w, hw, hETw, hzw⟩
      rw [bitHas_or, Bool.or_eq_true] at hETw
      rcases hETw with hEw | hTw
      · rcases checkAdm_elim hadmE hz hw hEw hzw with ⟨u', hu', hEu', hu'z⟩
        exact ⟨u', hu', by simp [ET, bitHas_or, hEu'], hu'z⟩
      · by_cases hEz : bitHas E z = true
        · exfalso
          have hno := ((inEscape_spec (hTsubU w hw hTw)).2.2 z hz hEz).1
          rw [hzw] at hno
          cases hno
        · have hEz' : bitHas E z = false := Bool.eq_false_iff.mpr hEz
          by_cases hUz : inEscape n att E z = true
          · rcases hadmT_U z hz hUz ⟨w, hw, hTw, hzw⟩ with ⟨t', ht', hTt', ht'z⟩
            exact ⟨t', ht', by simp [ET, bitHas_or, hTt'], ht'z⟩
          · have hUz' : inEscape n att E z = false := Bool.eq_false_iff.mpr hUz
            simp only [inEscape, decide_eq_true hz, Bool.true_and, hEz',
              Bool.not_false, List.all_eq_false, List.mem_range] at hUz'
            rcases hUz' with ⟨u, hu, hfail⟩
            by_cases hEu : bitHas E u = true
            · simp only [hEu, ↓reduceIte] at hfail
              by_cases huz : afAtt att u z = true
              · exact ⟨u, hu, by simp [ET, bitHas_or, hEu], huz⟩
              · have huz' : afAtt att u z = false := Bool.eq_false_iff.mpr huz
                by_cases hzu : afAtt att z u = true
                · rcases checkAdm_elim hadmE hz hu hEu hzu with ⟨u', hu', hEu', hu'z⟩
                  exact ⟨u', hu', by simp [ET, bitHas_or, hEu'], hu'z⟩
                · have hzu' : afAtt att z u = false := Bool.eq_false_iff.mpr hzu
                  exfalso; apply hfail; simp [huz', hzu']
            · have hEu' : bitHas E u = false := Bool.eq_false_iff.mpr hEu
              exfalso; apply hfail; simp [hEu']
    · have hAtt' : ((List.range n).any fun w => bitHas ET w && afAtt att z w) = false :=
        Bool.eq_false_iff.mpr hAtt
      simp [hAtt']
  have hcontra := hmax ET hET_lt hET_ne hET_sub
  rw [hadmET] at hcontra
  cases hcontra

theorem prf_nonstb_every_escape_strict_attacker (n : Nat) (att : Nat -> Nat)
    (hloop : afLoopless n att) (E x : Nat) (hE : E < 1 <<< n)
    (hprf : checkPrf n att E = true) (hxU : inEscape n att E x = true) :
    ∃ y < n, inEscape n att E y = true ∧ y ≠ x ∧
      afAtt att y x = true ∧ afAtt att x y = false := by
  have hx := (inEscape_spec hxU).1
  let T := 1 <<< x
  have hT_lt : T < 1 <<< n := one_shift_lt hx
  have hne : ∃ w < n, bitHas T w = true := ⟨x, hx, bitHas_one_shift_self x⟩
  have hTsubU : ∀ w < n, bitHas T w = true -> inEscape n att E w = true := by
    intro w _ hTw
    have hweq : w = x := bitHas_one_shift_eq hTw
    subst hweq
    exact hxU
  have hcfT : checkCF n att T = true := by
    simp only [checkCF, List.all_eq_true, List.mem_range]
    intro u hu
    by_cases hTu : bitHas T u = true
    · have hueq : u = x := bitHas_one_shift_eq hTu
      simp only [hTu, ↓reduceIte, List.all_eq_true, List.mem_range]
      intro v _
      by_cases hTv : bitHas T v = true
      · have hveq : v = x := bitHas_one_shift_eq hTv
        rw [hueq, hveq]
        simp [hloop x hx]
      · have hTv' : bitHas T v = false := Bool.eq_false_iff.mpr hTv
        simp [hTv']
    · have hTu' : bitHas T u = false := Bool.eq_false_iff.mpr hTu
      simp [hTu']
  by_cases hex : ∃ y < n, inEscape n att E y = true ∧ afAtt att y x = true ∧ afAtt att x y = false
  · rcases hex with ⟨y, hy, hyU, hyx, hxy⟩
    have hne_yx : y ≠ x := by
      intro heq
      subst heq
      rw [hloop y hy] at hyx
      cases hyx
    exact ⟨y, hy, hyU, hne_yx, hyx, hxy⟩
  · exfalso
    apply prf_nonstb_induced_adm_empty n att E T hE hT_lt hprf hne hTsubU hcfT
    intro z hz hUz ⟨t, _, hTt, hzt⟩
    have hteq : t = x := bitHas_one_shift_eq hTt
    rw [hteq] at hzt
    by_cases hxt : afAtt att x z = true
    · exact ⟨x, hx, bitHas_one_shift_self x, hxt⟩
    · have hxt' : afAtt att x z = false := Bool.eq_false_iff.mpr hxt
      exfalso
      exact hex ⟨z, hz, hUz, hzt, hxt'⟩

theorem prf_nonstb_escape_three_distinct (n : Nat) (att : Nat -> Nat)
    (hloop : afLoopless n att) (E : Nat) (hE : E < 1 <<< n)
    (hprf : checkPrf n att E = true) (hnstb : checkStb n att E = false) :
    ∃ x0 x1 x2, x0 < n ∧ x1 < n ∧ x2 < n ∧
      x0 ≠ x1 ∧ x1 ≠ x2 ∧ x2 ≠ x0 ∧
      inEscape n att E x0 = true ∧ inEscape n att E x1 = true ∧ inEscape n att E x2 = true ∧
      afAtt att x2 x1 = true ∧ afAtt att x1 x0 = true ∧
      afAtt att x0 x1 = false ∧ afAtt att x1 x2 = false := by
  have hadm : checkAdm n att E = true := (Bool.and_eq_true _ _ |>.mp hprf).1
  rcases nonstb_escape_exists n att E hadm hnstb with ⟨x0, hx0, hx0U⟩
  rcases prf_nonstb_every_escape_strict_attacker n att hloop E x0 hE hprf hx0U with
    ⟨x1, hx1, hx1U, h10, ha10, hna01⟩
  rcases prf_nonstb_every_escape_strict_attacker n att hloop E x1 hE hprf hx1U with
    ⟨x2, hx2, hx2U, h21, ha21, hna12⟩
  have h20 : x2 ≠ x0 := by
    intro heq
    subst heq
    rw [ha21] at hna01
    cases hna01
  exact ⟨x0, x1, x2, hx0, hx1, hx2, h10.symm, h21.symm, h20, hx0U, hx1U, hx2U, ha21, ha10, hna01, hna12⟩

theorem bitHas_canonicalSymAtt (n : Nat) (fam : List Nat) {u v : Nat} (hv : v < n) :
    bitHas (canonicalSymAtt n fam u) v = (u != v && !(coOccur fam u v)) := by
  have hstep : ∀ (xs : List Nat) (acc : Nat),
      bitHas (xs.foldl (fun a w => if u != w && !(coOccur fam u w) then a ||| (1 <<< w) else a) acc) v =
      (bitHas acc v || (xs.any (fun w => w == v) && (u != v && !(coOccur fam u v)))) := by
    intro xs
    induction xs with
    | nil =>
      intro acc
      simp
    | cons w ws ih =>
      intro acc
      simp only [List.foldl_cons, List.any_cons]
      rw [ih]
      by_cases hcond : (u != w && !(coOccur fam u w)) = true
      · simp only [hcond, ↓reduceIte, bitHas_or]
        by_cases hwv : w = v
        · subst hwv
          simp [bitHas_one_shift_self, hcond]
        · have hbw : bitHas (1 <<< w) v = false := by
            by_cases ht : bitHas (1 <<< w) v = true
            · exact absurd (bitHas_one_shift_eq ht).symm hwv
            · exact Bool.eq_false_iff.mpr ht
          have hbeq : (w == v) = false := beq_false_of_ne hwv
          simp [hbw, hbeq]
      · have hcond' : (u != w && !(coOccur fam u w)) = false := Bool.eq_false_iff.mpr hcond
        simp only [hcond', Bool.false_eq_true, ↓reduceIte]
        by_cases hwv : w = v
        · subst hwv
          simp [hcond']
        · have hbeq : (w == v) = false := beq_false_of_ne hwv
          simp [hbeq]
  rw [canonicalSymAtt, hstep]
  have hzero : bitHas 0 v = false := by simp [bitHas]
  have hmem : ((List.range n).any (fun w => w == v)) = true := by
    simp only [List.any_eq_true, List.mem_range, beq_iff_eq]
    exact ⟨v, hv, rfl⟩
  simp [hzero, hmem]

theorem no_one_blocker_iff_subset_canonical_stb (n : Nat) (fam : List Nat) (E : Nat)
    (hcompact : ∀ b < n, coOccur fam b b = true)
    (hcfH : checkCF n (canonicalSymAtt n fam) E = true)
    (hmem : listMemNat fam E = true) :
    (∀ b < n, oneBlocker n fam E b = false) ↔ checkStb n (canonicalSymAtt n fam) E = true := by
  constructor
  · intro hnob
    simp only [checkStb, hcfH, Bool.true_and, List.all_eq_true, List.mem_range]
    intro b hb
    by_cases hEb : bitHas E b = true
    · simp [afRange, hEb]
    · have hEb' : bitHas E b = false := Bool.eq_false_iff.mpr hEb
      have hnb := hnob b hb
      simp only [oneBlocker, hmem, decide_eq_true hb, hEb', Bool.not_false,
        hcompact b hb, Bool.true_and, List.all_eq_false, List.mem_range] at hnb
      rcases hnb with ⟨u, hu, hfail⟩
      by_cases hEu : bitHas E u = true
      · simp only [hEu, ↓reduceIte] at hfail
        have hnco : coOccur fam u b = false := by
          by_cases hco : coOccur fam u b = true
          · exact absurd (coOccur_symm fam u b hco) hfail
          · exact Bool.eq_false_iff.mpr hco
        have hne : (u != b) = true := by
          simp only [bne_iff_ne]
          intro heq; subst heq; rw [hEu] at hEb'; cases hEb'
        simp only [afRange, Bool.or_eq_true, List.any_eq_true, List.mem_range, Bool.and_eq_true]
        right
        refine ⟨u, hu, hEu, ?_⟩
        rw [afAtt, bitHas_canonicalSymAtt n fam hb]
        simp [hne, hnco]
      · have hEu' : bitHas E u = false := Bool.eq_false_iff.mpr hEu
        simp [hEu'] at hfail
  · intro hstb b hb
    by_cases hEb : bitHas E b = true
    · simp [oneBlocker, hEb]
    · have hEb' : bitHas E b = false := Bool.eq_false_iff.mpr hEb
      simp only [checkStb, Bool.and_eq_true, List.all_eq_true, List.mem_range] at hstb
      have hr := hstb.2 b hb
      simp only [afRange, hEb', Bool.false_or, List.any_eq_true, List.mem_range, Bool.and_eq_true] at hr
      rcases hr with ⟨u, hu, hEu, hatt⟩
      rw [afAtt, bitHas_canonicalSymAtt n fam hb] at hatt
      simp only [Bool.and_eq_true, Bool.not_eq_true'] at hatt
      have hnco : coOccur fam b u = false := by
        by_cases hco : coOccur fam b u = true
        · have := coOccur_symm fam b u hco
          rw [this] at hatt
          cases hatt.2
        · exact Bool.eq_false_iff.mpr hco
      by_cases h1b : oneBlocker n fam E b = true
      · simp only [oneBlocker, Bool.and_eq_true, List.all_eq_true, List.mem_range] at h1b
        have hbu := h1b.2 u hu
        simp only [hEu, ↓reduceIte] at hbu
        rw [hnco] at hbu
        cases hbu
      · exact Bool.eq_false_iff.mpr h1b

#print axioms nonstb_escape_exists
#print axioms prf_nonstb_induced_adm_empty
#print axioms prf_nonstb_every_escape_strict_attacker
#print axioms prf_nonstb_escape_three_distinct
#print axioms no_one_blocker_iff_subset_canonical_stb

end CompactAFBeyond
