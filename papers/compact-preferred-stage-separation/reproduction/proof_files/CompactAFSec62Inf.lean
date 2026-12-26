/-!
Pure Lean 4 (Init-only, 0 sorryAx) All-`n ≥ 10` Disproof of Baumann et al. (AIJ 2016) Section 6.2:
  $$\forall n \ge 10,\quad \Sigma^{\mathrm{prf}}_{\mathrm{CAF}}(n) \cap \Sigma^{\mathrm{stg}}_{\mathrm{CAF}}(n) \supsetneq \Sigma^{\mathrm{stb}}_{\mathrm{CAF}}(n).$$

Construction (`vertex-4` twin lift of the sharp `n = 10`, `7`-extension counterexample `(f10, h10)`):
  For any `n ≥ 10`, collapse arguments `x ≥ 10` via `norm4 x := if 10 ≤ x then 4 else x`:
  - `F_prf^(n)(u, v) := att10 f10Mask (norm4 u) (norm4 v)` (loopless, `prf`-compact)
  - `H_stg^(n)(u, v) := att10 h10Mask (norm4 u) (norm4 v)` (loopless, `stg`-compact)
  - Both share the exact `7`-extension signature `S_n = {sigExt n k | k < 7}`,
    where `sigExt n 6 = {2, 4, 9} ∪ {10 .. n-1}` and `sigExt n 0..5` stay fixed.
  - Algebraic non-`stb`-realizability (`not_stb_realizable_all_ge_10`):
    `M = {1, 5, 6} ∉ S_n` is pairwise co-occurring in `{sigExt n 1, 2, 3}`, yet every `v < n`
    outside `M` has an extension `E_v ∈ {sigExt n 1, 2, 3}` whose non-`M` part co-occurs with `v`,
    contradicting `stb(G) = S_n` for EVERY `n`-argument AF `G`.
-/

namespace CompactAFSec62Inf

def f10Mask (u : Nat) : Nat :=
  match u with
  | 0 => 708 | 1 => 404 | 2 => 2   | 3 => 544 | 4 => 363
  | 5 => 24  | 6 => 17  | 7 => 257 | 8 => 514 | 9 => 131
  | _ => 0

def h10Mask (u : Nat) : Nat :=
  match u with
  | 0 => 192 | 1 => 400 | 2 => 259 | 3 => 32  | 4 => 200
  | 5 => 528 | 6 => 512 | 7 => 32  | 8 => 12  | 9 => 8
  | _ => 0

def s10Mask (k : Nat) : Nat :=
  match k with
  | 0 => 11   -- {0,1,3}
  | 1 => 35   -- {0,1,5}
  | 2 => 74   -- {1,3,6}
  | 3 => 100  -- {2,5,6}
  | 4 => 204  -- {2,3,6,7}
  | 5 => 289  -- {0,5,8}
  | 6 => 532  -- {2,4,9}
  | _ => 0

def norm4 (x : Nat) : Nat :=
  if 10 ≤ x then 4 else x

def att10 (maskFn : Nat -> Nat) (u v : Nat) : Bool :=
  (maskFn u).testBit v

def liftAtt (maskFn : Nat -> Nat) (u v : Nat) : Bool :=
  att10 maskFn (norm4 u) (norm4 v)

def sigExt (n k x : Nat) : Bool :=
  decide (x < n) && (s10Mask k).testBit (norm4 x)

def checkCF10 (maskFn : Nat -> Nat) (m : Nat) : Bool :=
  (List.range 10).all fun u =>
    if m.testBit u then
      (List.range 10).all fun v =>
        if m.testBit v then !(att10 maskFn u v) else true
    else true

def checkAdm10 (maskFn : Nat -> Nat) (m : Nat) : Bool :=
  checkCF10 maskFn m &&
  (List.range 10).all fun b =>
    if (List.range 10).any fun u => m.testBit u && att10 maskFn b u then
      (List.range 10).any fun u => m.testBit u && att10 maskFn u b
    else true

def inRng10 (maskFn : Nat -> Nat) (m v : Nat) : Bool :=
  m.testBit v || (List.range 10).any fun u => m.testBit u && att10 maskFn u v

def allPow2 (k lo : Nat) (p : Nat -> Bool) : Bool :=
  match k with
  | 0 => p lo
  | k' + 1 => allPow2 k' lo p && allPow2 k' (lo + (1 <<< k')) p

