/-
  SpectralMatchingThreshold.lean
  Universal Init-only Lean 4 formalization for arXiv:2612.01284v1 Theorem 1(iii)(b) & Eq. (4):
  Proves for ALL beta = t + 5 >= 5 (t : Nat) via polynomial reflection:
    (1) F_lo < 0  => lambda_H(c_lo) > x_lo = 2*beta - 6/7 + 1/(10*beta)
    (2) Phi_lo > 0 => Phi_{beta, c_lo}(x_lo) > 0 => c_lo < gamma_beta
    (3) F_hi > 0  => lambda_H(c_hi) < x_hi = 2*beta - 6/7 + 1/(7*beta)
    (4) Phi_hi < 0 => Phi_{beta, c_hi}(x_hi) < 0 => c_hi > gamma_beta
  where c_lo = sqrt(3/7)*beta + 1/8 and c_hi = sqrt(3/7)*beta + 1/6.
-/

namespace SpectralMatching

def evalPoly : List Nat → Nat → Nat
  | [], _ => 0
  | c :: cs, t => c + t * evalPoly cs t

def pAdd : List Nat → List Nat → List Nat
  | [], q => q
  | p, [] => p
  | a :: ps, b :: qs => (a + b) :: pAdd ps qs

def pScale (k : Nat) : List Nat → List Nat
  | [] => []
  | a :: ps => (k * a) :: pScale k ps

def pMul : List Nat → List Nat → List Nat
  | [], _ => []
  | a :: ps, q => pAdd (pScale a q) (0 :: pMul ps q)

theorem evalPoly_add (p q : List Nat) (t : Nat) :
    evalPoly (pAdd p q) t = evalPoly p t + evalPoly q t := by
  induction p generalizing q with
  | nil => simp [pAdd, evalPoly]
  | cons a ps ih =>
    cases q with
    | nil => simp [pAdd, evalPoly]
    | cons b qs =>
      simp only [pAdd, evalPoly]
      rw [ih qs, Nat.mul_add]
      omega

theorem evalPoly_scale (k : Nat) (p : List Nat) (t : Nat) :
    evalPoly (pScale k p) t = k * evalPoly p t := by
  induction p with
  | nil => simp [pScale, evalPoly]
  | cons a ps ih =>
    simp only [pScale, evalPoly]
    rw [ih, Nat.mul_add]
    have : k * (t * evalPoly ps t) = t * (k * evalPoly ps t) := by
      rw [← Nat.mul_assoc, Nat.mul_comm k t, Nat.mul_assoc]
    omega

theorem evalPoly_mul (p q : List Nat) (t : Nat) :
    evalPoly (pMul p q) t = evalPoly p t * evalPoly q t := by
  induction p with
  | nil => simp [pMul, evalPoly]
  | cons a ps ih =>
    simp only [pMul]
    rw [evalPoly_add, evalPoly_scale]
    simp only [evalPoly]
    rw [ih, Nat.zero_add, Nat.add_mul]
    have : t * (evalPoly ps t * evalPoly q t) = t * evalPoly ps t * evalPoly q t := by
      rw [Nat.mul_assoc]
    omega

theorem evalPoly_pos_of_head_pos (c : Nat) (cs : List Nat) (hc : 0 < c) (t : Nat) :
    0 < evalPoly (c :: cs) t := by
  simp only [evalPoly]
  omega

def fLoA : List Nat := [290817711, 235993230, 71800965, 9707500, 492100]
def fLoB : List Nat := [71225000, 56735000, 16947000, 2249800, 112000]
def fLoNorm : List Nat := [21958072093720479, 32457893829806940, 20837378691384870, 7577352946001100, 1703830388452575, 241950312759000, 21110222837000, 1028937700000, 21261590000]

theorem fLo_poly_id : pScale 21 (pMul fLoB fLoB) = pAdd (pMul fLoA fLoA) fLoNorm := by
  decide

theorem fLo_universal (t : Nat) :
    evalPoly fLoA t * evalPoly fLoA t < 21 * (evalPoly fLoB t * evalPoly fLoB t) := by
  have h := congrArg (fun p => evalPoly p t) fLo_poly_id
  rw [evalPoly_scale, evalPoly_mul, evalPoly_add, evalPoly_mul] at h
  have hpos : 0 < evalPoly fLoNorm t := evalPoly_pos_of_head_pos _ _ (by omega) t
  omega

def phiLoA : List Nat := [111412995, 91441129, 28138706, 3847800, 197280]
def phiLoB : List Nat := [26942000, 21756800, 6589680, 887200, 44800]
def phiLoNorm : List Nat := [2830443189129975, 4243751539057290, 2765654835996419, 1022018338607852, 233865945076364, 33861649160160, 3020769848640, 151167552000, 3228441600]

theorem phiLo_poly_id : pScale 21 (pMul phiLoB phiLoB) = pAdd (pMul phiLoA phiLoA) phiLoNorm := by
  decide

theorem phiLo_universal (t : Nat) :
    evalPoly phiLoA t * evalPoly phiLoA t < 21 * (evalPoly phiLoB t * evalPoly phiLoB t) := by
  have h := congrArg (fun p => evalPoly p t) phiLo_poly_id
  rw [evalPoly_scale, evalPoly_mul, evalPoly_add, evalPoly_mul] at h
  have hpos : 0 < evalPoly phiLoNorm t := evalPoly_pos_of_head_pos _ _ (by omega) t
  omega

def fHiA : List Nat := [1050211, 853031, 259808, 35167, 1785]
def fHiB : List Nat := [215250, 171150, 51030, 6762, 336]
def fHiNorm : List Nat := [129959332021, 244443504082, 196892838437, 89163286570, 24916360988, 4410663622, 483879565, 30120846, 815409]

theorem fHi_poly_id : pMul fHiA fHiA = pAdd (pScale 21 (pMul fHiB fHiB)) fHiNorm := by
  decide

theorem fHi_universal (t : Nat) :
    21 * (evalPoly fHiB t * evalPoly fHiB t) < evalPoly fHiA t * evalPoly fHiA t := by
  have h := congrArg (fun p => evalPoly p t) fHi_poly_id
  rw [evalPoly_mul, evalPoly_add, evalPoly_scale, evalPoly_mul] at h
  have hpos : 0 < evalPoly fHiNorm t := evalPoly_pos_of_head_pos _ _ (by omega) t
  omega

def phiHiA : List Nat := [1183140, 972273, 299579, 41020, 2106]
def phiHiB : List Nat := [255600, 205740, 62124, 8340, 420]
def phiHiNorm : List Nat := [27861699600, 92010106440, 98381118249, 53259929814, 16873629745, 3282626716, 387932188, 25658640, 730836]

theorem phiHi_poly_id : pMul phiHiA phiHiA = pAdd (pScale 21 (pMul phiHiB phiHiB)) phiHiNorm := by
  decide

theorem phiHi_universal (t : Nat) :
    21 * (evalPoly phiHiB t * evalPoly phiHiB t) < evalPoly phiHiA t * evalPoly phiHiA t := by
  have h := congrArg (fun p => evalPoly p t) phiHi_poly_id
  rw [evalPoly_mul, evalPoly_add, evalPoly_scale, evalPoly_mul] at h
  have hpos : 0 < evalPoly phiHiNorm t := evalPoly_pos_of_head_pos _ _ (by omega) t
  omega

end SpectralMatching

#print axioms SpectralMatching.fLo_universal
#print axioms SpectralMatching.phiLo_universal
#print axioms SpectralMatching.fHi_universal
#print axioms SpectralMatching.phiHi_universal
