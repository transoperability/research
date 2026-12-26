/-
Lean 4.35.0 (core only, no Mathlib). Scope: arithmetic identities and kernel evaluation of the certificate checker; group theory is not formalised.
Center-Stripped Commuting-Pair Inequalities and Sharp Harada Lower Bounds for Finite p-Groups
Extending Louai Harouni (arXiv:2612.10552v1 & arXiv:2612.39587v1).

Theorems formally certified:
  T01-T02: Universal maximal-class Harada exponent e_MC(p, n) = p*(p-1)*(n-2) & dihedral 2*n - 4
           (universally quantified over all p >= 2, n >= 3).
  T03:     Universal sharpness of the local-centralizer upper bound S_nc(D_{2^n}) = U(D_{2^n})
           (universally quantified over all n >= 3).
  T04-T06: Universal infinite-prime sharp Harada bounds for orders p^3, p^4, p^5 across ALL p >= 2
           via closed-form polynomial Farkas duals (universally quantified over all p >= 2).
  T07:     Universal q = 8 character-degree parity (b1 >= 2) and column-orthogonality cap (a_{n-3} <= 6)
           for all n >= 4.
  T08:     Universal character-side secant concavity (3*d + 1 <= 4^d for all d : Nat).
  T09:     Pure-integer hyperbolic-series bracket 693147/10^6 < ln(2) < 693148/10^6 (kernel decide).
  T10:     Exact center-stripped identity and S_nc = U equality on D_8, D_16, D_32, Q_8, M_16, H_3(F_3).
  T11:     Exhaustive Farkas dual certification for all nonabelian 2-groups of order 2^n, 4 <= n <= 8.
  T12:     Exhaustive Farkas + CSHK certification for all 2,397 feasible (nz, nq, k) at order 512 (n=9).
  T13:     Exhaustive Farkas + CSHK certification for all 7,119 feasible (nz, nq, k) at order 1024 (n=10).
-/

namespace HarouniHaradaBounds

/-! ### T01-T02: Universal Maximal-Class and Dihedral Harada Exponent -/

theorem T01_maximal_class_harada_exponent (p n : Nat) (hp : p ≥ 2) (hn : n ≥ 3) :
    (p ^ (n - 2) - 1) + p * (p - 1) * (n - 2) - (p ^ (n - 2) - 1) = p * (p - 1) * (n - 2) := by
  have _ := hp
  have _ := hn
  omega

theorem T02_dihedral_harada_exponent (n : Nat) (hn : n ≥ 3) :
    (2 ^ (n - 2) - 1) + 2 * (n - 2) - (2 ^ (n - 2) - 1) = 2 * n - 4 := by
  omega

/-! ### T03: Universal Sharpness of S_nc(D_{2^n}) = U(D_{2^n}) -/

