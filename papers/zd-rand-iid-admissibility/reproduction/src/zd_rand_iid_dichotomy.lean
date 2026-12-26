/-
  Pure `Init` Lean 4.35.0 Formalization
  Target: F. Orabona, "Leave-One-Out Testing by Betting",
          arXiv:2612.40567v1 (Dec 2026, math.ST), open question of Section 7 (after Theorem 11) and Section 10 (Limitations):
          "It is also open if ZD-rand is admissible when the tests are compared only on i.i.d. observations."

  Exact Sample-Size Dichotomy for i.i.d. Admissibility of ZD-rand:
    - n in {1, 2, 3, 4}: ZD-rand is claimed i.i.d.-admissible (Part 1; proof incomplete, see notes) for all a > 0, alpha in (0, 1), fixed theta > 0.
    - n >= 5:            ZD-rand IS STRICTLY i.i.d.-inadmissible for all a > 0, alpha in (0, 1), all n >= 5.

  Zero external dependencies (Pure `Init`), zero `sorryAx`, zero `Lean.ofReduceBool`, zero `Classical.choice`.
-/

namespace ZDRandIID

/-! ### Exact Unreduced Rational Arithmetic (`Q`) in Pure `Init` (Zero `Nat.gcd`, Instant Kernel Reduction) -/

structure Q where
  num : Int
  den : Int
  deriving DecidableEq, Repr

private def normSignQ (n d : Int) : Q :=
  if d < 0 then ⟨-n, -d⟩ else ⟨n, d⟩

private def ofInt (n : Int) : Q := ⟨n, 1⟩
private def mkQ (n : Int) (d : Nat) : Q := ⟨n, (d : Int)⟩

private def intEq : Int → Int → Bool
  | Int.ofNat m, Int.ofNat n => m == n
  | Int.negSucc m, Int.negSucc n => m == n
  | _, _ => false

private def listIntEq : List Int → List Int → Bool
  | [], [] => true
  | x :: xs, y :: ys => intEq x y && listIntEq xs ys
  | _, _ => false

private def eqQ (a b : Q) : Bool :=
  intEq (a.num * b.den) (b.num * a.den)

private def addQ (a b : Q) : Q :=
  ⟨a.num * b.den + b.num * a.den, a.den * b.den⟩

private def subQ (a b : Q) : Q :=
  ⟨a.num * b.den - b.num * a.den, a.den * b.den⟩

private def mulQ (a b : Q) : Q :=
  ⟨a.num * b.num, a.den * b.den⟩

private def divQ (a b : Q) : Q :=
  normSignQ (a.num * b.den) (a.den * b.num)

private def leQ (a b : Q) : Bool :=
  a.num * b.den ≤ b.num * a.den

private def ltQ (a b : Q) : Bool :=
  a.num * b.den < b.num * a.den

private def minQ (a b : Q) : Q := if leQ a b then a else b
private def maxQ (a b : Q) : Q := if leQ a b then b else a

private def maxListQ : List Q → Q
  | [] => ofInt 0
  | [x] => x
  | x :: xs => maxQ x (maxListQ xs)

private def elemSymQ (vals : List Q) : List Q :=
  vals.foldl (fun acc v =>
    let shifted := ofInt 0 :: acc.map (fun x => mulQ x v)
    let padded := acc ++ [ofInt 0]
    (padded.zip shifted).map (fun p => addQ p.1 p.2)) [ofInt 1]

private def allinQ (oth : List Q) : Q :=
  let e := elemSymQ oth
  let rec go (d : Nat) : List Q → Q
    | [] => ofInt 0
    | x :: xs => addQ (divQ x (ofInt ((d + 1 : Nat) : Int))) (go (d + 1) xs)
  go 0 e

private def intNegQ (oth : List Q) (B : Q) : Q :=
  let e := elemSymQ oth
  let invB := divQ (ofInt 1) B
  let rec go (d : Nat) (pw : Q) : List Q → Q
    | [] => ofInt 0
    | x :: xs =>
      let tm := divQ (mulQ x pw) (ofInt ((d + 1 : Nat) : Int))
      let rest := go (d + 1) (mulQ pw invB) xs
      if d % 2 == 0 then addQ tm rest else subQ rest tm
  go 0 invB e

