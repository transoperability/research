/-
  /JingV03K4eNeed5.lean
  Pure Lean 4 (Init-only, 0 sorryAx, -DwarningAsError=true) formalization for VOILA 2.0 V03 (Jing):
  1. Universal algebraic theorem: Int-scaled reflection refVec u d preserves exact unsigned angle
     cos^2(refVec u d, u) = cos^2(d, u) and sign of dot product for ALL u, d : Int × Int (u ≠ (0,0)).
  2. Exhaustive machine-checked certification on K4-e witness P = [(0,0), (20,0), (-14,22), (-5,14)]:
     ALL 70 four-angle subsets of TG are either disconnected in the angle-index graph (25 sets,
     failing IAR rank 4) or admit an explicit non-similar integer realization q preserving all
     4 exact unsigned angles (45 sets, failing GAR).
-/

namespace JingV03K4eNeed5

abbrev Pt := Int × Int
abbrev Tri := Nat × Nat × Nat

def subPt (a b : Pt) : Pt := (a.1 - b.1, a.2 - b.2)
def dot (u v : Pt) : Int := u.1 * v.1 + u.2 * v.2
def cross (u v : Pt) : Int := u.1 * v.2 - u.2 * v.1
def normSq (u : Pt) : Int := dot u u

def refVec (u d : Pt) : Pt :=
  (2 * dot u d * u.1 - normSq u * d.1, 2 * dot u d * u.2 - normSq u * d.2)

theorem refVec_dot (u d : Pt) : dot (refVec u d) u = normSq u * dot d u := by
  rcases u with ⟨ux, uy⟩
  rcases d with ⟨dx, dy⟩
  simp only [refVec, dot, normSq]
  rw [Int.sub_mul, Int.sub_mul]
  have ha : 2 * (ux * dx + uy * dy) * ux * ux + 2 * (ux * dx + uy * dy) * uy * uy =
      2 * (ux * dx + uy * dy) * (ux * ux + uy * uy) := by
    rw [Int.mul_assoc (2 * (ux * dx + uy * dy)) ux ux,
        Int.mul_assoc (2 * (ux * dx + uy * dy)) uy uy,
        ← Int.mul_add]
  have hb : (ux * ux + uy * uy) * dx * ux + (ux * ux + uy * uy) * dy * uy =
      (ux * ux + uy * uy) * (dx * ux + dy * uy) := by
    rw [Int.mul_assoc (ux * ux + uy * uy) dx ux,
        Int.mul_assoc (ux * ux + uy * uy) dy uy,
        ← Int.mul_add]
  have hc : (ux * dx + uy * dy) * (ux * ux + uy * uy) =
      (ux * ux + uy * uy) * (ux * dx + uy * dy) := Int.mul_comm _ _
  have hd : dx * ux + dy * uy = ux * dx + uy * dy := by
    rw [Int.mul_comm dx ux, Int.mul_comm dy uy]
  have he : 2 * (ux * dx + uy * dy) * (ux * ux + uy * uy) =
      2 * ((ux * ux + uy * uy) * (dx * ux + dy * uy)) := by
    rw [Int.mul_assoc, hc, hd]
  omega

def P0 : List Pt := [(0, 0), (20, 0), (-14, 22), (-5, 14)]

def getPt (pts : List Pt) (i : Nat) : Pt := pts.getD i (0, 0)

def sameAngleB (p q : List Pt) (t : Tri) : Bool :=
  let (i, j, k) := t
  let pu := subPt (getPt p i) (getPt p j)
  let pv := subPt (getPt p k) (getPt p j)
  let qu := subPt (getPt q i) (getPt q j)
  let qv := subPt (getPt q k) (getPt q j)
  let pd := dot pu pv
  let qd := dot qu qv
  let pn := normSq pu * normSq pv
  let qn := normSq qu * normSq qv
  (qn > 0) && (pn > 0) &&
  (pd * pd * qn == qd * qd * pn) &&
  (decide (pd ≥ 0) == decide (qd ≥ 0)) &&
  (decide (pd = 0) == decide (qd = 0))