theorem allPow2_true {k lo : Nat} {p : Nat -> Bool}
    (h : allPow2 k lo p = true) {x : Nat} (hx1 : lo ≤ x) (hx2 : x < lo + (1 <<< k)) :
    p x = true := by
  induction k generalizing lo with
  | zero =>
    have hpow : (1 <<< 0) = 1 := by decide
    have heq : x = lo := by omega
    subst heq
    exact h
  | succ k' ih =>
    simp only [allPow2, Bool.and_eq_true] at h
    have hpow : (1 <<< (k' + 1)) = (1 <<< k') + (1 <<< k') := by
      rw [Nat.shiftLeft_eq, Nat.shiftLeft_eq, Nat.one_mul, Nat.one_mul, Nat.pow_succ]; omega
    by_cases hlt : x < lo + (1 <<< k')
    · exact ih h.1 hx1 hlt
    · exact ih h.2 (by omega) (by omega)

-- Fast bitmask versions + verified equivalence to `checkCF10`/`inRng10`
def rngMask10 (maskFn : Nat -> Nat) (m : Nat) : Nat :=
  (List.range 10).foldl (fun acc u => if m.testBit u then acc ||| maskFn u else acc) m

def fastCF10 (maskFn : Nat -> Nat) (m : Nat) : Bool :=
  (List.range 10).all fun u => if m.testBit u then (maskFn u &&& m) == 0 else true

def fastAdm10 (maskFn : Nat -> Nat) (m : Nat) : Bool :=
  checkAdm10 maskFn m

def fastPrf10 (maskFn : Nat -> Nat) (admList : List Nat) (m : Nat) : Bool :=
  checkAdm10 maskFn m &&
  admList.all fun t =>
    if t != m && (m &&& t) == m then false else true

def fastStg10 (maskFn : Nat -> Nat) (cfList : List Nat) (m : Nat) : Bool :=
  checkCF10 maskFn m &&
  cfList.all fun t =>
    let rm := rngMask10 maskFn m
    let rt := rngMask10 maskFn t
    if (rm &&& rt) == rm then rm == rt else true

def f10AdmList : List Nat :=
  [0, 3, 10, 11, 16, 20, 32, 33, 35, 64, 68, 72, 74, 76, 96, 100, 204, 289, 528, 532]

def h10CfList : List Nat :=
  [0, 1, 2, 3, 4, 8, 9, 10, 11, 12, 16, 17, 20, 32, 33, 34, 35, 36, 64, 66, 68, 72, 74, 76,
   96, 98, 100, 128, 132, 136, 140, 192, 196, 200, 204, 256, 257, 272, 273, 288, 289, 320,
   352, 384, 448, 512, 513, 514, 515, 516, 528, 529, 532, 640, 644, 768, 769, 784, 785, 896]

def isInS10 (m : Nat) : Bool :=
  (List.range 7).any fun k => m == s10Mask k

theorem f10_loopless : (List.range 10).all (fun u => !(att10 f10Mask u u)) = true := by decide
theorem h10_loopless : (List.range 10).all (fun u => !(att10 h10Mask u u)) = true := by decide

-- Soundness and completeness of fast filter lists via `allPow2 10`:
theorem f10_admList_complete :
    allPow2 10 0 (fun m => if checkAdm10 f10Mask m then f10AdmList.any (· == m) else true) = true := by
  decide

theorem f10_admList_sound :
    f10AdmList.all (fun m => checkAdm10 f10Mask m) = true := by decide

theorem h10_cfList_complete :
    allPow2 10 0 (fun m => if checkCF10 h10Mask m then h10CfList.any (· == m) else true) = true := by
  decide

theorem h10_cfList_sound :
    h10CfList.all (fun m => checkCF10 h10Mask m) = true := by decide

theorem f10_prf_fast_eq_s10 :
    allPow2 10 0 (fun m => fastPrf10 f10Mask f10AdmList m == isInS10 m) = true := by decide

theorem h10_stg_fast_eq_s10 :
    allPow2 10 0 (fun m => fastStg10 h10Mask h10CfList m == isInS10 m) = true := by decide

theorem s10_compact :
    (List.range 10).all (fun u => (List.range 7).any fun k => (s10Mask k).testBit u) = true := by decide

-- General `n`-argument AF semantics on predicates `T : Nat -> Bool`
def predCF (n : Nat) (att : Nat -> Nat -> Bool) (T : Nat -> Bool) : Prop :=
  ∀ u, u < n -> T u = true -> ∀ v, v < n -> T v = true -> att u v = false

def predAdm (n : Nat) (att : Nat -> Nat -> Bool) (T : Nat -> Bool) : Prop :=
  predCF n att T ∧
  ∀ b, b < n -> (∃ u, u < n ∧ T u = true ∧ att b u = true) ->
    ∃ u', u' < n ∧ T u' = true ∧ att u' b = true

def predPrf (n : Nat) (att : Nat -> Nat -> Bool) (T : Nat -> Bool) : Prop :=
  (∀ x, T x = true -> x < n) ∧
  predAdm n att T ∧
  ∀ T', (∀ x, T' x = true -> x < n) -> (∀ x, T x = true -> T' x = true) ->
    predAdm n att T' -> ∀ x, T' x = true -> T x = true

def predInRng (n : Nat) (att : Nat -> Nat -> Bool) (T : Nat -> Bool) (v : Nat) : Prop :=
  T v = true ∨ ∃ u, u < n ∧ T u = true ∧ att u v = true

def predStg (n : Nat) (att : Nat -> Nat -> Bool) (T : Nat -> Bool) : Prop :=
  (∀ x, T x = true -> x < n) ∧
  predCF n att T ∧
  ∀ T', (∀ x, T' x = true -> x < n) -> predCF n att T' ->
    (∀ v, v < n -> predInRng n att T v -> predInRng n att T' v) ->
    ∀ v, v < n -> predInRng n att T' v -> predInRng n att T v

def predStb (n : Nat) (att : Nat -> Nat -> Bool) (T : Nat -> Bool) : Prop :=
  (∀ x, T x = true -> x < n) ∧
  predCF n att T ∧
  ∀ v, v < n -> predInRng n att T v

-- Computable projection `proj10 n T` (`10`-bit mask `< 1024`)
def hasNorm4 (n : Nat) (T : Nat -> Bool) : Bool :=
  (List.range n).any fun x => decide (norm4 x == 4) && T x

def proj10 (n : Nat) (T : Nat -> Bool) : Nat :=
  (List.range 10).foldl (fun acc i =>
    let on := if i == 4 then hasNorm4 n T else T i
    if on then acc ||| (1 <<< i) else acc) 0

theorem norm4_lt_10 (x : Nat) : norm4 x < 10 := by
  unfold norm4
  split <;> omega

theorem norm4_of_lt_10 {x : Nat} (hx : x < 10) : norm4 x = x := by
  unfold norm4
  split <;> omega

theorem norm4_of_ge_10 {x : Nat} (hx : 10 ≤ x) : norm4 x = 4 := by
  unfold norm4
  simp [hx]

theorem liftAtt_loopless (maskFn : Nat -> Nat)
    (h10 : (List.range 10).all (fun u => !(att10 maskFn u u)) = true) (u : Nat) :
    liftAtt maskFn u u = false := by
  simp only [List.all_eq_true, List.mem_range, Bool.not_eq_true'] at h10
  exact h10 (norm4 u) (norm4_lt_10 u)

theorem bit_foldl_proj10 (n : Nat) (T : Nat -> Bool) (i : Nat) (hi : i < 10) :
    (proj10 n T).testBit i = (if i == 4 then hasNorm4 n T else T i) := by
  have hstep : ∀ (xs : List Nat) (acc : Nat),
      (xs.foldl (fun a j => if (if j == 4 then hasNorm4 n T else T j) then a ||| (1 <<< j) else a) acc).testBit i =
      (acc.testBit i || (xs.any (fun j => j == i) && (if i == 4 then hasNorm4 n T else T i))) := by
    intro xs
    induction xs with
    | nil => intro acc; simp
    | cons j js ih =>
      intro acc
      simp only [List.foldl_cons, List.any_cons]
      rw [ih]
      by_cases hc : (if j == 4 then hasNorm4 n T else T j) = true
      · simp only [hc, ↓reduceIte, Nat.testBit_or]
        by_cases hji : j = i
        · subst hji; rw [hc]; simp [Nat.testBit_shiftLeft]
        · have hb : (1 <<< j).testBit i = false := by
            simp only [Nat.testBit_shiftLeft]
            by_cases hle : j ≤ i
            · have hpos : 0 < i - j := by omega
              have hlt : 1 < 2 ^ (i - j) := by
                calc 1 = 2 ^ 0 := by decide
                  _ < 2 ^ (i - j) := Nat.pow_lt_pow_right (by decide) hpos
              have hdiv : 1 / 2 ^ (i - j) = 0 := Nat.div_eq_of_lt hlt
              simp [Nat.testBit_eq_decide_div_mod_eq, hdiv]
            · simp [hle]
          have hbeq : (j == i) = false := beq_false_of_ne hji
          simp [hb, hbeq]
      · have hc' : (if j == 4 then hasNorm4 n T else T j) = false := Bool.eq_false_iff.mpr hc
        simp only [hc', Bool.false_eq_true, ↓reduceIte]
        by_cases hji : j = i
        · subst hji; rw [hc']; simp
        · have hbeq : (j == i) = false := beq_false_of_ne hji
          simp [hbeq]
  rw [proj10, hstep]
  have hz : (0 : Nat).testBit i = false := by simp
  have hm : ((List.range 10).any (fun j => j == i)) = true := by
    simp only [List.any_eq_true, List.mem_range, beq_iff_eq]
    exact ⟨i, hi, rfl⟩
  simp [hz, hm]

theorem proj10_lt_1024 (n : Nat) (T : Nat -> Bool) : proj10 n T < 1024 := by
  have hbound : ∀ (xs : List Nat) (acc : Nat),
      acc < 1024 -> (∀ x ∈ xs, x < 10) ->
      xs.foldl (fun a j => if (if j == 4 then hasNorm4 n T else T j) then a ||| (1 <<< j) else a) acc < 1024 := by
    intro xs
    induction xs with
    | nil => intro acc ha _; exact ha
    | cons j js ih =>
      intro acc ha hxs
      simp only [List.foldl_cons]
      apply ih
      · have hj : j < 10 := hxs j (by simp)
        cases hc : (if j == 4 then hasNorm4 n T else T j)
        · simp only [Bool.false_eq_true, ↓reduceIte]; exact ha
        · simp only [↓reduceIte]
          have hpow : 1 <<< j < 2 ^ 10 := by
            rw [Nat.shiftLeft_eq, Nat.one_mul]
            exact Nat.pow_lt_pow_right (by decide) hj
          exact Nat.or_lt_two_pow ha hpow
      · intro x hx; exact hxs x (by simp [hx])
  exact hbound (List.range 10) 0 (by decide) (fun x hx => List.mem_range.mp hx)

theorem testBit_proj10_iff {n : Nat} (hn : 10 ≤ n) (T : Nat -> Bool) {i : Nat} (hi : i < 10) :
    (proj10 n T).testBit i = true ↔ ∃ x, x < n ∧ T x = true ∧ norm4 x = i := by
  rw [bit_foldl_proj10 n T i hi]
  by_cases hi4 : i = 4
  · subst hi4
    simp only [beq_self_eq_true, ↓reduceIte, hasNorm4, List.any_eq_true, List.mem_range,
      Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq]
    constructor
    · rintro ⟨x, hxn, hnx, hTx⟩; exact ⟨x, hxn, hTx, hnx⟩
    · rintro ⟨x, hxn, hTx, hnx⟩; exact ⟨x, hxn, hnx, hTx⟩
  · have hbeq : (i == 4) = false := beq_false_of_ne hi4
    simp only [hbeq, Bool.false_eq_true, ↓reduceIte]
    constructor
    · intro hTi
      exact ⟨i, Nat.lt_of_lt_of_le hi hn, hTi, norm4_of_lt_10 hi⟩
    · rintro ⟨x, _, hTx, hnx⟩
      have hx10 : x < 10 := by
        unfold norm4 at hnx
        split at hnx
        · exact absurd hnx.symm hi4
        · omega
      rw [norm4_of_lt_10 hx10] at hnx
      subst hnx
      exact hTx

theorem proj10_of_norm4 {n : Nat} (hn : 10 ≤ n) {T : Nat -> Bool} {x : Nat}
    (hx : x < n) (hTx : T x = true) :
    (proj10 n T).testBit (norm4 x) = true := by
  exact (testBit_proj10_iff hn T (norm4_lt_10 x)).mpr ⟨x, hx, hTx, rfl⟩

theorem testBit_false_of_ge10 {m i : Nat} (hm : m < 1024) (hi : 10 ≤ i) :
    m.testBit i = false := by
  have hp : 1024 ≤ 2 ^ i := by
    calc (1024 : Nat) = 2 ^ 10 := by decide
      _ ≤ 2 ^ i := Nat.pow_le_pow_right (by decide) hi
  have hdiv : m / 2 ^ i = 0 := Nat.div_eq_of_lt (Nat.lt_of_lt_of_le hm hp)
  simp [Nat.testBit_eq_decide_div_mod_eq, hdiv]

theorem s10Mask_lt_1024 {k : Nat} (hk : k < 7) : s10Mask k < 1024 := by
  match k with
  | 0 | 1 | 2 | 3 | 4 | 5 | 6 => decide
  | _ + 7 => omega

-- Fast equivalence helpers
theorem checkCF10_iff (maskFn : Nat -> Nat) (m : Nat) :
    checkCF10 maskFn m = true ↔
    ∀ u, u < 10 -> m.testBit u = true -> ∀ v, v < 10 -> m.testBit v = true -> att10 maskFn u v = false := by
  simp only [checkCF10, List.all_eq_true, List.mem_range]
  constructor
  · intro h u hu hmu v hv hmv
    have h1 := h u hu; simp only [hmu, ↓reduceIte, List.all_eq_true, List.mem_range] at h1
    have h2 := h1 v hv; simp only [hmv, ↓reduceIte, Bool.not_eq_true'] at h2
    exact h2
  · intro h u hu
    by_cases hmu : m.testBit u = true
    · simp only [hmu, ↓reduceIte, List.all_eq_true, List.mem_range]; intro v hv
      by_cases hmv : m.testBit v = true
      · simp only [hmv, ↓reduceIte, Bool.not_eq_true']; exact h u hu hmu v hv hmv
      · have hmv' : m.testBit v = false := Bool.eq_false_iff.mpr hmv; simp [hmv']
    · have hmu' : m.testBit u = false := Bool.eq_false_iff.mpr hmu; simp [hmu']

theorem checkAdm10_iff (maskFn : Nat -> Nat) (m : Nat) :
    checkAdm10 maskFn m = true ↔
    checkCF10 maskFn m = true ∧
    ∀ b, b < 10 -> (∃ u, u < 10 ∧ m.testBit u = true ∧ att10 maskFn b u = true) ->
      ∃ u', u' < 10 ∧ m.testBit u' = true ∧ att10 maskFn u' b = true := by
  simp only [checkAdm10, Bool.and_eq_true, List.all_eq_true, List.mem_range]
  constructor
  · rintro ⟨hcf, hdef⟩
    refine ⟨hcf, fun b hb hex => ?_⟩
    have h1 := hdef b hb
    have hcond : ((List.range 10).any fun u => m.testBit u && att10 maskFn b u) = true := by
      simp only [List.any_eq_true, List.mem_range, Bool.and_eq_true]; exact hex
    simp only [hcond, ↓reduceIte, List.any_eq_true, List.mem_range, Bool.and_eq_true] at h1
    exact h1
  · rintro ⟨hcf, hdef⟩
    refine ⟨hcf, fun b hb => ?_⟩
    by_cases hcond : ((List.range 10).any fun u => m.testBit u && att10 maskFn b u) = true
    · simp only [hcond, ↓reduceIte, List.any_eq_true, List.mem_range, Bool.and_eq_true]
      simp only [List.any_eq_true, List.mem_range, Bool.and_eq_true] at hcond
      exact hdef b hb hcond
    · have hcond' : ((List.range 10).any fun u => m.testBit u && att10 maskFn b u) = false :=
        Bool.eq_false_iff.mpr hcond
      simp [hcond']

theorem inRng10_iff (maskFn : Nat -> Nat) (m v : Nat) :
    inRng10 maskFn m v = true ↔
    m.testBit v = true ∨ ∃ u, u < 10 ∧ m.testBit u = true ∧ att10 maskFn u v = true := by
  simp [inRng10, Bool.or_eq_true, List.any_eq_true, List.mem_range, Bool.and_eq_true]

theorem rngMask10_testBit (maskFn : Nat -> Nat) (m v : Nat) :
    (rngMask10 maskFn m).testBit v = inRng10 maskFn m v := by
  have hstep : ∀ (xs : List Nat) (acc : Nat),
      (xs.foldl (fun a u => if m.testBit u then a ||| maskFn u else a) acc).testBit v =
      (acc.testBit v || xs.any fun u => m.testBit u && (maskFn u).testBit v) := by
    intro xs
    induction xs with
    | nil => intro acc; simp
    | cons u us ih =>
      intro acc
      simp only [List.foldl_cons, List.any_cons]
      rw [ih]
      by_cases hmu : m.testBit u = true
      · simp [hmu, Nat.testBit_or, Bool.or_assoc]
      · have hmu' : m.testBit u = false := Bool.eq_false_iff.mpr hmu
        simp [hmu']
  rw [rngMask10, hstep]
  rfl

theorem submask_lt_and_eq {m t : Nat} (hm : m < 1024) (_ht : t < 1024) :
    ((m &&& t) == m) = true ↔ ∀ i, i < 10 -> m.testBit i = true -> t.testBit i = true := by
  constructor
  · intro heq i _ hmi
    have h1 := congrArg (fun x => x.testBit i) (beq_iff_eq.mp heq)
    simp only [Nat.testBit_and] at h1
    rw [hmi, Bool.true_and] at h1
    exact h1
  · intro hsub
    apply beq_iff_eq.mpr
    apply Nat.eq_of_testBit_eq
    intro i
    simp only [Nat.testBit_and]
    by_cases hi : i < 10
    · by_cases hmi : m.testBit i = true
      · simp [hmi, hsub i hi hmi]
      · have hmi' : m.testBit i = false := Bool.eq_false_iff.mpr hmi
        simp [hmi']
    · have hge : 10 ≤ i := by omega
      have hm0 : m.testBit i = false := testBit_false_of_ge10 hm hge
      simp [hm0]

theorem predCF_lift_iff {n : Nat} (hn : 10 ≤ n) (maskFn : Nat -> Nat) (T : Nat -> Bool)
    (_hT : ∀ x, T x = true -> x < n) :
    predCF n (liftAtt maskFn) T ↔ checkCF10 maskFn (proj10 n T) = true := by
  rw [checkCF10_iff]
  constructor
  · intro hcf u hu hpu v hv hpv
    rcases (testBit_proj10_iff hn T hu).mp hpu with ⟨x, hxn, hTx, rfl⟩
    rcases (testBit_proj10_iff hn T hv).mp hpv with ⟨y, hyn, hTy, rfl⟩
    exact hcf x hxn hTx y hyn hTy
  · intro hcf x hxn hTx y hyn hTy
    exact hcf (norm4 x) (norm4_lt_10 x) (proj10_of_norm4 hn hxn hTx)
      (norm4 y) (norm4_lt_10 y) (proj10_of_norm4 hn hyn hTy)

theorem predAdm_lift_iff {n : Nat} (hn : 10 ≤ n) (maskFn : Nat -> Nat) (T : Nat -> Bool)
    (hT : ∀ x, T x = true -> x < n) :
    predAdm n (liftAtt maskFn) T ↔ checkAdm10 maskFn (proj10 n T) = true := by
  rw [checkAdm10_iff]
  unfold predAdm
  rw [predCF_lift_iff hn maskFn T hT]
  constructor
  · rintro ⟨hcf, hdef⟩
    refine ⟨hcf, fun b hb ⟨u, hu, hpu, hbu⟩ => ?_⟩
    rcases (testBit_proj10_iff hn T hu).mp hpu with ⟨x, hxn, hTx, hnx⟩
    have hbn : b < n := Nat.lt_of_lt_of_le hb hn
    have hatt : liftAtt maskFn b x = true := by
      unfold liftAtt; rw [norm4_of_lt_10 hb, hnx]; exact hbu
    rcases hdef b hbn ⟨x, hxn, hTx, hatt⟩ with ⟨y, hyn, hTy, hyb⟩
    refine ⟨norm4 y, norm4_lt_10 y, proj10_of_norm4 hn hyn hTy, ?_⟩
    unfold liftAtt at hyb; rw [norm4_of_lt_10 hb] at hyb; exact hyb
  · rintro ⟨hcf, hdef⟩
    refine ⟨hcf, fun b hbn ⟨x, hxn, hTx, hbx⟩ => ?_⟩
    have hnb_lt : norm4 b < 10 := norm4_lt_10 b
    rcases hdef (norm4 b) hnb_lt ⟨norm4 x, norm4_lt_10 x, proj10_of_norm4 hn hxn hTx, hbx⟩
      with ⟨u', hu', hpu', hu'b⟩
    rcases (testBit_proj10_iff hn T hu').mp hpu' with ⟨y, hyn, hTy, hny⟩
    refine ⟨y, hyn, hTy, ?_⟩
    unfold liftAtt; rw [hny]; exact hu'b

theorem norm4_rep_of_sat {n : Nat} (T : Nat -> Bool) {w : Nat} (hwn : w < n)
    (hw : T w = true ∨ decide (norm4 w == 4) = true ∧ hasNorm4 n T = true) :
    ∃ w0, w0 < n ∧ T w0 = true ∧ norm4 w0 = norm4 w := by
  rcases hw with hTw | ⟨hnw4, hh4⟩
  · exact ⟨w, hwn, hTw, rfl⟩
  · simp only [hasNorm4, List.any_eq_true, List.mem_range, Bool.and_eq_true, decide_eq_true_eq,
      beq_iff_eq] at hh4
    rcases hh4 with ⟨w0, hw0n, hnw0, hTw0⟩
    have hw4 : norm4 w = 4 := beq_iff_eq.mp (decide_eq_true_eq.mp hnw4)
    exact ⟨w0, hw0n, hTw0, by rw [hnw0, hw4]⟩

theorem predCF_lift_sat4 {n : Nat} (_hn : 10 ≤ n) (maskFn : Nat -> Nat) (T : Nat -> Bool)
    (hcf : predCF n (liftAtt maskFn) T) :
    predCF n (liftAtt maskFn) (fun x => decide (x < n) && (T x || (decide (norm4 x == 4) && hasNorm4 n T))) := by
  intro u hu hTu v hv hTv
  simp only [Bool.and_eq_true, decide_eq_true_eq, Bool.or_eq_true] at hTu hTv
  rcases norm4_rep_of_sat T hu hTu.2 with ⟨u0, hu0n, hTu0, hnu0⟩
  rcases norm4_rep_of_sat T hv hTv.2 with ⟨v0, hv0n, hTv0, hnv0⟩
  unfold liftAtt
  rw [← hnu0, ← hnv0]
  exact hcf u0 hu0n hTu0 v0 hv0n hTv0

theorem predAdm_lift_sat4 {n : Nat} (hn : 10 ≤ n) (maskFn : Nat -> Nat) (T : Nat -> Bool)
    (hadm : predAdm n (liftAtt maskFn) T) :
    predAdm n (liftAtt maskFn) (fun x => decide (x < n) && (T x || (decide (norm4 x == 4) && hasNorm4 n T))) := by
  refine ⟨predCF_lift_sat4 hn maskFn T hadm.1, fun b hb ⟨u, hu, hTu', hbu⟩ => ?_⟩
  simp only [Bool.and_eq_true, decide_eq_true_eq, Bool.or_eq_true] at hTu'
  rcases norm4_rep_of_sat T hu hTu'.2 with ⟨u0, hu0n, hTu0, hnu0⟩
  have hbu0 : liftAtt maskFn b u0 = true := by unfold liftAtt; rw [hnu0]; exact hbu
  rcases hadm.2 b hb ⟨u0, hu0n, hTu0, hbu0⟩ with ⟨y, hyn, hTy, hyb⟩
  exact ⟨y, hyn, by simp [hyn, hTy], hyb⟩

theorem sigExt_proj10 {n : Nat} (hn : 10 ≤ n) {k : Nat} (hk : k < 7) :
    proj10 n (sigExt n k) = s10Mask k := by
  apply Nat.eq_of_testBit_eq
  intro i
  by_cases hi : i < 10
  · rw [bit_foldl_proj10 n (sigExt n k) i hi]
    by_cases hi4 : i = 4
    · subst hi4
      simp only [beq_self_eq_true, ↓reduceIte]
      by_cases hk4 : (s10Mask k).testBit 4 = true
      · have h4n : 4 < n := Nat.lt_of_lt_of_le (by decide) hn
        have hhas : hasNorm4 n (sigExt n k) = true := by
          simp only [hasNorm4, List.any_eq_true, List.mem_range, Bool.and_eq_true,
            decide_eq_true_eq, beq_iff_eq]
          refine ⟨4, h4n, rfl, ?_⟩
          simp [sigExt, h4n, norm4_of_lt_10 (by decide : 4 < 10), hk4]
        rw [hhas, hk4]
      · have hk4' : (s10Mask k).testBit 4 = false := Bool.eq_false_iff.mpr hk4
        have hhas : hasNorm4 n (sigExt n k) = false := by
          by_cases ht : hasNorm4 n (sigExt n k) = true
          · simp only [hasNorm4, List.any_eq_true, List.mem_range, Bool.and_eq_true,
              decide_eq_true_eq, beq_iff_eq] at ht
            rcases ht with ⟨x, _, hnx, hsig⟩
            simp only [sigExt, Bool.and_eq_true, decide_eq_true_eq] at hsig
            rw [hnx, hk4'] at hsig
            cases hsig.2
          · exact Bool.eq_false_iff.mpr ht
        rw [hhas, hk4']
    · have hbeq : (i == 4) = false := beq_false_of_ne hi4
      simp [hbeq, sigExt, Nat.lt_of_lt_of_le hi hn, norm4_of_lt_10 hi]
  · have hge : 10 ≤ i := by omega
    rw [testBit_false_of_ge10 (proj10_lt_1024 n (sigExt n k)) hge]
    rw [testBit_false_of_ge10 (s10Mask_lt_1024 hk) hge]

theorem sigExt_bounded (n k x : Nat) (hx : sigExt n k x = true) : x < n := by
  simp only [sigExt, Bool.and_eq_true, decide_eq_true_eq] at hx
  exact hx.1

theorem lift_prf_sound {n : Nat} (hn : 10 ≤ n) {k : Nat} (hk : k < 7) :
    predPrf n (liftAtt f10Mask) (sigExt n k) := by
  have hbnd := sigExt_bounded n k
  have hsk : s10Mask k < 1024 := s10Mask_lt_1024 hk
  have hfast : fastPrf10 f10Mask f10AdmList (s10Mask k) = true := by
    have h1 := beq_iff_eq.mp (allPow2_true f10_prf_fast_eq_s10 (Nat.zero_le _) hsk)
    have h2 : isInS10 (s10Mask k) = true := by
      simp only [isInS10, List.any_eq_true, List.mem_range, beq_iff_eq]
      exact ⟨k, hk, rfl⟩
    rw [h1, h2]
  simp only [fastPrf10, Bool.and_eq_true, List.all_eq_true] at hfast
  have hadm10 : checkAdm10 f10Mask (s10Mask k) = true := hfast.1
  have hadm : predAdm n (liftAtt f10Mask) (sigExt n k) := by
    rw [predAdm_lift_iff hn f10Mask (sigExt n k) hbnd, sigExt_proj10 hn hk]
    exact hadm10
  refine ⟨hbnd, hadm, fun T' hT'bnd hsub hT'adm x hxT' => ?_⟩
  let m' := proj10 n T'
  have hm'lt : m' < 1024 := proj10_lt_1024 n T'
  have hm'adm : checkAdm10 f10Mask m' = true :=
    (predAdm_lift_iff hn f10Mask T' hT'bnd).mp hT'adm
  have hm'in : m' ∈ f10AdmList := by
    have hcomp := allPow2_true f10_admList_complete (Nat.zero_le _) hm'lt
    simp only [hm'adm, ↓reduceIte, List.any_eq_true, beq_iff_eq] at hcomp
    rcases hcomp with ⟨y, hy, rfl⟩
    exact hy
  have hsub10 : ((s10Mask k &&& m') == s10Mask k) = true := by
    rw [submask_lt_and_eq hsk hm'lt]
    intro i hi hbi
    rw [← sigExt_proj10 hn hk] at hbi
    rcases (testBit_proj10_iff hn (sigExt n k) hi).mp hbi with ⟨w, hwn, hws, hnw⟩
    exact (testBit_proj10_iff hn T' hi).mpr ⟨w, hwn, hsub w hws, hnw⟩
  have heq : m' = s10Mask k := by
    by_cases he : m' = s10Mask k
    · exact he
    · exfalso
      have hfail := hfast.2 m' hm'in
      have hne_b : (m' != s10Mask k) = true := bne_iff_ne.mpr he
      simp [hne_b, hsub10] at hfail
  have hxt'n : x < n := hT'bnd x hxT'
  have hbit : (s10Mask k).testBit (norm4 x) = true := by
    rw [← heq]
    exact proj10_of_norm4 hn hxt'n hxT'
  simp [sigExt, hxt'n, hbit]

theorem lift_prf_complete {n : Nat} (hn : 10 ≤ n) {T : Nat -> Bool}
    (hprf : predPrf n (liftAtt f10Mask) T) :
    ∃ k < 7, ∀ x, T x = sigExt n k x := by
  rcases hprf with ⟨hTbnd, hTadm, hTmax⟩
  let m := proj10 n T
  have hmlt : m < 1024 := proj10_lt_1024 n T
  have hm_adm : checkAdm10 f10Mask m = true := (predAdm_lift_iff hn f10Mask T hTbnd).mp hTadm
  have hm_prf : fastPrf10 f10Mask f10AdmList m = true := by
    simp only [fastPrf10, hm_adm, Bool.true_and, List.all_eq_true]
    intro t ht_in
    by_cases hcond : (t != m && (m &&& t) == m) = true
    · exfalso
      simp only [Bool.and_eq_true, bne_iff_ne] at hcond
      have ht_adm : checkAdm10 f10Mask t = true := List.all_eq_true.mp f10_admList_sound t ht_in
      have ht_lt : t < 1024 := by
        have : f10AdmList.all (· < 1024) = true := by decide
        exact decide_eq_true_eq.mp (List.all_eq_true.mp this t ht_in)
      let T' : Nat -> Bool := fun x => decide (x < n) && (T x || t.testBit (norm4 x))
      have hT'bnd : ∀ x, T' x = true -> x < n := fun x hx =>
        decide_eq_true_eq.mp (Bool.and_eq_true _ _ |>.mp hx).1
      have hprojT' : proj10 n T' = t := by
        apply Nat.eq_of_testBit_eq
        intro i
        by_cases hi : i < 10
        · apply Bool.eq_iff_iff.mpr
          rw [testBit_proj10_iff hn T' hi]
          constructor
          · rintro ⟨x, hxn, hTx', hnx⟩
            simp only [T', Bool.and_eq_true, decide_eq_true_eq, Bool.or_eq_true] at hTx'
            rcases hTx'.2 with hTx | hbit
            · have hmi := proj10_of_norm4 hn hxn hTx
              rw [hnx] at hmi
              exact ((submask_lt_and_eq hmlt ht_lt).mp hcond.2) i hi hmi
            · rw [← hnx]; exact hbit
          · intro hti
            refine ⟨i, Nat.lt_of_lt_of_le hi hn, ?_, norm4_of_lt_10 hi⟩
            simp [T', Nat.lt_of_lt_of_le hi hn, norm4_of_lt_10 hi, hti]
        · have hge : 10 ≤ i := by omega
          rw [testBit_false_of_ge10 (proj10_lt_1024 n T') hge]
          rw [testBit_false_of_ge10 ht_lt hge]
      have hT'adm : predAdm n (liftAtt f10Mask) T' := by
        rw [predAdm_lift_iff hn f10Mask T' hT'bnd, hprojT']
        exact ht_adm
      have hTsubT' : ∀ x, T x = true -> T' x = true := fun x hx => by
        simp [T', hTbnd x hx, hx]
      have hT'eqT := hTmax T' hT'bnd hTsubT' hT'adm
      have heq_proj : proj10 n T' = proj10 n T := by
        congr 1; funext x
        exact Bool.eq_iff_iff.mpr ⟨fun h => hT'eqT x h, fun h => hTsubT' x h⟩
      rw [hprojT'] at heq_proj
      exact hcond.1 heq_proj
    · have hcond' : (t != m && (m &&& t) == m) = false := Bool.eq_false_iff.mpr hcond
      simp [hcond']
  have his : isInS10 m = true := by
    have h1 := beq_iff_eq.mp (allPow2_true f10_prf_fast_eq_s10 (Nat.zero_le _) hmlt)
    rw [← h1, hm_prf]
  simp only [isInS10, List.any_eq_true, List.mem_range, beq_iff_eq] at his
  rcases his with ⟨k, hk, hmk⟩
  have hT_sub : ∀ x, T x = true -> sigExt n k x = true := fun x hTx => by
    have hxn := hTbnd x hTx
    have hm_bit : m.testBit (norm4 x) = true := proj10_of_norm4 hn hxn hTx
    rw [hmk] at hm_bit
    simp [sigExt, hxn, hm_bit]
  let Tsat : Nat -> Bool := fun x => decide (x < n) && (T x || (decide (norm4 x == 4) && hasNorm4 n T))
  have hT_sat : predAdm n (liftAtt f10Mask) Tsat := predAdm_lift_sat4 hn f10Mask T hTadm
  have hTsat_bnd : ∀ x, Tsat x = true -> x < n := fun x hx =>
    decide_eq_true_eq.mp (Bool.and_eq_true _ _ |>.mp hx).1
  have hT_le_Tsat : ∀ x, T x = true -> Tsat x = true := fun x hx => by
    simp [Tsat, hTbnd x hx, hx]
  have hTsat_eq : ∀ x, Tsat x = true -> T x = true := hTmax Tsat hTsat_bnd hT_le_Tsat hT_sat
  refine ⟨k, hk, fun x => Bool.eq_iff_iff.mpr ⟨hT_sub x, fun hsig => ?_⟩⟩
  have hxn := sigExt_bounded n k x hsig
  simp only [sigExt, Bool.and_eq_true, decide_eq_true_eq] at hsig
  have hm_bit : m.testBit (norm4 x) = true := by rw [hmk]; exact hsig.2
  rcases (testBit_proj10_iff hn T (norm4_lt_10 x)).mp hm_bit with ⟨w, hwn, hTw, hnw⟩
  by_cases hn4 : norm4 x = 4
  · have hhas : hasNorm4 n T = true := by
      simp only [hasNorm4, List.any_eq_true, List.mem_range, Bool.and_eq_true,
        decide_eq_true_eq, beq_iff_eq]
      exact ⟨w, hwn, by rw [hnw, hn4], hTw⟩
    apply hTsat_eq x
    simp [Tsat, hxn, hn4, hhas]
  · have hx10 : x < 10 := by
      unfold norm4 at hn4
      split at hn4
      · exact absurd rfl hn4
      · omega
    have hw10 : w < 10 := by
      unfold norm4 at hnw
      split at hnw
      · exact absurd hnw.symm hn4
      · omega
    rw [norm4_of_lt_10 hx10, norm4_of_lt_10 hw10] at hnw
    subst hnw
    exact hTw

-- Range bridge & Stage lifting for `h10Mask` (`∀ n ≥ 10`)
theorem predInRng_lift_iff {n : Nat} (hn : 10 ≤ n) (maskFn : Nat -> Nat) (T : Nat -> Bool)
    (_hT : ∀ x, T x = true -> x < n)
    (hsat4 : hasNorm4 n T = true -> ∀ x, x < n -> norm4 x = 4 -> T x = true)
    {v : Nat} (hv : v < n) :
    predInRng n (liftAtt maskFn) T v ↔ inRng10 maskFn (proj10 n T) (norm4 v) = true := by
  rw [inRng10_iff]
  unfold predInRng
  constructor
  · rintro (hTv | ⟨u, hun, hTu, huv⟩)
    · left; exact proj10_of_norm4 hn hv hTv
    · right; exact ⟨norm4 u, norm4_lt_10 u, proj10_of_norm4 hn hun hTu, huv⟩
  · rintro (hpv | ⟨u10, hu10, hpu10, hu10v⟩)
    · left
      by_cases hv4 : norm4 v = 4
      · have hhas : hasNorm4 n T = true := by
          rcases (testBit_proj10_iff hn T (norm4_lt_10 v)).mp hpv with ⟨w, hwn, hTw, hnw⟩
          simp only [hasNorm4, List.any_eq_true, List.mem_range, Bool.and_eq_true,
            decide_eq_true_eq, beq_iff_eq]
          exact ⟨w, hwn, by rw [hnw, hv4], hTw⟩
        exact hsat4 hhas v hv hv4
      · have hv10 : v < 10 := by
          unfold norm4 at hv4
          split at hv4
          · exact absurd rfl hv4
          · omega
        rw [norm4_of_lt_10 hv10] at hpv
        rcases (testBit_proj10_iff hn T hv10).mp hpv with ⟨w, hwn, hTw, hnw⟩
        have hw10 : w < 10 := by
          by_cases hwlt : w < 10
          · exact hwlt
          · exfalso
            have hnw4 : norm4 w = 4 := norm4_of_ge_10 (Nat.le_of_not_lt hwlt)
            exact hv4 (by rw [norm4_of_lt_10 hv10, ← hnw, hnw4])
        rw [norm4_of_lt_10 hw10] at hnw
        subst hnw; exact hTw
    · right
      rcases (testBit_proj10_iff hn T hu10).mp hpu10 with ⟨u, hun, hTu, hnu⟩
      refine ⟨u, hun, hTu, ?_⟩
      unfold liftAtt; rw [hnu]; exact hu10v

theorem sigExt_sat4 {n : Nat} (_hn : 10 ≤ n) {k : Nat} (_hk : k < 7)
    (hhas : hasNorm4 n (sigExt n k) = true) :
    ∀ x, x < n -> norm4 x = 4 -> sigExt n k x = true := by
  intro x hxn hx4
  simp only [hasNorm4, List.any_eq_true, List.mem_range, Bool.and_eq_true,
    decide_eq_true_eq, beq_iff_eq] at hhas
  rcases hhas with ⟨w, _, hnw, hsig⟩
  simp only [sigExt, Bool.and_eq_true, decide_eq_true_eq] at hsig
  rw [hnw] at hsig
  simp [sigExt, hxn, hx4, hsig.2]

theorem h10_self4_cf_no_att4 :
    ∀ u, u < 10 -> ∀ m, m < 1024 -> checkCF10 h10Mask m = true ->
      m.testBit 4 = true -> m.testBit u = true -> att10 h10Mask u 4 = false := by
  intro u hu m _ hcf hm4 hmu
  exact (checkCF10_iff h10Mask m).mp hcf u hu hmu 4 (by decide) hm4

theorem sat4_of_predStg_h10 {n : Nat} (hn : 10 ≤ n) {T : Nat -> Bool}
    (hst : predStg n (liftAtt h10Mask) T) :
    hasNorm4 n T = true -> ∀ x, x < n -> norm4 x = 4 -> T x = true := by
  intro hhas x hxn hx4
  rcases hst with ⟨hTbnd, hTcf, hTmax⟩
  let Tsat : Nat -> Bool := fun y => decide (y < n) && (T y || (decide (norm4 y == 4) && hasNorm4 n T))
  have hTsat_bnd : ∀ y, Tsat y = true -> y < n := fun y hy =>
    decide_eq_true_eq.mp (Bool.and_eq_true _ _ |>.mp hy).1
  have hTsat_cf : predCF n (liftAtt h10Mask) Tsat := predCF_lift_sat4 hn h10Mask T hTcf
  have hsub : ∀ v, v < n -> predInRng n (liftAtt h10Mask) T v -> predInRng n (liftAtt h10Mask) Tsat v := by
    intro v _ hvr
    rcases hvr with hTv | ⟨u, hun, hTu, huv⟩
    · left; simp [Tsat, hTbnd v hTv, hTv]
    · right; exact ⟨u, hun, by simp [Tsat, hun, hTu], huv⟩
  have hback := hTmax Tsat hTsat_bnd hTsat_cf hsub x hxn (Or.inl (by simp [Tsat, hxn, hx4, hhas]))
  rcases hback with hTx | ⟨u, hun, hTu, hux⟩
  · exact hTx
  · exfalso
    simp only [hasNorm4, List.any_eq_true, List.mem_range, Bool.and_eq_true,
      decide_eq_true_eq, beq_iff_eq] at hhas
    rcases hhas with ⟨w, hwn, hnw, hTw⟩
    have hcontra := hTcf u hun hTu w hwn hTw
    unfold liftAtt at hux hcontra
    rw [hx4] at hux
    rw [hnw] at hcontra
    rw [hux] at hcontra
    cases hcontra

theorem predCF_sub_rng_checkStg {n : Nat} (hn : 10 ≤ n) {T : Nat -> Bool}
    (hTbnd : ∀ x, T x = true -> x < n) (hTcf : predCF n (liftAtt h10Mask) T)
    (hsat4 : hasNorm4 n T = true -> ∀ x, x < n -> norm4 x = 4 -> T x = true)
    (hmax : ∀ T', (∀ x, T' x = true -> x < n) -> predCF n (liftAtt h10Mask) T' ->
      (∀ v, v < n -> predInRng n (liftAtt h10Mask) T v -> predInRng n (liftAtt h10Mask) T' v) ->
      ∀ v, v < n -> predInRng n (liftAtt h10Mask) T' v -> predInRng n (liftAtt h10Mask) T v) :
    fastStg10 h10Mask h10CfList (proj10 n T) = true := by
  have hmcf : checkCF10 h10Mask (proj10 n T) = true := (predCF_lift_iff hn h10Mask T hTbnd).mp hTcf
  dsimp only [fastStg10]
  rw [hmcf, Bool.true_and, List.all_eq_true]
  intro t ht_in
  have ht_cf : checkCF10 h10Mask t = true := List.all_eq_true.mp h10_cfList_sound t ht_in
  have ht_lt : t < 1024 := by
    have : h10CfList.all (· < 1024) = true := by decide
    exact decide_eq_true_eq.mp (List.all_eq_true.mp this t ht_in)
  let T' : Nat -> Bool := fun x => decide (x < n) && t.testBit (norm4 x)
  have hT'bnd : ∀ x, T' x = true -> x < n := fun x hx =>
    decide_eq_true_eq.mp (Bool.and_eq_true _ _ |>.mp hx).1
  have hprojT' : proj10 n T' = t := by
    apply Nat.eq_of_testBit_eq
    intro i
    by_cases hi : i < 10
    · apply Bool.eq_iff_iff.mpr
      rw [testBit_proj10_iff hn T' hi]
      constructor
      · rintro ⟨x, _, hTx', rfl⟩
        exact (Bool.and_eq_true _ _ |>.mp hTx').2
      · intro hti
        refine ⟨i, Nat.lt_of_lt_of_le hi hn, ?_, norm4_of_lt_10 hi⟩
        simp [T', Nat.lt_of_lt_of_le hi hn, norm4_of_lt_10 hi, hti]
    · have hge : 10 ≤ i := by omega
      rw [testBit_false_of_ge10 (proj10_lt_1024 n T') hge]
      rw [testBit_false_of_ge10 ht_lt hge]
  have hT'sat4 : hasNorm4 n T' = true -> ∀ x, x < n -> norm4 x = 4 -> T' x = true := by
    intro hhas x hxn hx4
    simp only [hasNorm4, List.any_eq_true, List.mem_range, Bool.and_eq_true,
      decide_eq_true_eq, beq_iff_eq] at hhas
    rcases hhas with ⟨w, _, hnw, hTw⟩
    simp only [T', Bool.and_eq_true, decide_eq_true_eq] at hTw
    rw [hnw] at hTw
    simp [T', hxn, hx4, hTw.2]
  have hT'cf : predCF n (liftAtt h10Mask) T' := by
    rw [predCF_lift_iff hn h10Mask T' hT'bnd, hprojT']; exact ht_cf
  let rm := rngMask10 h10Mask (proj10 n T)
  let rt := rngMask10 h10Mask t
  by_cases hsub : (rm &&& rt == rm) = true
  · have hrm_lt : rm < 1024 := by
      have hall : allPow2 10 0 (fun z => decide (rngMask10 h10Mask z < 1024)) = true := by decide
      exact decide_eq_true_eq.mp (allPow2_true hall (Nat.zero_le _) (proj10_lt_1024 n T))
    have hrt_lt : rt < 1024 := by
      have hall : allPow2 10 0 (fun z => decide (rngMask10 h10Mask z < 1024)) = true := by decide
      exact decide_eq_true_eq.mp (allPow2_true hall (Nat.zero_le _) ht_lt)
    have hsub_bits := (submask_lt_and_eq hrm_lt hrt_lt).mp hsub
    have hSubPred : ∀ v, v < n -> predInRng n (liftAtt h10Mask) T v -> predInRng n (liftAtt h10Mask) T' v := by
      intro v hv hvr
      rw [predInRng_lift_iff hn h10Mask T hTbnd hsat4 hv] at hvr
      rw [predInRng_lift_iff hn h10Mask T' hT'bnd hT'sat4 hv, hprojT', ← rngMask10_testBit]
      rw [← rngMask10_testBit] at hvr
      exact hsub_bits (norm4 v) (norm4_lt_10 v) hvr
    have hBack := hmax T' hT'bnd hT'cf hSubPred
    have heq_rm : rm = rt := by
      apply Nat.eq_of_testBit_eq
      intro i
      by_cases hi : i < 10
      · apply Bool.eq_iff_iff.mpr
        have hin : i < n := Nat.lt_of_lt_of_le hi hn
        have h1 := hBack i hin
        have hL : (rm.testBit i = true) ↔ predInRng n (liftAtt h10Mask) T i := by
          have hp := predInRng_lift_iff hn h10Mask T hTbnd hsat4 hin
          rw [norm4_of_lt_10 hi] at hp
          rw [rngMask10_testBit, ← hp]
        have hR : (rt.testBit i = true) ↔ predInRng n (liftAtt h10Mask) T' i := by
          have hp := predInRng_lift_iff hn h10Mask T' hT'bnd hT'sat4 hin
          rw [norm4_of_lt_10 hi, hprojT'] at hp
          rw [rngMask10_testBit, ← hp]
        exact ⟨fun hrm => (hR.mpr (hSubPred i hin (hL.mp hrm))), fun hrt => hL.mpr (h1 (hR.mp hrt))⟩
      · have hge : 10 ≤ i := by omega
        rw [testBit_false_of_ge10 hrm_lt hge, testBit_false_of_ge10 hrt_lt hge]
    change (if (rm &&& rt == rm) = true then rm == rt else true) = true
    simp only [hsub, ↓reduceIte, beq_iff_eq]
    exact heq_rm
  · have hsub' : (rm &&& rt == rm) = false := Bool.eq_false_iff.mpr hsub
    change (if (rm &&& rt == rm) = true then rm == rt else true) = true
    simp [hsub']

theorem lift_stg_sound {n : Nat} (hn : 10 ≤ n) {k : Nat} (hk : k < 7) :
    predStg n (liftAtt h10Mask) (sigExt n k) := by
  have hbnd := sigExt_bounded n k
  have hsk : s10Mask k < 1024 := s10Mask_lt_1024 hk
  have hfast : fastStg10 h10Mask h10CfList (s10Mask k) = true := by
    have h1 := beq_iff_eq.mp (allPow2_true h10_stg_fast_eq_s10 (Nat.zero_le _) hsk)
    have h2 : isInS10 (s10Mask k) = true := by
      simp only [isInS10, List.any_eq_true, List.mem_range, beq_iff_eq]; exact ⟨k, hk, rfl⟩
    rw [h1, h2]
  simp only [fastStg10, Bool.and_eq_true, List.all_eq_true] at hfast
  have hcf : predCF n (liftAtt h10Mask) (sigExt n k) := by
    rw [predCF_lift_iff hn h10Mask (sigExt n k) hbnd, sigExt_proj10 hn hk]; exact hfast.1
  refine ⟨hbnd, hcf, fun T' hT'bnd hT'cf hsub v hv hv' => ?_⟩
  let m' := proj10 n T'
  have hm'lt : m' < 1024 := proj10_lt_1024 n T'
  have hm'cf : checkCF10 h10Mask m' = true := (predCF_lift_iff hn h10Mask T' hT'bnd).mp hT'cf
  have hm'in : m' ∈ h10CfList := by
    have hcomp := allPow2_true h10_cfList_complete (Nat.zero_le _) hm'lt
    simp only [hm'cf, ↓reduceIte, List.any_eq_true, beq_iff_eq] at hcomp
    rcases hcomp with ⟨y, hy, rfl⟩; exact hy
  -- Notice `predInRng T' v` implies `inRng10 h10Mask m' (norm4 v) = true` EVEN WITHOUT sat4 on T'!
  have hv'_in : inRng10 h10Mask m' (norm4 v) = true := by
    rw [inRng10_iff]
    rcases hv' with hT'v | ⟨u, hun, hT'u, huv⟩
    · left; exact proj10_of_norm4 hn hv hT'v
    · right; exact ⟨norm4 u, norm4_lt_10 u, proj10_of_norm4 hn hun hT'u, huv⟩
  have hsub10 : (rngMask10 h10Mask (s10Mask k) &&& rngMask10 h10Mask m' == rngMask10 h10Mask (s10Mask k)) = true := by
    have hall : allPow2 10 0 (fun z => decide (rngMask10 h10Mask z < 1024)) = true := by decide
    rw [submask_lt_and_eq
      (decide_eq_true_eq.mp (allPow2_true hall (Nat.zero_le _) hsk))
      (decide_eq_true_eq.mp (allPow2_true hall (Nat.zero_le _) hm'lt))]
    intro i hi hbi
    have hin : i < n := Nat.lt_of_lt_of_le hi hn
    rw [rngMask10_testBit, ← sigExt_proj10 hn hk, ← norm4_of_lt_10 hi,
      ← predInRng_lift_iff hn h10Mask (sigExt n k) hbnd (sigExt_sat4 hn hk) hin] at hbi
    have hiT' := hsub i hin hbi
    rw [rngMask10_testBit, inRng10_iff]
    rcases hiT' with hTi | ⟨u, hun, hTu, hui⟩
    · left; rw [← norm4_of_lt_10 hi]; exact proj10_of_norm4 hn hin hTi
    · right; exact ⟨norm4 u, norm4_lt_10 u, proj10_of_norm4 hn hun hTu,
        by unfold liftAtt at hui; rw [norm4_of_lt_10 hi] at hui; exact hui⟩
  have heq := hfast.2 m' hm'in
  simp only [hsub10, ↓reduceIte, beq_iff_eq] at heq
  have hbit : (rngMask10 h10Mask (s10Mask k)).testBit (norm4 v) = true := by
    rw [heq, rngMask10_testBit]; exact hv'_in
  rw [rngMask10_testBit, ← sigExt_proj10 hn hk, ← predInRng_lift_iff hn h10Mask (sigExt n k) hbnd (sigExt_sat4 hn hk) hv] at hbit
  exact hbit

theorem lift_stg_complete {n : Nat} (hn : 10 ≤ n) {T : Nat -> Bool}
    (hst : predStg n (liftAtt h10Mask) T) :
    ∃ k < 7, ∀ x, T x = sigExt n k x := by
  have hsat4 := sat4_of_predStg_h10 hn hst
  rcases hst with ⟨hTbnd, hTcf, hTmax⟩
  have hfast := predCF_sub_rng_checkStg hn hTbnd hTcf hsat4 hTmax
  let m := proj10 n T
  have hmlt : m < 1024 := proj10_lt_1024 n T
  have his : isInS10 m = true := by
    have h1 := beq_iff_eq.mp (allPow2_true h10_stg_fast_eq_s10 (Nat.zero_le _) hmlt)
    rw [← h1, hfast]
  simp only [isInS10, List.any_eq_true, List.mem_range, beq_iff_eq] at his
  rcases his with ⟨k, hk, hmk⟩
  refine ⟨k, hk, fun x => Bool.eq_iff_iff.mpr ⟨fun hTx => ?_, fun hsig => ?_⟩⟩
  · have hxn := hTbnd x hTx
    have hm_bit : m.testBit (norm4 x) = true := proj10_of_norm4 hn hxn hTx
    rw [hmk] at hm_bit; simp [sigExt, hxn, hm_bit]
  · have hxn := sigExt_bounded n k x hsig
    simp only [sigExt, Bool.and_eq_true, decide_eq_true_eq] at hsig
    have hm_bit : m.testBit (norm4 x) = true := by rw [hmk]; exact hsig.2
    rcases (testBit_proj10_iff hn T (norm4_lt_10 x)).mp hm_bit with ⟨w, hwn, hTw, hnw⟩
    by_cases hn4 : norm4 x = 4
    · have hhas : hasNorm4 n T = true := by
        simp only [hasNorm4, List.any_eq_true, List.mem_range, Bool.and_eq_true,
          decide_eq_true_eq, beq_iff_eq]
        exact ⟨w, hwn, by rw [hnw, hn4], hTw⟩
      exact hsat4 hhas x hxn hn4
    · have hx10 : x < 10 := by
        by_cases hxlt : x < 10
        · exact hxlt
        · exfalso
          exact hn4 (norm4_of_ge_10 (Nat.le_of_not_lt hxlt))
      have hw10 : w < 10 := by
        by_cases hwlt : w < 10
        · exact hwlt
        · exfalso
          have hnw4 : norm4 w = 4 := norm4_of_ge_10 (Nat.le_of_not_lt hwlt)
          exact hn4 (by rw [← hnw, hnw4])
      rw [norm4_of_lt_10 hx10, norm4_of_lt_10 hw10] at hnw
      subst hnw; exact hTw

-- Compactness + Algebraic Unsatisfiability for `stb` (`∀ n ≥ 10`)
theorem sigExt_compact {n : Nat} (_hn : 10 ≤ n) :
    ∀ u, u < n -> ∃ k < 7, sigExt n k u = true := by
  intro u hu
  have h10 : ((List.range 7).any fun k => (s10Mask k).testBit (norm4 u)) = true :=
    (List.all_eq_true.mp s10_compact) (norm4 u) (List.mem_range.mpr (norm4_lt_10 u))
  simp only [List.any_eq_true, List.mem_range] at h10
  rcases h10 with ⟨k, hk, hbit⟩
  exact ⟨k, hk, by simp [sigExt, hu, hbit]⟩

def mCe (x : Nat) : Bool := (x == 1) || (x == 5) || (x == 6)

def helperIdx (v10 : Nat) : Nat :=
  match v10 with
  | 0 | 2 | 7 => 2  -- {1,3,6}
  | 3 | 4 | 9 => 3  -- {2,5,6}
  | 8 => 1          -- {0,1,5}
  | _ => 0

theorem sigExt_not_stb_realizable {n : Nat} (hn : 10 ≤ n) (G : Nat -> Nat -> Bool) :
    ¬ (∀ T, predStb n G T ↔ ∃ k < 7, ∀ x, T x = sigExt n k x) := by
  intro hreal
  have hM_bnd : ∀ x, mCe x = true -> x < n := by
    intro x hx
    simp only [mCe, Bool.or_eq_true, beq_iff_eq] at hx
    rcases hx with (rfl | rfl) | rfl <;> omega
  have hpair : ∀ k < 7, predStb n G (sigExt n k) := fun k hk =>
    (hreal (sigExt n k)).mpr ⟨k, hk, fun _ => rfl⟩
  -- Every pair in `M = {1,5,6}` co-occurs in `k ∈ {1, 2, 3}`, so `M` is CF in `G`!
  have hM_cf : predCF n G mCe := by
    intro u hu hMu v hv hMv
    have hex : ∃ k < 7, sigExt n k u = true ∧ sigExt n k v = true := by
      simp only [mCe, Bool.or_eq_true, beq_iff_eq] at hMu hMv
      rcases hMu with (rfl | rfl) | rfl <;> rcases hMv with (rfl | rfl) | rfl
      · exact ⟨1, by decide, by simp [sigExt, hu, norm4_of_lt_10 (by decide : 1 < 10), s10Mask]; decide,
                           by simp [sigExt, hv, norm4_of_lt_10 (by decide : 1 < 10), s10Mask]; decide⟩
      · exact ⟨1, by decide, by simp [sigExt, hu, norm4_of_lt_10 (by decide : 1 < 10), s10Mask]; decide,
                           by simp [sigExt, hv, norm4_of_lt_10 (by decide : 5 < 10), s10Mask]; decide⟩
      · exact ⟨2, by decide, by simp [sigExt, hu, norm4_of_lt_10 (by decide : 1 < 10), s10Mask]; decide,
                           by simp [sigExt, hv, norm4_of_lt_10 (by decide : 6 < 10), s10Mask]; decide⟩
      · exact ⟨1, by decide, by simp [sigExt, hu, norm4_of_lt_10 (by decide : 5 < 10), s10Mask]; decide,
                           by simp [sigExt, hv, norm4_of_lt_10 (by decide : 1 < 10), s10Mask]; decide⟩
      · exact ⟨1, by decide, by simp [sigExt, hu, norm4_of_lt_10 (by decide : 5 < 10), s10Mask]; decide,
                           by simp [sigExt, hv, norm4_of_lt_10 (by decide : 5 < 10), s10Mask]; decide⟩
      · exact ⟨3, by decide, by simp [sigExt, hu, norm4_of_lt_10 (by decide : 5 < 10), s10Mask]; decide,
                           by simp [sigExt, hv, norm4_of_lt_10 (by decide : 6 < 10), s10Mask]; decide⟩
      · exact ⟨2, by decide, by simp [sigExt, hu, norm4_of_lt_10 (by decide : 6 < 10), s10Mask]; decide,
                           by simp [sigExt, hv, norm4_of_lt_10 (by decide : 1 < 10), s10Mask]; decide⟩
      · exact ⟨3, by decide, by simp [sigExt, hu, norm4_of_lt_10 (by decide : 6 < 10), s10Mask]; decide,
                           by simp [sigExt, hv, norm4_of_lt_10 (by decide : 5 < 10), s10Mask]; decide⟩
      · exact ⟨2, by decide, by simp [sigExt, hu, norm4_of_lt_10 (by decide : 6 < 10), s10Mask]; decide,
                           by simp [sigExt, hv, norm4_of_lt_10 (by decide : 6 < 10), s10Mask]; decide⟩
    rcases hex with ⟨k, hk, hku, hkv⟩
    exact (hpair k hk).2.1 u hu hku v hv hkv
  have hM_notin : ¬ (∃ k < 7, ∀ x, mCe x = sigExt n k x) := by
    rintro ⟨k, hk, heq⟩
    have hdiff : ((List.range 7).all fun j =>
        (List.range 10).any fun x => mCe x != (s10Mask j).testBit x) = true := by decide
    have hj := (List.all_eq_true.mp hdiff) k (List.mem_range.mpr hk)
    simp only [List.any_eq_true, List.mem_range, bne_iff_ne] at hj
    rcases hj with ⟨x, hx10, hneq⟩
    have hx := heq x
    simp only [sigExt, Nat.lt_of_lt_of_le hx10 hn, decide_true, Bool.true_and,
      norm4_of_lt_10 hx10] at hx
    exact hneq hx
  have hM_nstb : ¬ predStb n G mCe := fun h => hM_notin ((hreal mCe).mp h)
  have hex_v : ∃ v, v < n ∧ ¬ predInRng n G mCe v :=
    Classical.byContradiction fun hnone =>
      hM_nstb ⟨hM_bnd, hM_cf, fun v hv =>
        Classical.byContradiction fun hnv => hnone ⟨v, hv, hnv⟩⟩
  rcases hex_v with ⟨v, hvn, hnv⟩
  have hM_nv : mCe v = false := by
    by_cases ht : mCe v = true
    · exact absurd (Or.inl ht) hnv
    · exact Bool.eq_false_iff.mpr ht
  let k := helperIdx (norm4 v)
  have hk : k < 7 := by
    have hchk : ((List.range 10).all fun nv => decide (helperIdx nv < 7)) = true := by decide
    exact decide_eq_true_eq.mp ((List.all_eq_true.mp hchk) (norm4 v) (List.mem_range.mpr (norm4_lt_10 v)))
  have hk_stb := hpair k hk
  rcases hk_stb.2.2 v hvn with hEk_v | ⟨u, hun, hEk_u, huv⟩
  · -- Impossible: `sigExt n k v = true` requires `(s10Mask k).testBit (norm4 v) = true`
    have hcheck : ((List.range 10).all fun nv =>
        if (nv == 1 || nv == 5 || nv == 6) then true
        else !(s10Mask (helperIdx nv)).testBit nv) = true := by decide
    have hnv_c := (List.all_eq_true.mp hcheck) (norm4 v) (List.mem_range.mpr (norm4_lt_10 v))
    have hnm : (norm4 v == 1 || norm4 v == 5 || norm4 v == 6) = false := by
      by_cases hv10 : v < 10
      · rw [norm4_of_lt_10 hv10]; exact hM_nv
      · rw [norm4_of_ge_10 (Nat.le_of_not_lt hv10)]; decide
    simp only [hnm, Bool.false_eq_true, ↓reduceIte, Bool.not_eq_true'] at hnv_c
    simp only [sigExt, hvn, decide_true, Bool.true_and] at hEk_v
    rw [hnv_c] at hEk_v
    cases hEk_v
  · -- Either `u ∈ M` (impossible since `¬ predInRng G mCe v`), or `u ∉ M` co-occurs with `v`!
    by_cases hMu : mCe u = true
    · exact hnv (Or.inr ⟨u, hun, hMu, huv⟩)
    · have hMu' : mCe u = false := Bool.eq_false_iff.mpr hMu
      have hu10 : u < 10 := by
        simp only [sigExt, Bool.and_eq_true, decide_eq_true_eq] at hEk_u
        have hnv_10 := norm4_lt_10 v
        have hcheck4 : ((List.range 10).all fun nv =>
            if (nv == 1 || nv == 5 || nv == 6) then true
            else !(s10Mask (helperIdx nv)).testBit 4) = true := by decide
        have hnm : (norm4 v == 1 || norm4 v == 5 || norm4 v == 6) = false := by
          by_cases hv10 : v < 10
          · rw [norm4_of_lt_10 hv10]; exact hM_nv
          · rw [norm4_of_ge_10 (Nat.le_of_not_lt hv10)]; decide
        have hb4 := (List.all_eq_true.mp hcheck4) (norm4 v) (List.mem_range.mpr hnv_10)
        simp only [hnm, Bool.false_eq_true, ↓reduceIte, Bool.not_eq_true'] at hb4
        exact Classical.byContradiction fun hu10' => by
          have hn4u : norm4 u = 4 := norm4_of_ge_10 (Nat.le_of_not_lt hu10')
          rw [hn4u, hb4] at hEk_u
          cases hEk_u.2
      -- Now `u < 10`, `mCe u = false`, `sigExt n k u = true`: check exact helper pairing!
      have hpair_co : ∃ k2 < 7, sigExt n k2 u = true ∧ sigExt n k2 v = true := by
        simp only [sigExt, Bool.and_eq_true, decide_eq_true_eq] at hEk_u
        have hu4 : norm4 u = u := norm4_of_lt_10 hu10
        rw [hu4] at hEk_u
        have hco : ((List.range 10).all fun nv => (List.range 10).all fun u10 =>
            if (nv == 1 || nv == 5 || nv == 6) then true
            else if (u10 == 1 || u10 == 5 || u10 == 6) then true
            else if (s10Mask (helperIdx nv)).testBit u10 then
              (List.range 7).any (fun k2 => (s10Mask k2).testBit u10 && (s10Mask k2).testBit nv)
            else true) = true := by decide
        have hnm : (norm4 v == 1 || norm4 v == 5 || norm4 v == 6) = false := by
          by_cases hv10 : v < 10
          · rw [norm4_of_lt_10 hv10]; exact hM_nv
          · rw [norm4_of_ge_10 (Nat.le_of_not_lt hv10)]; decide
        have hum : (u == 1 || u == 5 || u == 6) = false := hMu'
        have h1 := (List.all_eq_true.mp hco) (norm4 v) (List.mem_range.mpr (norm4_lt_10 v))
        have h2 := (List.all_eq_true.mp h1) u (List.mem_range.mpr hu10)
        dsimp only [k] at hEk_u
        simp only [hnm, hum, Bool.false_eq_true, ↓reduceIte] at h2
        rw [hEk_u.2] at h2
        simp only [↓reduceIte, List.any_eq_true, List.mem_range, Bool.and_eq_true] at h2
        rcases h2 with ⟨k2, hk2, hbu, hbv⟩
        exact ⟨k2, hk2, by simp [sigExt, hun, hu4, hbu], by simp [sigExt, hvn, hbv]⟩
      rcases hpair_co with ⟨k2, hk2, h2u, h2v⟩
      have hno := (hpair k2 hk2).2.1 u hun h2u v hvn h2v
      rw [huv] at hno
      cases hno

/-- Master Theorem: Complete Constructive Separation for ALL `n ≥ 10`:
    `liftAtt f10Mask` (loopless, `prf`-compact) and `liftAtt h10Mask` (loopless, `stg`-compact)
    share the identical compact signature `sigExt n`, which is NOT realizable by ANY `stb`-AF. -/
theorem baumann_sec62_false_all_ge_10 (n : Nat) (hn : 10 ≤ n) :
    (∀ u, liftAtt f10Mask u u = false) ∧
    (∀ u, liftAtt h10Mask u u = false) ∧
    (∀ u, u < n -> ∃ k < 7, sigExt n k u = true) ∧
    (∀ T, predPrf n (liftAtt f10Mask) T ↔ ∃ k < 7, ∀ x, T x = sigExt n k x) ∧
    (∀ T, predStg n (liftAtt h10Mask) T ↔ ∃ k < 7, ∀ x, T x = sigExt n k x) ∧
    (∀ G : Nat -> Nat -> Bool, ¬ (∀ T, predStb n G T ↔ ∃ k < 7, ∀ x, T x = sigExt n k x)) :=
  ⟨liftAtt_loopless f10Mask f10_loopless,
   liftAtt_loopless h10Mask h10_loopless,
   sigExt_compact hn,
   fun T => ⟨lift_prf_complete hn, fun ⟨k, hk, heq⟩ => by
     have hs := lift_prf_sound hn hk
     have : T = sigExt n k := funext heq
     rw [this]; exact hs⟩,
   fun T => ⟨lift_stg_complete hn, fun ⟨k, hk, heq⟩ => by
     have hs := lift_stg_sound hn hk
     have : T = sigExt n k := funext heq
     rw [this]; exact hs⟩,
   fun G => sigExt_not_stb_realizable hn G⟩

#print axioms baumann_sec62_false_all_ge_10
#print axioms sigExt_not_stb_realizable

end CompactAFSec62Inf

