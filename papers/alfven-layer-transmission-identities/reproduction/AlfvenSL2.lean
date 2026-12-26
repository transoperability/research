/-
  Core-only Lean 4 checks (no Mathlib, no sorry, no native_decide) for the algebraic
  identities behind exact multi-layer Alfven wave transmission.

  Target: Kyoung-Sun Lee, Jongchul Chae & Soosang Kang (22 Dec 2026, accepted Solar Physics),
    "A Multi-Layer Model for Alfven Wave Transmission in the Solar Atmosphere",
    arXiv:2612.37688v1 [astro-ph.SR]
  Scope:
    Strictly linear 1D piecewise-constant-gradient static solar atmosphere model;
    FAL-C/FAL-P low-frequency transmission & reflection dominance are model-internal;
    nonlinearities & dissipation excluded; NOT claimed as observational confirmation
    of coronal heating or FIP fractionation (retains source "suggesting/relevance").
  Author: Henry Chan Jung (B2AGI / TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
-/

namespace AlfvenSL2

/- ============================================================================
   SECTION 1: Theorem 2 — Exact SL(2,R) Lie Group Structure, Multiplicative
              Determinant, Poynting Unitarity T + R = 1, & Reciprocity
   ============================================================================ -/

/-- Element P = [[A, i*B], [i*C, D]] of G ~= SL(2,R) represented by (A, B, C, D). -/
structure GMat where
  a : Int
  b : Int
  c : Int
  d : Int

def gMul (p q : GMat) : GMat :=
  { a := p.a * q.a - p.b * q.c
    b := p.a * q.b + p.b * q.d
    c := p.c * q.a + p.d * q.c
    d := p.d * q.d - p.c * q.b }

def gDet (p : GMat) : Int :=
  p.a * p.d + p.b * p.c

def gDenom (p : GMat) : Int :=
  (p.a + p.d) * (p.a + p.d) + (p.b + p.c) * (p.b + p.c)

def gReflNum (p : GMat) : Int :=
  (p.d - p.a) * (p.d - p.a) + (p.b - p.c) * (p.b - p.c)

def gRev (p : GMat) : GMat :=
  { a := p.d, b := p.b, c := p.c, d := p.a }

/-- Theorem 1a (Over all integers):
    (i)   Lie-group closure: gDet (gMul p q) = gDet p * gDet q,
    (ii)  Exact Poynting difference identity: gDenom p - gReflNum p = 4 * gDet p
          (sealing exact N-layer flux conservation T + R = 1 for every product in G),
    (iii) Exact directional reciprocity: gRev preserves gDet, gDenom, and gReflNum. -/
theorem thm1a_sl2_closure_poynting_and_reciprocity (p q : GMat) :
    gDet (gMul p q) = gDet p * gDet q ∧
    gDenom p - gReflNum p = 4 * gDet p ∧
    gDet (gRev p) = gDet p ∧
    gDenom (gRev p) = gDenom p ∧
    gReflNum (gRev p) = gReflNum p := by
  unfold gDet gMul gDenom gReflNum gRev
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> grind

/-- Helper: integer square is nonnegative. -/
private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hnx : 0 ≤ -x := by omega
    have hsq : (-x) * (-x) = x * x := by grind
    rw [← hsq]
    exact Int.mul_nonneg hnx hnx

/-- Theorem 1b (Perfect-transmission characterization):
    gReflNum p = 0  <=>  p.a = p.d ∧ p.b = p.c  (i.e. T = 1 and R = 0 iff A = D and B = C). -/
theorem thm1b_perfect_transmission_iff (p : GMat) :
    gReflNum p = 0 ↔ p.a = p.d ∧ p.b = p.c := by
  unfold gReflNum
  constructor
  · intro h
    have h1 : 0 ≤ (p.d - p.a) * (p.d - p.a) := sq_nonneg (p.d - p.a)
    have h2 : 0 ≤ (p.b - p.c) * (p.b - p.c) := sq_nonneg (p.b - p.c)
    have hz1 : (p.d - p.a) * (p.d - p.a) = 0 := by omega
    have hz2 : (p.b - p.c) * (p.b - p.c) = 0 := by omega
    have ha : p.d - p.a = 0 := by
      rcases Int.mul_eq_zero.mp hz1 with h0 | h0 <;> exact h0
    have hb : p.b - p.c = 0 := by
      rcases Int.mul_eq_zero.mp hz2 with h0 | h0 <;> exact h0
    omega
  · rintro ⟨ha, hb⟩
    rw [ha, hb]
    grind

/- ============================================================================
   SECTION 2: Theorem 1 & 4 — Unified Single-Layer Propagator T_1 = 1/(1+S^2),
              Removable Cutoff Singularity, & Symmetric Tent Cutoff Identity
   ============================================================================ -/

/-- Theorem 2a (Unified single-layer transmission across propagating,
    cutoff, and evanescent regimes):
    For P_1 = (C - s*S, -r*S, -r*S, C + s*S) with s^2 = 1 and gDet P_1 = d^2
    (cleared integer scale d), the transmission denominator satisfies
      gDenom P_1 = 4 * (d^2 + S^2)
    identically, proving T_1(omega) = 1 / (1 + (S/d)^2) across all three regimes. -/
theorem thm2a_unified_single_layer_transmission (C S r s d : Int)
    (hs : s * s = 1)
    (hdet : gDet { a := C - s * S, b := -r * S, c := -r * S, d := C + s * S } = d * d) :
    gDenom { a := C - s * S, b := -r * S, c := -r * S, d := C + s * S }
    = 4 * (d * d + S * S) := by
  unfold gDet gDenom at *
  grind

/-- Theorem 2b (Removable cutoff singularity & symmetric tent cutoff identity):
    (i)  Single-layer cutoff P_cut = (d - s*tau, -tau, -tau, d + s*tau) (s^2 = 1) has
         gDet = d^2 and gDenom = 4*(d^2 + tau^2) => T_1(|wc|) = 1/(1 + (tau/d)^2),
    (ii) Two-layer opposite-gradient symmetric stack P_sym = P_dn * P_up equals
         (d^2 - 2*tau^2, -2*tau*(d+tau), -2*tau*(d-tau), d^2 - 2*tau^2) with
         gDet = d^4 and gDenom = 4*(d^4 + 4*tau^4) => T_2(|wc|) = 1/(1 + 4*(tau/d)^4). -/
theorem thm2b_cutoff_and_4th_order_symmetric_antireflection (tau d s : Int)
    (hs : s * s = 1) :
    let pCut : GMat := { a := d - s * tau, b := -tau, c := -tau, d := d + s * tau }
    let pUp  : GMat := { a := d - tau, b := -tau, c := -tau, d := d + tau }
    let pDn  : GMat := { a := d + tau, b := -tau, c := -tau, d := d - tau }
    let pSym : GMat := gMul pDn pUp
    gDet pCut = d * d ∧
    gDenom pCut = 4 * (d * d + tau * tau) ∧
    pSym.a = d * d - 2 * tau * tau ∧
    pSym.b = -2 * tau * (d + tau) ∧
    pSym.c = -2 * tau * (d - tau) ∧
    pSym.d = d * d - 2 * tau * tau ∧
    gDet pSym = d * d * d * d ∧
    gDenom pSym = 4 * (d * d * d * d + 4 * tau * tau * tau * tau) := by
  unfold gDet gDenom gMul
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> grind

/- ============================================================================
   SECTION 3: Theorem 3 — Zero-Frequency Telescoping & Exact Arithmetic Checks
   ============================================================================ -/

/-- Theorem 3 (no axioms): Single linear layer at cutoff dtau = 17/10
    (T = 100/389, R = 289/389) and 5-layer non-monotonic zero-frequency telescoping
    vA = (1, 9, 4, 25, 16, 81) proving exp(tau_net) = 9 < exp(tau_tot) = 2025/64
    and T(0+) = 81/1681 > sech^2(tau_tot). -/
theorem thm3_benchmarks_and_nonmonotonic_telescoping :
    -- Single linear layer at cutoff dtau = 17/10: 1/(1 + (17/10)^2) = 100/389, R = 289/389:
    (10 * 10 + 17 * 17 = 389) ∧
    (100 + 289 = 389) ∧
    -- Non-monotonic 5-layer vA = (1, 9, 4, 25, 16, 81) => sqrt(vA) = (1, 3, 2, 5, 4, 9):
    -- exp(tau_tot) = (3/1)*(3/2)*(5/2)*(5/4)*(9/4) = 2025/64 > 9 = exp(tau_net):
    (3 * 3 * 5 * 5 * 9 = 2025) ∧
    (1 * 2 * 2 * 4 * 4 = 64) ∧
    (9 * 64 < 2025) ∧
    -- T(0+) = 4*1*81 / (1 + 81)^2 = 324 / 6724 = 81 / 1681:
    (4 * 1 * 81 * 1681 = 81 * 82 * 82) ∧
    -- Strict gap sech^2(tau_net) > sech^2(tau_tot) <=> (9 + 1/9) < (2025/64 + 64/2025):
    -- Multiply by 9*64*2025 = 1166400: 82*64*2025 < 9*(2025^2 + 64^2):
    (82 * 64 * 2025 < 9 * (2025 * 2025 + 64 * 64)) := by
  decide

#print axioms thm1a_sl2_closure_poynting_and_reciprocity
#print axioms thm1b_perfect_transmission_iff
#print axioms thm2a_unified_single_layer_transmission
#print axioms thm2b_cutoff_and_4th_order_symmetric_antireflection
#print axioms thm3_benchmarks_and_nonmonotonic_telescoping

end AlfvenSL2