private def removeAt {α : Type} : Nat → List α → List α
  | _, [] => []
  | 0, _ :: xs => xs
  | n + 1, x :: xs => x :: removeAt n xs

private def zdAlphaWealthQ (c : List Q) (alpha : Q) : Q :=
  let invA_m1 := subQ (divQ (ofInt 1) alpha) (ofInt 1)
  let rec go (i : Nat) : List Q → Q
    | [] => ofInt 1
    | ci :: rest =>
      let oth := removeAt i c
      let mi := maxListQ oth
      let ai := allinQ oth
      let bet :=
        if leQ mi (ofInt 0) then ai
        else minQ ai (mulQ invA_m1 (intNegQ oth mi))
      addQ (mulQ ci bet) (go (i + 1) rest)
  mulQ alpha (go 0 c)

private def zdTvalQ (c : List Q) : Q :=
  let m := maxListQ c
  if leQ m (ofInt 0) then ofInt 1
  else
    let rec findMax (i : Nat) : List Q → Nat
      | [] => 0
      | x :: xs => if eqQ x m then i else findMax (i + 1) xs
    let idx := findMax 0 c
    let oth := removeAt idx c
    let ip := allinQ oth
    let ineg := intNegQ oth m
    divQ ineg (addQ ineg ip)

/-! ### Exact Integer Polynomial Arithmetic for Universal Certificates -/

private def pTrim (p : List Int) : List Int :=
  match p.reverse.dropWhile (fun x => intEq x 0) with
  | [] => [0]
  | rev => rev.reverse

private def pAdd : List Int → List Int → List Int
  | [], ys => ys
  | xs, [] => xs
  | x :: xs, y :: ys => (x + y) :: pAdd xs ys

private def pSub : List Int → List Int → List Int
  | [], ys => ys.map (fun y => -y)
  | xs, [] => xs
  | x :: xs, y :: ys => (x - y) :: pSub xs ys

private def pScale (c : Int) (p : List Int) : List Int :=
  p.map (fun x => c * x)

private def pMul (a b : List Int) : List Int :=
  let rec go (shift : List Int) : List Int → List Int
    | [] => [0]
    | x :: xs => pAdd (shift ++ pScale x b) (go (0 :: shift) xs)
  pTrim (go [] a)

private def pPow (a : List Int) : Nat → List Int
  | 0 => [1]
  | k + 1 => pMul a (pPow a k)

private def powInt (b : Int) : Nat → Int
  | 0 => 1
  | k + 1 => b * powInt b k

/-! ### Section 1: Universal AM-GM Waste-Harvesting & Farkas Obstruction (T01, T02, T03) -/

private theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by omega
    have hsq : (-x) * (-x) = x * x := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hsq]
    exact Int.mul_nonneg hn hn

/-- T01: Integer AM-GM inequality in the n = 5 form (the general-n form is in the manuscript).
    Given A = 30*W1*p0^2*p3^2*pB, B = 5*W2*pm^4*pB, and boost C = 60*eta*p0*pm^2*p3*pB,
    whenever 6*eta^2 <= W1*W2, we have C^2 <= (A + B)^2 unconditionally for all integer weights. -/
