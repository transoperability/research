/-
K₂(10,1) ≥ 108 — final Lean statement.
Everything except two named hypotheses is proved in Lean:
  * `LitA93`            : A(9,3) ≤ 40 (Best 1980), stated in F₂⁹;
  * `CellsExcludedStmt` : the 154 cells are excluded (integer certificates, outside Lean).
-/
import Warp.K10.Main
import Warp.K10.GlobalCut

namespace Warp.K10

theorem statement108_final (hA : LitA93) (hX : CellsExcludedStmt) : Statement108 :=
  statement108 hA globalCut hX

end Warp.K10

#print axioms Warp.K10.statement108_final
#print axioms Warp.K10.globalCut
#print axioms Warp.K10.halfReduction