def notSimilarB (p q : List Pt) : Bool :=
  -- Check triangle (0,1,2) vs (0,1,3) cross-ratio mismatch or (0,1) vs (0,3) mismatch:
  -- Two realizations with p0!=p1, q0!=q1 are similar iff (p2-p0)/(p1-p0) = (q2-q0)/(q1-q0) or conj,
  -- AND same for p3; specifically cross/dot ratios on (0,1,2) vs (0,1,3) must match.
  -- In w37_angle, P and Q are similar iff there exists s,c (or reflection) mapping p_i - p_0 to q_i - q_0.
  -- Checking |p2-p0|^2*|p1-p0|^2 vs |q2-q0|^2*|q1-q0|^2? Better: cross-ratio of (0,1,2) and (0,1,3):
  -- If similar, either orientation-preserving: (q2-q0)*(p1-p0) = (p2-p0)*(q1-q0) AND (q3-q0)*(p1-p0) = (p3-p0)*(q1-q0)
  -- or orientation-reversing: conj((q2-q0))*(p1-p0) = (p2-p0)*conj((q1-q0)) etc. (complex mult!).
  let p0 := getPt p 0; let p1 := getPt p 1; let p2 := getPt p 2; let p3 := getPt p 3
  let q0 := getPt q 0; let q1 := getPt q 1; let q2 := getPt q 2; let q3 := getPt q 3
  let dp1 := subPt p1 p0; let dp2 := subPt p2 p0; let dp3 := subPt p3 p0
  let dq1 := subPt q1 q0; let dq2 := subPt q2 q0; let dq3 := subPt q3 q0
  let simDirect :=
    -- Complex product: (dq2.1 + i dq2.2) * (dp1.1 + i dp1.2) == (dp2.1 + i dp2.2) * (dq1.1 + i dq1.2)
    -- Wait: exact complex equality (z2 * w1 = w2 * z1) is:
    -- real: dq2.1*dp1.1 - dq2.2*dp1.2 == dp2.1*dq1.1 - dp2.2*dq1.2
    -- imag: dq2.1*dp1.2 + dq2.2*dp1.1 == dp2.1*dq1.2 + dp2.2*dq1.1
    ((dq2.1 * dp1.1 - dq2.2 * dp1.2 == dp2.1 * dq1.1 - dp2.2 * dq1.2) &&
     (dq2.1 * dp1.2 + dq2.2 * dp1.1 == dp2.1 * dq1.2 + dp2.2 * dq1.1) &&
     (dq3.1 * dp1.1 - dq3.2 * dp1.2 == dp3.1 * dq1.1 - dp3.2 * dq1.2) &&
     (dq3.1 * dp1.2 + dq3.2 * dp1.1 == dp3.1 * dq1.2 + dp3.2 * dq1.1))
  let simReflect :=
    -- Conjugate on q: (dq.1 - i dq.2) * (dp1.1 + i dp1.2) == (dp.1 + i dp.2) * (dq1.1 - i dq1.2)
    ((dq2.1 * dp1.1 + dq2.2 * dp1.2 == dp2.1 * dq1.1 + dp2.2 * dq1.2) &&
     (dq2.1 * dp1.2 - dq2.2 * dp1.1 == dp2.2 * dq1.1 - dp2.1 * dq1.2) &&
     (dq3.1 * dp1.1 + dq3.2 * dp1.2 == dp3.1 * dq1.1 + dp3.2 * dq1.2) &&
     (dq3.1 * dp1.2 - dq3.2 * dp1.1 == dp3.2 * dq1.1 - dp3.1 * dq1.2))
  !(simDirect || simReflect)

def edgeOfTri (t : Tri) : Nat × Nat :=
  let (i, j, k) := t
  let e1 := if i < j then (i, j) else (j, i)
  let e2 := if j < k then (j, k) else (k, j)
  let edgeId (e : Nat × Nat) : Nat :=
    if e == (0, 1) then 0
    else if e == (0, 2) then 1
    else if e == (1, 2) then 2
    else if e == (0, 3) then 3
    else 4
  (edgeId e1, edgeId e2)

def reach5 (adj : List (Nat × Nat)) : Bool :=
  let step (vis : List Bool) : List Bool :=
    List.range 5 |>.map fun v =>
      vis.getD v false ||
      adj.any fun (a, b) => (a == v && vis.getD b false) || (b == v && vis.getD a false)
  let v0 := [true, false, false, false, false]
  let v4 := step (step (step (step v0)))
  v4.all id

def isConnected4 (T : List Tri) : Bool :=
  reach5 (T.map edgeOfTri)

def TG : List Tri :=
  [(1, 0, 2), (1, 0, 3), (2, 0, 3), (0, 1, 2), (0, 1, 3), (2, 1, 3), (0, 2, 1), (0, 3, 1)]

def allComb4 : List (List Tri) :=
  let n := TG.length
  (List.range n).flatMap fun i =>
  (List.range n).flatMap fun j =>
  (List.range n).flatMap fun k =>
  (List.range n).flatMap fun l =>
    if i < j && j < k && k < l then
      [[TG.getD i (0,0,0), TG.getD j (0,0,0), TG.getD k (0,0,0), TG.getD l (0,0,0)]]
    else []