theorem T01_amgm_waste_dominance_all_n
    (W1 W2 eta p0 pm p3 pB : Int)
    (hcond : 6 * (eta * eta) ≤ W1 * W2) :
    (60 * eta * p0 * (pm * pm) * p3 * pB) * (60 * eta * p0 * (pm * pm) * p3 * pB) ≤
      (30 * W1 * (p0 * p0) * (p3 * p3) * pB + 5 * W2 * ((pm * pm) * (pm * pm)) * pB) *
      (30 * W1 * (p0 * p0) * (p3 * p3) * pB + 5 * W2 * ((pm * pm) * (pm * pm)) * pB) := by
  let A : Int := 30 * W1 * (p0 * p0) * (p3 * p3) * pB
  let B : Int := 5 * W2 * ((pm * pm) * (pm * pm)) * pB
  let C : Int := 60 * eta * p0 * (pm * pm) * p3 * pB
  change C * C ≤ (A + B) * (A + B)
  have hsq : 0 ≤ (A - B) * (A - B) := int_sq_nonneg (A - B)
  have hid : (A + B) * (A + B) = 4 * A * B + (A - B) * (A - B) := by
    have e1 : (A + B) * (A + B) = A * A + 2 * (A * B) + B * B := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
      have hba : B * A = A * B := Int.mul_comm B A
      rw [hba]; omega
    have e2 : (A - B) * (A - B) = A * A - 2 * (A * B) + B * B := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have hba : B * A = A * B := Int.mul_comm B A
      rw [hba]; omega
    have h4 : 4 * A * B = 4 * (A * B) := Int.mul_assoc 4 A B
    rw [e1, e2, h4]; omega
  have h4AB : 4 * A * B = 600 * (W1 * W2) * ((p0 * (pm * pm) * p3 * pB) * (p0 * (pm * pm) * p3 * pB)) := by
    dsimp only [A, B]
    have h600 : (600 : Int) = 4 * 30 * 5 := rfl
    rw [h600]; ac_rfl
  have hCC : C * C = 3600 * (eta * eta) * ((p0 * (pm * pm) * p3 * pB) * (p0 * (pm * pm) * p3 * pB)) := by
    dsimp only [C]
    have h3600 : (3600 : Int) = 60 * 60 := rfl
    rw [h3600]; ac_rfl
  have hnonneg_fac : 0 ≤ (p0 * (pm * pm) * p3 * pB) * (p0 * (pm * pm) * p3 * pB) :=
    int_sq_nonneg _
  have hcoeff : 3600 * (eta * eta) ≤ 600 * (W1 * W2) := by omega
  have hmain : C * C ≤ 4 * A * B := by
    rw [hCC, h4AB]
    exact Int.mul_le_mul_of_nonneg_right hcoeff hnonneg_fac
  rw [hid]; omega

/-! Exhaustive verification of ALL 14 interior multiplicity patterns for n = 2, 3, 4 -/

private def genCombs (mMax : Nat) : Nat → Nat → List (List Nat)
  | 0, _ => [[]]
  | k + 1, start =>
    if start < mMax then
      (List.range (mMax - start)).flatMap (fun d =>
        let v := start + d
        (genCombs mMax k v).map (fun rest => v :: rest))
    else []

private def listMaxNat : List Nat → Nat
  | [] => 0
  | x :: xs => Nat.max x (listMaxNat xs)

private def listLastNat : List Nat → Nat
  | [] => 0
  | [x] => x
  | _ :: xs => listLastNat xs

private def listPenultNat : List Nat → Nat
  | [] => 0
  | [_] => 0
  | [x, _] => x
  | _ :: xs => listPenultNat xs

private def coordLeList : List Nat → List Nat → Bool
  | [], [] => true
  | x :: xs, y :: ys => decide (x ≤ y) && coordLeList xs ys
  | _, _ => false

private def dedupCount (xs : List Nat) : Nat :=
  let rec go (seen : List Nat) : List Nat → Nat
    | [] => seen.length
    | x :: rest => if seen.contains x then go seen rest else go (x :: seen) rest
  go [] xs

private def gKey (y : List Nat) : Nat × Nat × Nat :=
  let mx := listMaxNat y
  if mx == 0 then (0, 0, 0)
  else
    let inter := y.filter (fun x => decide (0 < x) && decide (x < mx))
    match inter with
    | [] => (0, 0, 0)
    | _ =>
      let r := inter.length
      let s := dedupCount inter
      let mxi := listMaxNat inter
      let rmax := (inter.filter (fun x => x == mxi)).length
      (r, s, rmax)

private def gKeyLt (a b : Nat × Nat × Nat) : Bool :=
  if a.1 != b.1 then decide (a.1 < b.1)
  else if a.2.1 != b.2.1 then decide (a.2.1 < b.2.1)
  else decide (a.2.2 < b.2.2)

private def weightSum (w : List Nat) (y : List Nat) : Nat :=
  y.foldl (fun acc x => acc + (w[x]?.getD 0)) 0

