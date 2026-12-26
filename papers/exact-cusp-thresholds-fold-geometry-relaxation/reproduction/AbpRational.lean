-- Rational forms: beta = 1/2 reciprocal-root duality, and the link between the steady-state cubic and Phi.
theorem ratDual (a x y : Rat) (hxy : x * y = 1) (hsum : x + y = a * a + 2) :
    x * x + y * y = a*a*a*a + 4*a*a + 2 := by grind
theorem discCubic (h a : Rat) : -- s^3 - (h+a/h)s^2 + s - h, times h
    let b := -(h*h + a); let c := h; let d := -(h*h); let u := h*h
    b*b*c*c - 4*h*c*c*c - 4*b*b*b*d - 27*h*h*d*d + 18*h*b*c*d
      = -(h*h)*(4*a*a*a + (12*u-1)*a*a + 4*u*(3*u-5)*a + 4*u*(u+1)*(u+1)) := by grind

#print axioms ratDual
#print axioms discCubic
