import Std.Tactic

def update (f : Int → Int) (s : Int × Int) : Int × Int :=
  (s.1, s.2 + f s.1)

def undo (f : Int → Int) (s : Int × Int) : Int × Int :=
  (s.1, s.2 - f s.1)

theorem undo_after_update (f : Int → Int) (s : Int × Int) :
    undo f (update f s) = s := by
  rcases s with ⟨a, b⟩
  simp [update, undo]

theorem update_after_undo (f : Int → Int) (s : Int × Int) :
    update f (undo f s) = s := by
  rcases s with ⟨a, b⟩
  simp [update, undo]

def addFirstToSecond (f : Int → Int) (s : Int × Int × Int) :
    Int × Int × Int := (s.1, s.2.1 + f s.1, s.2.2)

def addFirstToThird (g : Int → Int) (s : Int × Int × Int) :
    Int × Int × Int := (s.1, s.2.1, s.2.2 + g s.1)

theorem common_source_commutes (f g : Int → Int) (s : Int × Int × Int) :
    addFirstToThird g (addFirstToSecond f s) =
      addFirstToSecond f (addFirstToThird g s) := by
  rfl

#print axioms undo_after_update
#print axioms update_after_undo
#print axioms common_source_commutes