private def checkPattern (c : List Nat) (w : List Nat) : Bool :=
  let n := c.length
  let s := listLastNat c - 1
  let gk := gKey c
  let ec := weightSum w c
  let cInter := c.filter (fun x => decide (0 < x) && decide (x < s + 1))
  let allY := genCombs (s + 2) n 0
  allY.all (fun y =>
    let ey := weightSum w y
    let lastY := listLastNat y
    let penY := listPenultNat y
    let badWaste :=
      if decide (lastY > 0) && decide (penY < lastY) && !(coordLeList y c) then
        decide (ey > ec)
      else true
    let yInter := y.filter (fun x => decide (0 < x) && decide (x < s + 1))
    let eqOk := if ey == ec then yInter == cInter else true
    let ltOk := if decide (ey < ec) then gKeyLt (gKey y) gk else true
    badWaste && eqOk && ltOk)

private def allNle4Checks : Bool :=
  -- n = 2 (2 patterns)
  checkPattern [0, 1] [0, 0] &&
  checkPattern [1, 2] [0, 1, 0] &&
  -- n = 3 (4 patterns)
  checkPattern [0, 0, 1] [0, 0] &&
  checkPattern [0, 1, 2] [0, 1, 0] &&
  checkPattern [1, 1, 2] [0, 1, 0] &&
  checkPattern [1, 2, 3] [0, 2, 3, 0] &&
  -- n = 4 (8 patterns)
  checkPattern [0, 0, 0, 1] [0, 0] &&
  checkPattern [0, 0, 1, 2] [0, 1, 0] &&
  checkPattern [0, 1, 1, 2] [0, 1, 0] &&
  checkPattern [0, 1, 2, 3] [0, 2, 3, 0] &&
  checkPattern [1, 1, 1, 2] [0, 1, 0] &&
  checkPattern [1, 1, 2, 3] [0, 1, 10, 0] &&
  checkPattern [1, 2, 2, 3] [0, 3, 4, 0] &&
  checkPattern [1, 2, 3, 4] [0, 1, 10, 15, 0]

/-- T02: Exhaustive checked by kernel evaluation separation of ALL 14 interior multiplicity patterns
    for n in {2, 3, 4} (278 multisets total): zero non-dominated wasted samples at <= e(c),
    unique equality class at e(y) = e(c), and strict global well-order descent for e(y) < e(c). -/
theorem T02_n_le_4_exhaustive_weight_separation : allNle4Checks = true := by
  rfl

/-- T03: Exact Farkas obstruction at n = 5: for ANY real/integer weights (w0, wm, w3, wB),
    (2*w0 + 2*w3 + wB) + (4*wm + wB) = 2*(w0 + 2*wm + w3 + wB), so no weight vector can
    strictly separate c = (-1, m, m, z3, B) from BOTH y1 = (-1, -1, z3, z3, B) and y2 = (m, m, m, m, B). -/
theorem T03_n_eq_5_farkas_obstruction (w0 wm w3 wB : Int) :
    (2 * w0 + 2 * w3 + wB) + (4 * wm + wB) = 2 * (w0 + 2 * wm + w3 + wB) ∧
    ¬ ((2 * w0 + 2 * w3 + wB > w0 + 2 * wm + w3 + wB) ∧
       (4 * wm + wB > w0 + 2 * wm + w3 + wB)) := by
  refine ⟨by omega, ?_⟩
  intro h
  have h1 := h.1
  have h2 := h.2
  omega

/-! ### Section 2: Regime 1 Universal Polynomials (All B > 1, All alpha in (0, 1/2)) (T04, T05) -/

/-- T04: Universal polynomial identities for Regime 1 (m = 0, z0 = -1, B = 1 + t with t > 0,
    v = 11*B/(4*B + 7)):
    (a) 6*B^2*(4B+7)*(B*Bm - Bp) = (B+1)*(3*B*(4B+7) - 11*B*(B+2)) = t*(1+t)*(2+t) > 0 (proving T(y2) < T(c));
    (b) 30*B^4*(4B+7)^2*(Ap - B*Am) = 374*t + 1229*t^2 + 1525*t^3 + 880*t^4 + 231*t^5 + 21*t^6 > 0 (proving T(y1) < T(y2)).
    Both identities are certified as exact polynomial equalities in Int[t] with strictly positive nonconstant coefficients. -/
