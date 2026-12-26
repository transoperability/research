/-
  VANGUARD 2.0 G15: Direct-Product Lifting of Discrete Convexity Separation Witnesses
  Author: B2AGI · 2026-12-05
  Zero Mathlib dependencies, Init-only Lean 4, zero sorryAx, zero native_decide.

  Proves for arbitrary types `X, Y`:
    1) Extension Preservation (`separable_uj_preserved`):
       If `f : X -> Int` and `h : Y -> Int` satisfy an extension inequality
       `f m1 + f m2 <= f x1 + f x2` (represented cleanly on finite values), then their
       separable tensor sum `F (x, y) = f x + h y` satisfies the exact product inequality
       `F (m1, n1) + F (m2, n2) <= F (x1, y1) + F (x2, y2)`.
    2) Separation Preservation (`global_dconvex_projects_to_factor`):
       If `F (x, y) = f x + h y` satisfies reflected submodularity on `X × Y` with respect
       to a product meet/join `(meetX, joinX) × (meetY, joinY)` at a witness point `y0`
       where `h y0 = c` (idempotent on `y0`: `meetY y0 y0 = y0`, `joinY y0 y0 = y0`),
       then `f` itself satisfies reflected submodularity on `X`!
       Contrapositively, any non-D-convex witness `f` lifts to a non-D-convex witness
       `F (x, y) = f x + h y` on `X × Y` along any fixed face where the two second-factor operations fix `y0`.
-/

namespace G15DiscreteConvexLifting

/-- Separable tensor sum of two integer-valued functions on `X` and `Y`. -/
def tensorSum {X Y : Type} (f : X → Int) (h : Y → Int) : X × Y → Int :=
  fun p => f p.1 + h p.2

/-- Theorem 1 (Extension Preservation under Separable Direct Product):
    If `f` satisfies a 4-point midpoint inequality `f m1 + f m2 <= f x1 + f x2` and
    `h` satisfies `h n1 + h n2 <= h y1 + h y2`, then `F = f ⊕ h` satisfies the
    product midpoint inequality on `X × Y`. -/
theorem separable_uj_preserved {X Y : Type} (f : X → Int) (h : Y → Int)
    (x1 x2 m1 m2 : X) (y1 y2 n1 n2 : Y)
    (hf : f m1 + f m2 ≤ f x1 + f x2)
    (hh : h n1 + h n2 ≤ h y1 + h y2) :
    tensorSum f h (m1, n1) + tensorSum f h (m2, n2) ≤
      tensorSum f h (x1, y1) + tensorSum f h (x2, y2) := by
  simp only [tensorSum]
  omega

/-- Theorem 2 (Face-Restriction Contrapositive for Global D-Convexity):
    If `F = tensorSum f h` satisfies reflected submodularity on `X × Y` at `(x1, y0)`
    and `(x2, y0)` (for any fixed `y0 : Y` with `meetY y0 y0 = y0` and `joinY y0 y0 = y0`),
    then `f` satisfies reflected submodularity at `x1, x2`.
    Hence, if `f` violates global D-convexity, `tensorSum f h` violates global D-convexity
    along any face with the stated second-factor identities. -/
theorem global_dconvex_projects_to_factor {X Y : Type} (f : X → Int) (h : Y → Int)
    (meetX joinX : X → X → X) (meetY joinY : Y → Y → Y)
    (x1 x2 : X) (y0 : Y)
    (hmY : meetY y0 y0 = y0) (hjY : joinY y0 y0 = y0)
    (hF : tensorSum f h (meetX x1 x2, meetY y0 y0) +
          tensorSum f h (joinX x1 x2, joinY y0 y0) ≤
          tensorSum f h (x1, y0) + tensorSum f h (x2, y0)) :
    f (meetX x1 x2) + f (joinX x1 x2) ≤ f x1 + f x2 := by
  simp only [tensorSum] at hF
  rw [hmY, hjY] at hF
  omega

/-- Corollary 3 (Zero-Padding Lifting):
    For `h = 0`, a strict violation lifts along a fixed face. -/
theorem zero_padding_preserves_separation {X Y : Type} (f : X → Int)
    (meetX joinX : X → X → X) (meetY joinY : Y → Y → Y)
    (x1 x2 : X) (y0 : Y)
    (hfail : f x1 + f x2 < f (meetX x1 x2) + f (joinX x1 x2)) :
    tensorSum f (fun _ => (0 : Int)) (x1, y0) + tensorSum f (fun _ => (0 : Int)) (x2, y0) <
      tensorSum f (fun _ => (0 : Int)) (meetX x1 x2, meetY y0 y0) +
      tensorSum f (fun _ => (0 : Int)) (joinX x1 x2, joinY y0 y0) := by
  simpa only [tensorSum, Int.add_zero] using hfail

#print axioms separable_uj_preserved
#print axioms global_dconvex_projects_to_factor
#print axioms zero_padding_preserves_separation

end G15DiscreteConvexLifting