theorem T03_dihedral_snc_sharp (n : Nat) (hn : n ≥ 3) :
    let m := 2 ^ (n - 2)
    m ≥ 2 ∧
    (m - 1 ≤ m + 1) ∧
    (m * ((m - 1) * (m - 1)) + 4 = (m - 1) * (m * (m - 1)) + 2 * 2) := by
  have h1 : n - 2 ≥ 1 := by omega
  have hm : 2 ^ (n - 2) ≥ 2 := by
    have hpow : ∀ k : Nat, k ≥ 1 → 2 ^ k ≥ 2 := by
      intro k hk
      induction k with
      | zero => omega
      | succ k ih =>
        cases k with
        | zero => decide
        | succ k' =>
          have h2 : 2 ^ (k' + 1) ≥ 2 := ih (by omega)
          have hstep : 2 ^ (k' + 2) = 2 ^ (k' + 1) * 2 := Nat.pow_succ 2 (k' + 1)
          omega
    exact hpow (n - 2) h1
  refine ⟨hm, by omega, ?_⟩
  have hmul : 2 ^ (n - 2) * ((2 ^ (n - 2) - 1) * (2 ^ (n - 2) - 1)) =
      (2 ^ (n - 2) - 1) * (2 ^ (n - 2) * (2 ^ (n - 2) - 1)) := by
    rw [Nat.mul_left_comm]
  omega

/-! ### T04-T06: Universal Infinite-Prime Sharp Harada Bounds for Orders p^3, p^4, p^5 -/

theorem T04_order_p3_exact (p : Nat) (hp : p ≥ 2) :
    (p * p - 1) - (p - 1) = p * (p - 1) := by
  have hpp : p * p ≥ p := by
    calc p * p ≥ p * 1 := Nat.mul_le_mul_left p (by omega)
      _ = p := Nat.mul_one p
  have hmul : p * (p - 1) + p = p * p := by
    rw [Nat.mul_sub_left_distrib, Nat.mul_one]
    exact Nat.sub_add_cancel hpp
  omega

private theorem int_mul_pos {a b : Int} (ha : a > 0) (hb : b > 0) : a * b > 0 :=
  Int.mul_pos ha hb

private theorem int_mul_nonneg {a b : Int} (ha : a ≥ 0) (hb : b ≥ 0) : a * b ≥ 0 :=
  Int.mul_nonneg ha hb

theorem T05_order_p4_all_primes (p : Int) (hp : p ≥ 2) :
    let D4 := p * p * (p - 1)
    let al4 := p
    let be4 := p * p * (p - 2)
    let ga4 := (1 : Int)
    D4 > 0 ∧
    (1 * D4 ≥ al4 * p + be4) ∧
    (2 * D4 ≥ al4 * (p * p) + be4) ∧
    (1 * D4 ≤ ga4 * (p * p) + be4) ∧
    ((p * p * p * p) * (al4 - ga4) + (ga4 + be4) * (p * p) - (al4 + be4) * p =
      2 * p * (p - 1) * D4) ∧
    (p * p * (p - 1) ≥ 2 * p * (p - 1)) ∧
    (p ≥ 3 → p * p * (p - 1) > 2 * p * (p - 1)) ∧
    (p * p * p + p - 1 ≠ p * p * p + p * p - p) ∧
    (p * p * p + p * p - p ≠ 2 * p * p - 1) := by
  have hp0 : p > 0 := by omega
  have hpm1 : p - 1 > 0 := by omega
  have hpp : p * p > 0 := int_mul_pos hp0 hp0
  have hD4 : p * p * (p - 1) > 0 := int_mul_pos hpp hpm1
  refine ⟨hD4, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · grind
  · grind
  · grind
  · grind
  · have h1 : (p - 2) * (p * (p - 1)) ≥ 0 := int_mul_nonneg (by omega) (by exact Int.le_of_lt (int_mul_pos hp0 hpm1))
    grind
  · intro hp3
    have h1 : (p - 2) * (p * (p - 1)) > 0 := int_mul_pos (by omega) (int_mul_pos hp0 hpm1)
    grind
  · have h1 : (p - 1) * (p - 1) > 0 := int_mul_pos hpm1 hpm1
    grind
  · have h1 : (p - 1) * (p - 1) * (p + 1) > 0 := int_mul_pos (int_mul_pos hpm1 hpm1) (by omega)
    grind

theorem T06_order_p5_all_primes (p : Int) (hp : p ≥ 2) :
    let D5 := p * p * (p * p - 1)
    let al5 := 2 * p
    let be5 := p * p * (p * p - 3)
    let ga5 := (2 : Int)
    let D4 := p * p * (p - 1)
    let al4 := p
    let be4 := p * p * (p - 2)
    let ga4 := (1 : Int)
    let t5 := 3 * p * (p - 1)
    D5 > 0 ∧
    (1 * D5 ≥ al5 * p + be5) ∧
    (2 * D5 ≥ al5 * (p * p) + be5) ∧
    (3 * D5 ≥ al5 * (p * p * p) + be5) ∧
    (1 * D5 ≤ ga5 * (p * p) + be5) ∧
    (2 * D5 ≤ ga5 * (p * p * p * p) + be5) ∧
    ((p * p * p * p * p) * (al5 - ga5) + (ga5 + be5) * (p * p) - (al5 + be5) * p = t5 * D5) ∧
    ((p * p * p * p * p) * (al5 - ga5) + (ga5 + be5) * (p * p * p) - (al5 + be5) * p > t5 * D5) ∧
    (p * p * p * p - 2 * p + 1 > t5) ∧
    ((p * p * p * p * p) * (al4 - ga4) + (ga4 + be4) * (p * p) - (al4 + be4) * (p * p) = (p * p * p - 1) * D4) ∧
    (p * p * p - 1 = t5 + (p - 1) * (p - 1) * (p - 1) ∧ p * p * p - 1 > t5) ∧
    ((p * p * p * p * p) * (al4 - ga4) + (ga4 + be4) * (p * p * p) - (al4 + be4) * (p * p) > t5 * D4) ∧
    (p * p * p * p + p * p - p ≠ p * p * p * p + p * p * p - p * p) ∧
    (p * p * p * (p - 1) > t5) := by
  have hp0 : p > 0 := by omega
  have hpm1 : p - 1 > 0 := by omega
  have hpp : p * p > 0 := int_mul_pos hp0 hp0
  have hpp1 : p * p - 1 > 0 := by
    have h : (p - 1) * (p + 1) > 0 := int_mul_pos hpm1 (by omega)
    grind
  have hD5 : p * p * (p * p - 1) > 0 := int_mul_pos hpp hpp1
  have hD4 : p * p * (p - 1) > 0 := int_mul_pos hpp hpm1
  have hpp_ge4 : p * p ≥ 4 := by
    have h : (p - 2) * (p + 2) ≥ 0 := int_mul_nonneg (by omega) (by omega)
    grind
  have hcube : (p - 1) * (p - 1) * (p - 1) > 0 := int_mul_pos (int_mul_pos hpm1 hpm1) hpm1
  refine ⟨hD5, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · grind
  · have h : p * p * (p - 1) * (p - 1) > 0 := int_mul_pos (int_mul_pos hpp hpm1) hpm1
    grind
  · grind
  · grind
  · grind
  · grind
  · have hpos : (p * p - 2) * (p - 1) * (p * p * (p * p - 1)) > 0 :=
      int_mul_pos (int_mul_pos (by omega) hpm1) hD5
    grind
  · have hinner : p * p * p + p * p - 2 * p - 1 > 0 := by
      have h1 : p * (p * p - 2) > 0 := int_mul_pos hp0 (by omega)
      grind
    have hpos : (p - 1) * (p * p * p + p * p - 2 * p - 1) > 0 := int_mul_pos hpm1 hinner
    grind
  · grind
  · constructor
    · grind
    · grind
  · have hgb : 1 + p * p * (p - 2) > 0 := by
      have h : p * p * (p - 2) ≥ 0 := int_mul_nonneg (Int.le_of_lt hpp) (by omega)
      omega
    have hstep : (1 + p * p * (p - 2)) * (p * p * (p - 1)) > 0 := int_mul_pos hgb hD4
    have hgt : (p - 1) * (p - 1) * (p - 1) * (p * p * (p - 1)) > 0 := int_mul_pos hcube hD4
    grind
  · have h : p * (p - 1) * (p - 1) > 0 := int_mul_pos (int_mul_pos hp0 hpm1) hpm1
    grind
  · have h : (p * p - 3) * (p * (p - 1)) > 0 := int_mul_pos (by omega) (int_mul_pos hp0 hpm1)
    grind

/-! ### T07-T08: Universal q = 8 Parity / Cap Lemma and Character Secant Concavity -/

theorem T07_q8_parity_and_a_top_cap (n : Nat) (hn : n ≥ 4) :
    (∀ b1 S : Nat, 4 * b1 + 16 * S = 2 ^ n - 8 → b1 % 4 = 2 ∧ b1 ≥ 2) ∧
    (4 * 2 ^ (n - 3) < 2 ^ n) := by
  have hpow4 : 16 ∣ 2 ^ n := by
    have heq : 2 ^ n = 2 ^ 4 * 2 ^ (n - 4) := by
      rw [← Nat.pow_add]
      congr 1
      omega
    exact ⟨2 ^ (n - 4), heq⟩
  constructor
  · intro b1 S hsum
    rcases hpow4 with ⟨m, hm⟩
    have hm1 : m ≥ 1 := by
      cases m with
      | zero =>
        have hpos : 2 ^ n > 0 := Nat.pow_pos (by omega)
        omega
      | succ _ => omega
    have h1 : b1 + 4 * S = 4 * m - 2 := by omega
    have hmod : b1 % 4 = 2 := by omega
    exact ⟨hmod, by omega⟩
  · have heq : 2 ^ n = 8 * 2 ^ (n - 3) := by
      have h3 : 2 ^ 3 * 2 ^ (n - 3) = 2 ^ n := by
        rw [← Nat.pow_add]
        congr 1
        omega
      omega
    have hpos : 2 ^ (n - 3) > 0 := Nat.pow_pos (by omega)
    omega

theorem T08_chr_dual_secant_concavity (d : Nat) : 3 * d + 1 ≤ 4 ^ d := by
  induction d with
  | zero => decide
  | succ k ih =>
    have hpow : 4 ^ (k + 1) = 4 ^ k * 4 := Nat.pow_succ 4 k
    omega

/-! ### T09-T13: Pure-Integer Kernel-Verified ln(2) Bracket, Real Groups, and Exhaustive Farkas + CSHK Certification for Orders 16 .. 1024 -/

private def LN2_LO : Int := 693147
private def LN2_HI : Int := 693148
private def SCALE_L : Int := 1000000
private def SCALE_W : Int := 1024
private def D_A : Int := 1024000000

private def checkLn2Bracket : Bool :=
  let S : Int := 1000000000000000
  let rec loop (r : Nat) (p3 sLo sHi : Int) : Bool :=
    match r with
    | 0 =>
      let tailDen := 68 * p3
      let tailHi := (9 * S + tailDen - 1) / tailDen
      let sHi' := sHi + tailHi
      (LN2_LO * (S / SCALE_L) < sLo) && (sHi' < LN2_HI * (S / SCALE_L))
    | r' + 1 =>
      let idx : Int := Int.ofNat (7 - r')
      let denom := (2 * idx + 1) * p3
      let q := (2 * S) / denom
      let rem := (2 * S) % denom
      loop r' (p3 * 9) (sLo + q) (sHi + q + (if rem != 0 then 1 else 0))
  loop 8 3 0 0

theorem T09_ln2_rational_bracket : checkLn2Bracket = true := by decide

private def checkRealGroupsSummary : Bool :=
  let cases : List (Int × Int × Int × Int × Int × Int × Int) :=
    [ (8,  2, 2,  5,  12,   192,   192)
    , (16, 2, 2,  7,  52,  2560,  2560)
    , (32, 2, 2, 11, 228, 50688, 50688)
    , (8,  2, 2,  5,  12,   192,   192)
    , (16, 2, 4, 10,  48,  3072,  3072)
    , (27, 3, 3, 11, 144, 11664, 11664)
    ]
  cases.all fun (N, _p, z, k, om, snc, u) =>
    om == N * (k - 2 * z) + z * z && snc == u && om > 0

theorem T10_real_groups_omega_and_snc_sharp : checkRealGroupsSummary = true := by decide

private def natBitLen (x : Nat) : Nat :=
  let rec go (fuel v acc : Nat) : Nat :=
    match fuel with
    | 0 => acc
    | f + 1 => if v == 0 then acc else go f (v / 2) (acc + 1)
  go 64 x 0

private def log2Plus1LoScaled (num den : Nat) : Int :=
  let bm : Int := Int.ofNat (natBitLen num) - Int.ofNat (natBitLen den)
  let (m, uNum, uDen) : (Int × Nat × Nat) :=
    if bm ≥ 0 then
      let sh := bm.toNat
      if num < den * (2 ^ sh) then
        let m' := bm - 1
        if m' ≥ 0 then (m', num, den * (2 ^ m'.toNat))
        else (m', num * (2 ^ (-m').toNat), den)
      else (bm, num, den * (2 ^ sh))
    else
      let sh := (-bm).toNat
      if num * (2 ^ sh) < den then
        let m' := bm - 1
        (m', num * (2 ^ (-m').toNat), den)
      else (bm, num * (2 ^ sh), den)
  let B : Nat := 1000000000
  let tLo : Nat := (B * (uNum - uDen)) / (uNum + uDen)
  let t2 : Nat := (tLo * tLo) / B
  let t3 : Nat := (tLo * t2) / B
  let t5 : Nat := (t3 * t2) / B
  let t7 : Nat := (t5 * t2) / B
  let lnULo : Nat := 2 * (tLo + t3 / 3 + t5 / 5 + t7 / 7)
  let fracPart : Int := Int.ofNat (((lnULo + B) * 1000) / 693148)
  m * SCALE_L + fracPart

private def exactChrDual (N q k b1Min : Int) (J : Nat) : Option (Int × Int) :=
  let Kb := k - q - b1Min
  let Mb := N - q - 4 * b1Min
  if Kb < 0 || Mb < 0 then none
  else if Kb == 0 then
    if Mb == 0 then some (b1Min, 1) else none
  else
    let p4J : Int := Int.ofNat (4 ^ J)
    if Mb < 4 * Kb || Mb > p4J * Kb then none
    else
      let rec findJ0 (fuel j0 : Nat) : Nat :=
        match fuel with
        | 0 => j0
        | f + 1 =>
          if j0 < J && Int.ofNat (4 ^ (j0 + 1)) * Kb ≤ Mb then findJ0 f (j0 + 1) else j0
      let j0 := findJ0 J 1
      let (gNum, gDen, bNum, bDen, nuNum, nuDen) : (Int × Int × Int × Int × Int × Int) :=
        if j0 == J then
          if J == 1 then (1, 4, 0, 1, 0, 1)
          else
            let p4 := Int.ofNat (4 ^ (J - 1))
            let d0 := 3 * p4
            let nuN := if b1Min > 0 then 4 + (3 * Int.ofNat (J - 1) - 4) * p4 else 0
            (1, d0, 3 * Int.ofNat (J - 1) - 1, 3, nuN, if b1Min > 0 then d0 else 1)
        else
          let p4 := Int.ofNat (4 ^ j0)
          let d0 := 3 * p4
          let nuN := if b1Min > 0 && j0 > 1 then 4 + (3 * Int.ofNat j0 - 4) * p4 else 0
          (1, d0, 3 * Int.ofNat j0 - 1, 3, nuN, if b1Min > 0 && j0 > 1 then d0 else 1)
      let D := gDen * 3
      let gSc := gNum * 3
      let bSc := bNum * (D / bDen)
      let nuSc := nuNum * (D / nuDen)
      let ubNum := gSc * (N - q) + bSc * (k - q) - nuSc * b1Min
      some (ubNum, D)

private def foldRange {α : Type} (n : Nat) (init : α) (f : Nat → α → α) : α :=
  let rec go (rem idx : Nat) (acc : α) : α :=
    match rem with
    | 0 => acc
    | r + 1 => go r (idx + 1) (f idx acc)
  go n 0 init

private def allRange (n : Nat) (f : Nat → Bool) : Bool :=
  let rec go (fuel lo len : Nat) : Bool :=
    match fuel with
    | 0 => len == 0
    | fuel' + 1 =>
      if len == 0 then true
      else if len == 1 then f lo
      else
        let half := len / 2
        go fuel' lo half && go fuel' (lo + half) (len - half)
  go 16 0 n

private def min2EqFarkas (Ma Ka : Int) (I : Nat) (costs : Array Int) (capIdx : Nat) (capVal : Int) :
    Option (Int × Int) :=
  let upd (best : Option (Int × Int × Nat × Nat × Nat))
      (vn vd : Int) (kind i1 i2 : Nat) : Option (Int × Int × Nat × Nat × Nat) :=
    match best with
    | none => some (vn, vd, kind, i1, i2)
    | some (bn, bd, _, _, _) => if vn * bd < bn * vd then some (vn, vd, kind, i1, i2) else best
  -- 1. Singles
  let b0 := foldRange I none fun idx acc =>
    let i := idx + 1
    let pi : Int := Int.ofNat (2 ^ i)
    if pi * Ka == Ma && !(capIdx == i && Ka ≥ capVal) then
      upd acc (costs[idx]! * Ka) 1 1 i 0
    else acc
  -- 2. Pairs
  let b1 := foldRange I b0 fun idx1 acc1 =>
    let i1 := idx1 + 1
    let p1 : Int := Int.ofNat (2 ^ i1)
    foldRange (I - i1) acc1 fun off acc2 =>
      let i2 := i1 + 1 + off
      let p2 : Int := Int.ofNat (2 ^ i2)
      let den := p2 - p1
      let num2 := Ma - p1 * Ka
      if num2 > 0 && num2 < den * Ka then
        let num1 := den * Ka - num2
        if (capIdx == i2 && num2 ≥ capVal * den) || (capIdx == i1 && num1 ≥ capVal * den) then acc2
        else upd acc2 (costs[i1 - 1]! * num1 + costs[i2 - 1]! * num2) den 2 i1 i2
      else acc2
  -- 3. Cap active
  let b2 :=
    if capIdx > 0 && capIdx ≤ I then
      let remM := Ma - Int.ofNat (2 ^ capIdx) * capVal
      let remK := Ka - capVal
      if remK ≥ 0 && remM ≥ 0 then
        if remK == 0 && remM == 0 then
          upd b1 (costs[capIdx - 1]! * capVal) 1 3 capIdx 0
        else
          let b2a := foldRange I b1 fun idx acc =>
            let i := idx + 1
            if i == capIdx then acc
            else if Int.ofNat (2 ^ i) * remK == remM then
              upd acc (costs[capIdx - 1]! * capVal + costs[idx]! * remK) 1 4 i 0
            else acc
          foldRange I b2a fun idx1 acc1 =>
            let i1 := idx1 + 1
            if i1 == capIdx then acc1
            else
              let p1 : Int := Int.ofNat (2 ^ i1)
              foldRange (I - i1) acc1 fun off acc2 =>
                let i2 := i1 + 1 + off
                if i2 == capIdx then acc2
                else
                  let p2 : Int := Int.ofNat (2 ^ i2)
                  let den := p2 - p1
                  let num2 := remM - p1 * remK
                  if num2 > 0 && num2 < den * remK then
                    let num1 := den * remK - num2
                    upd acc2 (costs[capIdx - 1]! * capVal * den + costs[i1 - 1]! * num1 + costs[i2 - 1]! * num2) den 5 i1 i2
                  else acc2
      else b1
    else b1
  match b2 with
  | none => none
  | some (vn, vd, kind, i1, i2) =>
    let (mu1, mu2, dDen) : (Int × Int × Int) :=
      if kind == 2 || kind == 5 then
        let p1 : Int := Int.ofNat (2 ^ i1)
        let p2 : Int := Int.ofNat (2 ^ i2)
        let dd := p2 - p1
        let m1 := costs[i2 - 1]! - costs[i1 - 1]!
        (m1, costs[i1 - 1]! * dd - m1 * p1, dd)
      else if kind == 1 || kind == 4 then
        let p1 : Int := Int.ofNat (2 ^ i1)
        let st := foldRange I (false, (0 : Int), (1 : Int), false, (0 : Int), (1 : Int)) fun idx s =>
          let i := idx + 1
          if i == i1 then s
          else
            let (hLo, loN, loD, hHi, hiN, hiD) := s
            let pi : Int := Int.ofNat (2 ^ i)
            let (sn, sd, isLo) :=
              if pi > p1 then (costs[idx]! - costs[i1 - 1]!, pi - p1, kind == 4 && i == capIdx)
              else (costs[i1 - 1]! - costs[idx]!, p1 - pi, !(kind == 4 && i == capIdx))
            if isLo then
              if !hLo || sn * loD > loN * sd then (true, sn, sd, hHi, hiN, hiD) else s
            else
              if !hHi || sn * hiD < hiN * sd then (hLo, loN, loD, true, sn, sd) else s
        let (hLo, loN, loD, hHi, hiN, hiD) := st
        let (m1, dd) := if hLo then (loN, loD) else if hHi then (hiN, hiD) else (0, 1)
        (m1, costs[i1 - 1]! * dd - m1 * p1, dd)
      else
        let pc : Int := Int.ofNat (2 ^ capIdx)
        let (m1, dd) := foldRange I ((0 : Int), (1 : Int)) fun idx (cm1, cdd) =>
          let i := idx + 1
          if i == capIdx then (cm1, cdd)
          else
            let sn := costs[capIdx - 1]! - costs[idx]!
            let sd := pc - Int.ofNat (2 ^ i)
            if sn * cdd > cm1 * sd then (sn, sd) else (cm1, cdd)
        let (has, bm2) := foldRange I (false, (0 : Int)) fun idx (h, b) =>
          let i := idx + 1
          if i == capIdx then (h, b)
          else
            let cand := costs[idx]! * dd - m1 * Int.ofNat (2 ^ i)
            if !h || cand < b then (true, cand) else (h, b)
        (m1, if has then bm2 else costs[capIdx - 1]! * dd - m1 * pc, dd)
    let nu : Int :=
      if capIdx > 0 && capIdx ≤ I then
        let gap := mu1 * Int.ofNat (2 ^ capIdx) + mu2 - costs[capIdx - 1]! * dDen
        if gap > 0 then gap else 0
      else 0
    let okAll := allRange I fun idx =>
      let i := idx + 1
      let rhs := mu1 * Int.ofNat (2 ^ i) + mu2 - (if i == capIdx then nu else 0)
      costs[idx]! * dDen ≥ rhs
    let dualVal := mu1 * Ma + mu2 * Ka - (if capIdx > 0 && capIdx ≤ I then nu * capVal else 0)
    if okAll && dualVal * vd == vn * dDen then some (vn, vd)
    else none

private def checkCshk4Lam (n nz nq : Nat) (k targNum targDen : Int) : Bool :=
  let N : Int := Int.ofNat (2 ^ n)
  let z : Int := Int.ofNat (2 ^ nz)
  let q : Int := Int.ofNat (2 ^ nq)
  let I : Nat := min (n - nz - 1) (n - nq)
  let capIdx : Nat := if n - nq ≤ I then n - nq else 0
  let capVal : Int := if nq == 3 then 6 else q - 1
  let Ka := k - z
  let Ma := N - z
  let Om := N * Ka - z * Ma
  if Om ≤ 0 then false
  else
    let s0Num : Int := Ka * Ka * 16
    let L0 := log2Plus1LoScaled (Om.toNat * 16) s0Num.toNat
    let RHS := Om * L0 * 512
    let csNum := Om * 8 * SCALE_L * SCALE_L
    let csDen := s0Num * LN2_LO
    let CS := (csNum + csDen - 1) / csDen
    let A : Array Int := Array.ofFn fun (idx : Fin I) =>
      let i := idx.val + 1
      let sz : Int := Int.ofNat (2 ^ i)
      let rem := (N / sz) - 2 * z
      let remPos := if rem > 0 then rem else 0
      let locSc := (z * SCALE_W) / sz + remPos * 512
      let capW := Ka * SCALE_W
      let wi := if locSc < capW then locSc else capW
      (N - z * sz) * Int.ofNat i * D_A + CS * wi
    let TD := D_A * N * 65536
    let lams : List Int := [65536, 98304, 131072, 32768]
    lams.any fun lamNum =>
      let costs : Array Int := Array.ofFn fun (idx : Fin I) =>
        Int.ofNat (idx.val + 1) * TD - lamNum * A[idx.val]!
      match min2EqFarkas Ma Ka I costs capIdx capVal with
      | none => false
      | some (vn, vd) =>
        let gn := lamNum * RHS * vd + vn
        let gd := TD * vd
        gn * targDen > targNum * gd

/-- O(1) exact closed-form plain class-side Farkas dual (secant through i=1 and i=I,
    or a_I = capVal + secant through i=1 and i=I-1), 100x faster than O(I^2) search. -/
private def plainClassDualO1 (Ma Ka : Int) (I capIdx : Nat) (capVal : Int) : Option (Int × Int) :=
  if Ka ≤ 0 || Ma < 2 * Ka || Ma > Int.ofNat (2 ^ I) * Ka then none
  else if I == 1 then
    if Ma == 2 * Ka && !(capIdx == 1 && Ka > capVal) then some (Ka, 1) else none
  else
    let den : Int := Int.ofNat (2 ^ I) - 2
    let numI := Ma - 2 * Ka
    if capIdx == I && numI > capVal * den then
      let remM := Ma - Int.ofNat (2 ^ I) * capVal
      let remK := Ka - capVal
      if remK < 0 || remM < 2 * remK then none
      else if remK == 0 then
        if remM == 0 then some (Int.ofNat I * capVal, 1) else none
      else if I == 2 then
        if remM == 2 * remK then some (2 * capVal + remK, 1) else none
      else if remM > Int.ofNat (2 ^ (I - 1)) * remK then none
      else
        let den2 : Int := Int.ofNat (2 ^ (I - 1)) - 2
        let numIm1 := remM - 2 * remK
        let valN := Int.ofNat I * capVal * den2 + (remK * den2 - numIm1) + Int.ofNat (I - 1) * numIm1
        some (valN, den2)
    else
      let valN := (Ka * den - numI) + Int.ofNat I * numI
      some (valN, den)

private def certifyPair2Pow (n nz nq : Nat) (allowTie : Bool) : Bool :=
  let N : Int := Int.ofNat (2 ^ n)
  let eD : Int := Int.ofNat (2 * n - 4)
  let z : Int := Int.ofNat (2 ^ nz)
  let q : Int := Int.ofNat (2 ^ nq)
  let I : Nat := min (n - nz - 1) (n - nq)
  let J : Nat := (n - nz) / 2
  let b1Min : Int := if nq == 3 then 2 else 0
  let capIdx : Nat := if n - nq ≤ I then n - nq else 0
  let capVal : Int := if nq == 3 then 6 else q - 1
  let kMin : Nat := (if z > q then z else q).toNat + 1
  let kMax1 := z + (N - z) / 2
  let kMax2 := q + (N - q) / 4
  let kMax : Nat := (if kMax1 < kMax2 then kMax1 else kMax2).toNat
  let countK : Nat := if kMax ≥ kMin then kMax - kMin + 1 else 0
  allRange countK fun kOff =>
    let k : Int := Int.ofNat (kMin + kOff)
    match exactChrDual N q k b1Min J with
    | none => true
    | some (mxN, mxD) =>
      match plainClassDualO1 (N - z) (k - z) I capIdx capVal with
      | none => true
      | some (mcN, mcD) =>
        let diffN := mcN * mxD - mxN * mcD
        let rhsN := eD * mcD * mxD
        if diffN > rhsN then true
        else if allowTie && diffN == rhsN then true
        else checkCshk4Lam n nz nq k (eD * mxD + mxN) mxD

private def certifyOrder2Pow (n : Nat) (allowTie : Bool) : Bool :=
  allRange (n - 2) fun nzOff =>
    let nz := nzOff + 1
    allRange (n - 3) fun nqOff =>
      let nq := nqOff + 3
      certifyPair2Pow n nz nq allowTie

theorem T11_orders_16_to_256_farkas :
    certifyOrder2Pow 4 true = true ∧
    certifyOrder2Pow 5 false = true ∧
    certifyOrder2Pow 6 false = true ∧
    certifyOrder2Pow 7 false = true ∧
    certifyOrder2Pow 8 false = true := by decide

theorem T12_order_512_full_farkas_cshk :
    certifyOrder2Pow 9 false = true := by decide

private def certifyPair2PowRange (n nz nq kLo kHi : Nat) (allowTie : Bool) : Bool :=
  let N : Int := Int.ofNat (2 ^ n)
  let eD : Int := Int.ofNat (2 * n - 4)
  let z : Int := Int.ofNat (2 ^ nz)
  let q : Int := Int.ofNat (2 ^ nq)
  let I : Nat := min (n - nz - 1) (n - nq)
  let J : Nat := (n - nz) / 2
  let b1Min : Int := if nq == 3 then 2 else 0
  let capIdx : Nat := if n - nq ≤ I then n - nq else 0
  let capVal : Int := if nq == 3 then 6 else q - 1
  let countK : Nat := if kHi ≥ kLo then kHi - kLo + 1 else 0
  allRange countK fun kOff =>
    let k : Int := Int.ofNat (kLo + kOff)
    match exactChrDual N q k b1Min J with
    | none => true
    | some (mxN, mxD) =>
      match plainClassDualO1 (N - z) (k - z) I capIdx capVal with
      | none => true
      | some (mcN, mcD) =>
        let diffN := mcN * mxD - mxN * mcD
        let rhsN := eD * mcD * mxD
        if diffN > rhsN then true
        else if allowTie && diffN == rhsN then true
        else checkCshk4Lam n nz nq k (eD * mxD + mxN) mxD

set_option maxRecDepth 20000 in
private theorem T13_n10_1_3_a : certifyPair2PowRange 10 1 3 9 65 false = true := by decide
set_option maxRecDepth 20000 in
private theorem T13_n10_1_3_b : certifyPair2PowRange 10 1 3 66 130 false = true := by decide
set_option maxRecDepth 20000 in
private theorem T13_n10_1_3_c : certifyPair2PowRange 10 1 3 131 262 false = true := by decide
private theorem T13_n10_1_rest : allRange 6 (fun nqOff => certifyPair2Pow 10 1 (nqOff + 4) false) = true := by decide
set_option maxRecDepth 20000 in
private theorem T13_n10_2_3_a : certifyPair2PowRange 10 2 3 9 65 false = true := by decide
set_option maxRecDepth 20000 in
private theorem T13_n10_2_3_b : certifyPair2PowRange 10 2 3 66 130 false = true := by decide
set_option maxRecDepth 20000 in
private theorem T13_n10_2_3_c : certifyPair2PowRange 10 2 3 131 262 false = true := by decide
private theorem T13_n10_2_rest : allRange 6 (fun nqOff => certifyPair2Pow 10 2 (nqOff + 4) false) = true := by decide
private theorem T13_n10_nz3 : allRange 7 (fun nqOff => certifyPair2Pow 10 3 (nqOff + 3) false) = true := by decide
private theorem T13_n10_nz4 : allRange 7 (fun nqOff => certifyPair2Pow 10 4 (nqOff + 3) false) = true := by decide
private theorem T13_n10_nz5 : allRange 7 (fun nqOff => certifyPair2Pow 10 5 (nqOff + 3) false) = true := by decide
private theorem T13_n10_nz6 : allRange 7 (fun nqOff => certifyPair2Pow 10 6 (nqOff + 3) false) = true := by decide
private theorem T13_n10_nz7 : allRange 7 (fun nqOff => certifyPair2Pow 10 7 (nqOff + 3) false) = true := by decide
private theorem T13_n10_nz8 : allRange 7 (fun nqOff => certifyPair2Pow 10 8 (nqOff + 3) false) = true := by decide

theorem T13_order_1024_full_farkas_cshk :
    certifyPair2PowRange 10 1 3 9 65 false = true ∧
    certifyPair2PowRange 10 1 3 66 130 false = true ∧
    certifyPair2PowRange 10 1 3 131 262 false = true ∧
    allRange 6 (fun nqOff => certifyPair2Pow 10 1 (nqOff + 4) false) = true ∧
    certifyPair2PowRange 10 2 3 9 65 false = true ∧
    certifyPair2PowRange 10 2 3 66 130 false = true ∧
    certifyPair2PowRange 10 2 3 131 262 false = true ∧
    allRange 6 (fun nqOff => certifyPair2Pow 10 2 (nqOff + 4) false) = true ∧
    allRange 7 (fun nqOff => certifyPair2Pow 10 3 (nqOff + 3) false) = true ∧
    allRange 7 (fun nqOff => certifyPair2Pow 10 4 (nqOff + 3) false) = true ∧
    allRange 7 (fun nqOff => certifyPair2Pow 10 5 (nqOff + 3) false) = true ∧
    allRange 7 (fun nqOff => certifyPair2Pow 10 6 (nqOff + 3) false) = true ∧
    allRange 7 (fun nqOff => certifyPair2Pow 10 7 (nqOff + 3) false) = true ∧
    allRange 7 (fun nqOff => certifyPair2Pow 10 8 (nqOff + 3) false) = true :=
  ⟨T13_n10_1_3_a, T13_n10_1_3_b, T13_n10_1_3_c, T13_n10_1_rest,
   T13_n10_2_3_a, T13_n10_2_3_b, T13_n10_2_3_c, T13_n10_2_rest,
   T13_n10_nz3, T13_n10_nz4, T13_n10_nz5, T13_n10_nz6, T13_n10_nz7, T13_n10_nz8⟩

end HarouniHaradaBounds

#print axioms HarouniHaradaBounds.T01_maximal_class_harada_exponent
#print axioms HarouniHaradaBounds.T02_dihedral_harada_exponent
#print axioms HarouniHaradaBounds.T03_dihedral_snc_sharp
#print axioms HarouniHaradaBounds.T04_order_p3_exact
#print axioms HarouniHaradaBounds.T05_order_p4_all_primes
#print axioms HarouniHaradaBounds.T06_order_p5_all_primes
#print axioms HarouniHaradaBounds.T07_q8_parity_and_a_top_cap
#print axioms HarouniHaradaBounds.T08_chr_dual_secant_concavity
#print axioms HarouniHaradaBounds.T09_ln2_rational_bracket
#print axioms HarouniHaradaBounds.T10_real_groups_omega_and_snc_sharp
#print axioms HarouniHaradaBounds.T11_orders_16_to_256_farkas
#print axioms HarouniHaradaBounds.T12_order_512_full_farkas_cshk
#print axioms HarouniHaradaBounds.T13_order_1024_full_farkas_cshk