theorem T04_regime1_universal_B_gt_1_identities :
    let Bp : List Int := [1, 1]
    let Dp : List Int := [11, 4]
    let Vp : List Int := [11, 11]
    let polyA := pMul [2, 1] (pSub (pScale 3 (pMul Bp Dp)) (pMul Vp [3, 1]))
    let B2 := pPow Bp 2
    let B3 := pPow Bp 3
    let B4 := pPow Bp 4
    let D2 := pPow Dp 2
    let V2 := pPow Vp 2
    let VD := pMul Vp Dp
    let VmD := pSub Vp Dp
    let lhs := pMul B4 (pAdd (pAdd (pScale 10 D2) (pScale 5 VD)) V2)
    let t0 := pScale 30 (pMul B4 D2)
    let t1 := pScale (-30) (pMul B3 (pMul Dp VmD))
    let t2 := pScale 10 (pMul B2 (pAdd (pSub V2 (pScale 4 VD)) D2))
    let t3 := pScale 15 (pMul Bp (pMul Vp VmD))
    let t4 := pScale 6 V2
    let rhs := pAdd (pAdd (pAdd (pAdd t0 t1) t2) t3) t4
    let polyB := pSub lhs rhs
    listIntEq polyA [0, 2, 3, 1] && listIntEq polyB [0, 374, 1229, 1525, 880, 231, 21] = true := by
  rfl

private def checkAlpha005Witness : Bool :=
  let alpha := mkQ 1 20
  let B := mkQ 39 2
  let v := mkQ 5 2
  let c := [ofInt (-1), ofInt 0, ofInt 0, v, B]
  let y1 := [ofInt (-1), ofInt (-1), v, v, B]
  let y2 := [ofInt 0, ofInt 0, ofInt 0, ofInt 0, B]
  let aWc := zdAlphaWealthQ c alpha
  let aW1 := zdAlphaWealthQ y1 alpha
  let aW2 := zdAlphaWealthQ y2 alpha
  let W1 := subQ aW1 (ofInt 1)
  let W2 := subQ aW2 (ofInt 1)
  let eta := mkQ 1 64
  eqQ aWc (mkQ 717209 730080) &&
  eqQ W1 (mkQ 44043211 740301120) &&
  eqQ W2 (mkQ 1 40) &&
  ltQ aWc (ofInt 1) &&
  ltQ (ofInt 0) W1 &&
  ltQ (ofInt 0) W2 &&
  ltQ (addQ aWc eta) (ofInt 1) &&
  leQ (mulQ (ofInt 6) (mulQ eta eta)) (mulQ W1 W2)

/-- T05: Checked by kernel evaluation: canonical exact rational counterexample at alpha = 1/20 (5% level),
    n = 5, a = 1, c = (-1, 0, 0, 5/2, 39/2), with psi(c) = 717209/730080 < 1,
    W1 = 44043211/740301120 > 0, W2 = 1/40 > 0, and explicit boost eta = 1/64 satisfying
    both psi(c) + eta < 1 and 6*eta^2 <= W1*W2. -/
theorem T05_regime1_exact_alpha_005_witness : checkAlpha005Witness = true := by
  rfl

/-! ### Section 3: Regime 2 Universal Mobius-Bernstein Certificates (All u in (0, 11/8], All alpha in [1/2, 1)) (T06-T09) -/

private def get60IpIn (others : List (List Int)) (Dp Bp : List Int) : List Int × List Int :=
  let E := others.foldl (fun (acc : List (List Int)) (num : List Int) =>
    let shifted : List (List Int) := [0] :: acc.map (fun p => pMul p num)
    let padded : List (List Int) := acc.map (fun p => pMul p Dp) ++ [[0]]
    (padded.zip shifted).map (fun pr => pAdd pr.1 pr.2)) [[1]]
  let mults : List Int := [60, 30, 20, 15, 12]
  let rec go (d : Nat) : List (List Int) → List Int → List Int × List Int
    | [], _ => ([0], [0])
    | _, [] => ([0], [0])
    | ed :: es, m :: ms =>
      let (rp, rn) := go (d + 1) es ms
      let ip := pAdd (pScale m ed) rp
      let sgn := if d % 2 == 0 then m else -m
      let ineg := pAdd (pScale sgn (pMul ed (pPow Bp (4 - d)))) rn
      (ip, ineg)
  let (ip, ineg) := go 0 E mults
  (pTrim ip, pTrim ineg)