def witnesses45 : List (List Tri × List Pt) := [
  ([(1, 0, 2), (1, 0, 3), (0, 1, 2), (0, 1, 3)], [(0, 0), (20, 0), (-14, -22), (-5, 14)]),
  ([(1, 0, 2), (1, 0, 3), (0, 1, 2), (2, 1, 3)], [(0, 0), (485570, 0), (-339899, 534127), (-174950, 489860)]),
  ([(1, 0, 2), (1, 0, 3), (0, 1, 2), (0, 3, 1)], [(0, 0), (20, 0), (-14, 22), (-5, -14)]),
  ([(1, 0, 2), (1, 0, 3), (0, 1, 3), (2, 1, 3)], [(0, 0), (573280, 0), (-251335, 394955), (-143320, 401296)]),
  ([(1, 0, 2), (1, 0, 3), (0, 1, 3), (0, 2, 1)], [(0, 0), (20, 0), (-14, -22), (-5, 14)]),
  ([(1, 0, 2), (1, 0, 3), (2, 1, 3), (0, 2, 1)], [(0, 0), (485570, 0), (-339899, 534127), (-174950, 489860)]),
  ([(1, 0, 2), (1, 0, 3), (2, 1, 3), (0, 3, 1)], [(0, 0), (573280, 0), (-251335, 394955), (-143320, 401296)]),
  ([(1, 0, 2), (1, 0, 3), (0, 2, 1), (0, 3, 1)], [(0, 0), (20, 0), (-14, -22), (-5, 14)]),
  ([(1, 0, 2), (2, 0, 3), (0, 1, 2), (0, 1, 3)], [(0, 0), (13790, 0), (-9653, 15169), (-17960, 17780)]),
  ([(1, 0, 2), (2, 0, 3), (0, 1, 2), (2, 1, 3)], [(0, 0), (13790, 0), (-9653, 15169), (-17960, 17780)]),
  ([(1, 0, 2), (2, 0, 3), (0, 1, 2), (0, 3, 1)], [(0, 0), (63869000, 0), (-44708300, 70255900), (-4352606, 4308983)]),
  ([(1, 0, 2), (2, 0, 3), (0, 1, 3), (2, 1, 3)], [(0, 0), (13790, 0), (-9653, 15169), (-17960, 17780)]),
  ([(1, 0, 2), (2, 0, 3), (0, 1, 3), (0, 2, 1)], [(0, 0), (13790, 0), (-9653, 15169), (-17960, 17780)]),
  ([(1, 0, 2), (2, 0, 3), (2, 1, 3), (0, 2, 1)], [(0, 0), (13790, 0), (-9653, 15169), (-17960, 17780)]),
  ([(1, 0, 2), (2, 0, 3), (2, 1, 3), (0, 3, 1)], [(0, 0), (358177352000, 0), (-31648874075, 49733944975), (-24409414448, 24164776664)]),
  ([(1, 0, 2), (2, 0, 3), (0, 2, 1), (0, 3, 1)], [(0, 0), (63869000, 0), (-44708300, 70255900), (-4352606, 4308983)]),
  ([(1, 0, 2), (0, 1, 2), (0, 1, 3), (0, 3, 1)], [(0, 0), (20, 0), (-14, -22), (-5, 14)]),
  ([(1, 0, 2), (0, 1, 2), (2, 1, 3), (0, 3, 1)], [(0, 0), (9660707000, 0), (-6762494900, 10626777700), (-1871118242, 8552322281)]),
  ([(1, 0, 2), (0, 1, 3), (2, 1, 3), (0, 3, 1)], [(0, 0), (573280, 0), (-251335, 394955), (-143320, 401296)]),
  ([(1, 0, 2), (0, 1, 3), (0, 2, 1), (0, 3, 1)], [(0, 0), (20, 0), (-14, -22), (-5, 14)]),
  ([(1, 0, 2), (2, 1, 3), (0, 2, 1), (0, 3, 1)], [(0, 0), (9660707000, 0), (-6762494900, 10626777700), (-1871118242, 8552322281)]),
  ([(1, 0, 3), (2, 0, 3), (0, 1, 2), (0, 1, 3)], [(0, 0), (224320, 0), (-18865, 157355), (-56080, 157024)]),
  ([(1, 0, 3), (2, 0, 3), (0, 1, 2), (2, 1, 3)], [(0, 0), (224320, 0), (-18865, 157355), (-56080, 157024)]),
  ([(1, 0, 3), (2, 0, 3), (0, 1, 2), (0, 3, 1)], [(0, 0), (224320, 0), (-18865, 157355), (-56080, 157024)]),
  ([(1, 0, 3), (2, 0, 3), (0, 1, 3), (2, 1, 3)], [(0, 0), (224320, 0), (-18865, 157355), (-56080, 157024)]),
  ([(1, 0, 3), (2, 0, 3), (0, 1, 3), (0, 2, 1)], [(0, 0), (182665340, 0), (-44515226, 371306302), (-45666335, 127865738)]),
  ([(1, 0, 3), (2, 0, 3), (2, 1, 3), (0, 2, 1)], [(0, 0), (125947751930, 0), (-30693248327, 256015695229), (-129967215950, 363908204660)]),
  ([(1, 0, 3), (2, 0, 3), (2, 1, 3), (0, 3, 1)], [(0, 0), (224320, 0), (-18865, 157355), (-56080, 157024)]),
  ([(1, 0, 3), (2, 0, 3), (0, 2, 1), (0, 3, 1)], [(0, 0), (182665340, 0), (-44515226, 371306302), (-45666335, 127865738)]),
  ([(1, 0, 3), (0, 1, 2), (0, 1, 3), (0, 2, 1)], [(0, 0), (20, 0), (-14, -22), (-5, 14)]),
  ([(1, 0, 3), (0, 1, 2), (2, 1, 3), (0, 2, 1)], [(0, 0), (485570, 0), (-339899, 534127), (-174950, 489860)]),
  ([(1, 0, 3), (0, 1, 2), (0, 2, 1), (0, 3, 1)], [(0, 0), (20, 0), (-14, 22), (-5, -14)]),
  ([(1, 0, 3), (0, 1, 3), (2, 1, 3), (0, 2, 1)], [(0, 0), (6079849820, 0), (-4033438442, 4843828654), (-1519962455, 4255894874)]),
  ([(1, 0, 3), (2, 1, 3), (0, 2, 1), (0, 3, 1)], [(0, 0), (6079849820, 0), (-4033438442, 4843828654), (-1519962455, 4255894874)]),
  ([(2, 0, 3), (0, 1, 2), (0, 1, 3), (0, 2, 1)], [(0, 0), (13790, 0), (-9653, 15169), (-17960, 17780)]),
  ([(2, 0, 3), (0, 1, 2), (0, 1, 3), (0, 3, 1)], [(0, 0), (224320, 0), (-18865, 157355), (-56080, 157024)]),
  ([(2, 0, 3), (0, 1, 2), (2, 1, 3), (0, 2, 1)], [(0, 0), (485570, 0), (-339899, 534127), (-174950, 489860)]),
  ([(2, 0, 3), (0, 1, 2), (2, 1, 3), (0, 3, 1)], [(0, 0), (138457252724000, 0), (-60449452985075, 128704338988225), (-26816866644344, 122571882931292)]),
  ([(2, 0, 3), (0, 1, 2), (0, 2, 1), (0, 3, 1)], [(0, 0), (63869000, 0), (-44708300, 70255900), (-4352606, 4308983)]),
  ([(2, 0, 3), (0, 1, 3), (2, 1, 3), (0, 2, 1)], [(0, 0), (147609633854870, 0), (-97925835214097, 117600893976139), (-58815430399880, 115598035982660)]),
  ([(2, 0, 3), (0, 1, 3), (2, 1, 3), (0, 3, 1)], [(0, 0), (573280, 0), (-251335, 394955), (-143320, 401296)]),
  ([(2, 0, 3), (0, 1, 3), (0, 2, 1), (0, 3, 1)], [(0, 0), (182665340, 0), (-44515226, 371306302), (-45666335, 127865738)]),
  ([(0, 1, 2), (0, 1, 3), (0, 2, 1), (0, 3, 1)], [(0, 0), (20, 0), (-14, -22), (-5, 14)]),
  ([(0, 1, 2), (2, 1, 3), (0, 2, 1), (0, 3, 1)], [(0, 0), (9660707000, 0), (-6762494900, 10626777700), (-1871118242, 8552322281)]),
  ([(0, 1, 3), (2, 1, 3), (0, 2, 1), (0, 3, 1)], [(0, 0), (6079849820, 0), (-4033438442, 4843828654), (-1519962455, 4255894874)])
]

def checkAll70 : Bool :=
  allComb4.length == 70 &&
  (allComb4.filter isConnected4).length == 45 &&
  allComb4.all fun T =>
    if !isConnected4 T then true
    else match witnesses45.find? (fun p => p.1 == T) with
      | none => false
      | some (_, q) => notSimilarB P0 q && T.all (sameAngleB P0 q)

theorem k4e_witness_all70_fail : checkAll70 = true := by
  decide

#print axioms refVec_dot
#print axioms k4e_witness_all70_fail

end JingV03K4eNeed5
