import Mathlib.Algebra.Group.Basic

namespace RoundInversion

variable {W : Type} [AddGroup W]

def step (f : W → W) (x : W × W) : W × W :=
  (x.2, x.1 + f x.2)

def undo (f : W → W) (x : W × W) : W × W :=
  (x.2 - f x.1, x.1)

theorem undo_step (f : W → W) (x : W × W) : undo f (step f x) = x := by
  simp [step, undo]

theorem step_undo (f : W → W) (x : W × W) : step f (undo f x) = x := by
  simp [step, undo]

#print axioms undo_step
#print axioms step_undo

end RoundInversion