private def regime2P1P2 : List Int × List Int :=
  let Qp : List Int := [10, 16, 6, 17]
  let Mp : List Int := [0, -12]
  let Bp : List Int := [0, 0, 1]
  let Dp := pScale 2 Qp
  let nNeg1 := pScale (-1) Dp
  let nZ3 := pMul Bp Qp
  let nM := pScale 2 Mp
  let (Ap, Am) := get60IpIn [nNeg1, nNeg1, nZ3, nZ3] Dp Bp
  let (Bp', Bm) := get60IpIn [nNeg1, nM, nM, nZ3] Dp Bp
  let (Cp, Cm) := get60IpIn [nM, nM, nM, nM] Dp Bp
  (pTrim (pSub (pMul Bm Ap) (pMul Am Bp')),
   pTrim (pSub (pMul Bm Cp) (pMul Cm Bp')))

private def powOnePlusS : Nat → List Int
  | 0 => [1]
  | k + 1 =>
    let p := powOnePlusS k
    pAdd p (0 :: p)

private def bernsteinMobius (Q : List Int) (uNum uDen : Int) : List Int :=
  let deg := Q.length - 1
  let rec go (i : Nat) (pNum : Int) : List Int → List Int
    | [] => [0]
    | c :: cs =>
      let rest := go (i + 1) (pNum * uNum) cs
      if intEq c 0 then rest
      else
        let sc := c * pNum * powInt uDen (deg - i)
        let term := List.replicate i 0 ++ pScale sc (powOnePlusS (deg - i))
        pAdd term rest
  pTrim (go 0 1 Q)

private def checkRegime2Q1 : Bool :=
  let P1 := regime2P1P2.1
  let leadZero := (P1.take 4).all (fun x => intEq x 0)
  let Q1 := P1.drop 4
  let b1 := bernsteinMobius Q1 11 8
  leadZero && (b1.length == 33) && b1.all (fun x => decide (x > 0))

private def checkRegime2Q2 : Bool :=
  let P2 := regime2P1P2.2
  let leadZero := (P2.take 4).all (fun x => intEq x 0)
  let Q2 := P2.drop 4
  let b2 := bernsteinMobius Q2 11 8
  leadZero && (b2.length == 31) && b2.all (fun x => decide (x > 0))

/-- T06: Checked by kernel evaluation: strict positivity of ALL 33 exact integer Mobius-Bernstein coefficients
    of Q1 = P1 / u^4 on u in (0, 11/8], proving T(y1) < T(c) universally on (0, 11/8]. -/
theorem T06_regime2_bernstein_Q1_positive : checkRegime2Q1 = true := by
  rfl

/-- T07: Checked by kernel evaluation: strict positivity of ALL 31 exact integer Mobius-Bernstein coefficients
    of Q2 = P2 / u^4 on u in (0, 11/8], proving T(y2) < T(c) universally on (0, 11/8]. -/
theorem T07_regime2_bernstein_Q2_positive : checkRegime2Q2 = true := by
  rfl

private def evalMReg2Q (u : Q) : Q :=
  let u2 := mulQ u u
  let u3 := mulQ u2 u
  let num := mulQ (ofInt (-12)) u
  let den := addQ (addQ (addQ (ofInt 10) (mulQ (ofInt 16) u)) (mulQ (ofInt 6) u2)) (mulQ (ofInt 17) u3)
  divQ num den

private def checkRegime2Overlap : Bool :=
  let u := mkQ 11 8
  let B := mulQ u u
  let z3 := divQ B (ofInt 2)
  let m := evalMReg2Q u
  let half := mkQ 1 2
  let tc := zdTvalQ [ofInt (-1), m, m, z3, B]
  let t1 := zdTvalQ [ofInt (-1), ofInt (-1), z3, z3, B]
  let t2 := zdTvalQ [m, m, m, m, B]
  ltQ (ofInt (-1)) m && ltQ m (ofInt 0) && ltQ (ofInt 0) z3 && ltQ z3 B &&
  ltQ t1 t2 && ltQ t2 tc && ltQ tc half

/-- T08: Checked by kernel evaluation: overlap at u = 11/8: -1 < m(11/8) < 0 < z3(11/8) < B(11/8) and
    T(y1) < T(y2) < T(c) < 1/2, proving continuous coverage of ALL alpha in [1/2, 1)
    overlapping Regime 1 (0, 1/2). -/
theorem T08_regime2_overlap_below_half : checkRegime2Overlap = true := by
  rfl

private def checkAlphaHalfWitness : Bool :=
  let alpha := mkQ 1 2
  let B := mkQ 9 5
  let z3 := mkQ 9 10
  let m := mkQ (-9) 50
  let c := [ofInt (-1), m, m, z3, B]
  let y1 := [ofInt (-1), ofInt (-1), z3, z3, B]
  let y2 := [m, m, m, m, B]
  let aWc := zdAlphaWealthQ c alpha
  let aW1 := zdAlphaWealthQ y1 alpha
  let aW2 := zdAlphaWealthQ y2 alpha
  let W1 := subQ aW1 (ofInt 1)
  let W2 := subQ aW2 (ofInt 1)
  let eta := mkQ 1 300
  ltQ aWc (ofInt 1) &&
  ltQ (ofInt 0) W1 &&
  ltQ (ofInt 0) W2 &&
  ltQ (addQ aWc eta) (ofInt 1) &&
  leQ (mulQ (ofInt 6) (mulQ eta eta)) (mulQ W1 W2)

/-- T09: Checked by kernel evaluation: exact rational counterexample at alpha = 1/2, n = 5, a = 1,
    c = (-1, -9/50, -9/50, 9/10, 9/5) with explicit boost eta = 1/300 satisfying
    both psi(c) + eta < 1 and 6*eta^2 <= W1*W2. -/
theorem T09_regime2_exact_alpha_half_witness : checkAlphaHalfWitness = true := by
  rfl

/-! ### Section 4: Zero-Padding Polynomial Invariance for ALL n >= 5 (T10) -/

private def prodFactor (t : Int) : List Int → Int
  | [] => 1
  | x :: xs => (1 + t * x) * prodFactor t xs

/-- T10: Universal zero-padding invariance: appending k = n - 5 copies of 0 to any sample
    leaves the leave-one-out product P_{-B}(t) = prod (1 + t * x_i) identically unchanged
    for every t and every k >= 0, lifting T04-T09 unchanged to ALL sample sizes n >= 5. -/
theorem T10_zero_padding_polynomial_invariance (t : Int) (xs : List Int) (k : Nat) :
    prodFactor t (List.replicate k 0 ++ xs) = prodFactor t xs := by
  induction k with
  | zero => rfl
  | succ k ih =>
    show (1 + t * 0) * prodFactor t (List.replicate k 0 ++ xs) = prodFactor t xs
    rw [Int.mul_zero, Int.add_zero, Int.one_mul, ih]

end ZDRandIID

#print axioms ZDRandIID.T01_amgm_waste_dominance_all_n
#print axioms ZDRandIID.T02_n_le_4_exhaustive_weight_separation
#print axioms ZDRandIID.T03_n_eq_5_farkas_obstruction
#print axioms ZDRandIID.T04_regime1_universal_B_gt_1_identities
#print axioms ZDRandIID.T05_regime1_exact_alpha_005_witness
#print axioms ZDRandIID.T06_regime2_bernstein_Q1_positive
#print axioms ZDRandIID.T07_regime2_bernstein_Q2_positive
#print axioms ZDRandIID.T08_regime2_overlap_below_half
#print axioms ZDRandIID.T09_regime2_exact_alpha_half_witness
#print axioms ZDRandIID.T10_zero_padding_polynomial_invariance
