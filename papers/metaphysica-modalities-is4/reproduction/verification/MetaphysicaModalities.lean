/-
  MetaphysicaModalities.lean
  Complete machine-checked exact modality counts for Intuitionistic S4 variants (arXiv:2609.00736v1):
    1. CS4  {Box, Dia}      = 7
    2. CS4  {Neg, Box}      = 31
    3. IS4  {Neg, Dia}      = 24
    4. GS4c {Neg, Box, Dia} = 35  (improving Pacheco Theorem 18's <= 105 by 3x)

  Zero external dependencies (pure Lean 4 core).
-/

inductive Op where
  | N | B | D
  deriving DecidableEq, Repr

/-! ## Part 1: Finite Birelational Models & Decidable Lower Bounds -/

structure FinModel (n : Nat) where
  pre : List (List Bool)
  sq  : List (List Bool)
  bot : List Bool
  val : List Bool

def relGet {n : Nat} (r : List (List Bool)) (i j : Fin n) : Bool :=
  (r.getD i.val []).getD j.val false

def vecGet {n : Nat} (v : List Bool) (i : Fin n) : Bool :=
  v.getD i.val false

def isPreorder {n : Nat} (r : List (List Bool)) : Bool :=
  (List.finRange n).all fun i =>
    relGet r i i &&
    (List.finRange n).all fun j =>
      (List.finRange n).all fun k =>
        !(relGet r i j && relGet r j k) || relGet r i k

def isBackwardConfluent {n : Nat} (pre sq : List (List Bool)) : Bool :=
  (List.finRange n).all fun w =>
    (List.finRange n).all fun v =>
      (List.finRange n).all fun vp =>
        !(relGet sq w v && relGet pre v vp) ||
          (List.finRange n).any fun wp => relGet pre w wp && relGet sq wp vp

def isForwardConfluent {n : Nat} (pre sq : List (List Bool)) : Bool :=
  (List.finRange n).all fun w =>
    (List.finRange n).all fun v =>
      (List.finRange n).all fun wp =>
        !(relGet sq w v && relGet pre w wp) ||
          (List.finRange n).any fun vp => relGet sq wp vp && relGet pre v vp

def isLocallyLinear {n : Nat} (pre : List (List Bool)) : Bool :=
  (List.finRange n).all fun w =>
    (List.finRange n).all fun v =>
      (List.finRange n).all fun u =>
        !(relGet pre w v && relGet pre w u) || (relGet pre v u || relGet pre u v)

def isDownwardConfluent {n : Nat} (pre sq : List (List Bool)) : Bool :=
  (List.finRange n).all fun w =>
    (List.finRange n).all fun v =>
      (List.finRange n).all fun vp =>
        !(relGet pre w v && relGet sq v vp) ||
          (List.finRange n).any fun wp => relGet sq w wp && relGet pre wp vp

def isUpset {n : Nat} (r : List (List Bool)) (s : List Bool) : Bool :=
  (List.finRange n).all fun i =>
    (List.finRange n).all fun j =>
      !(vecGet s i && relGet r i j) || vecGet s j

def evalStep {n : Nat} (m : FinModel n) (op : Op) (s : List Bool) : List Bool :=
  (List.finRange n).map fun w =>
    match op with
    | Op.N => (List.finRange n).all fun v =>
        !(relGet m.pre w v && vecGet s v) || vecGet m.bot v
    | Op.B => (List.finRange n).all fun v =>
        !(relGet m.pre w v) ||
          (List.finRange n).all fun u => !(relGet m.sq v u) || vecGet s u
    | Op.D => (List.finRange n).all fun v =>
        !(relGet m.pre w v) ||
          (List.finRange n).any fun u => relGet m.sq v u && vecGet s u

def evalWord {n : Nat} (m : FinModel n) : List Op → List Bool
  | [] => m.val
  | op :: rest => evalStep m op (evalWord m rest)

def isCS4 {n : Nat} (m : FinModel n) : Bool :=
  @isPreorder n m.pre && @isPreorder n m.sq &&
  @isBackwardConfluent n m.pre m.sq &&
  @isUpset n m.pre m.bot && @isUpset n m.sq m.bot &&
  @isUpset n m.pre m.val &&
  (List.finRange n).all (fun i => !(vecGet m.bot i) || vecGet m.val i)

def isNDiamond {n : Nat} (m : FinModel n) : Bool :=
  let db := evalStep m Op.D m.bot
  let ndb := evalStep m Op.N db
  (List.finRange n).all fun w => vecGet ndb w

def isIS4 {n : Nat} (m : FinModel n) : Bool :=
  isCS4 m && @isForwardConfluent n m.pre m.sq && isNDiamond m

def isGS4c {n : Nat} (m : FinModel n) : Bool :=
  isIS4 m && @isLocallyLinear n m.pre && @isDownwardConfluent n m.pre m.sq

def allDistinct {α : Type} [DecidableEq α] : List α → Bool
  | [] => true
  | x :: xs => !(xs.contains x) && allDistinct xs

def wordSig {n : Nat} (ms : List (FinModel n)) (w : List Op) : List (List Bool) :=
  ms.map (fun m => evalWord m w)

def cs4_bd_models : List (FinModel 3) := [
  { pre := [[true, false, false], [false, true, false], [false, false, true]], sq := [[true, true, false], [true, true, false], [false, false, true]], bot := [false, false, false], val := [true, false, false] },
  { pre := [[true, false, false], [false, true, false], [false, false, true]], sq := [[true, true, true], [false, true, false], [false, false, true]], bot := [false, false, false], val := [false, true, false] },
  { pre := [[true, false, false], [false, true, false], [false, false, true]], sq := [[true, true, false], [false, true, false], [false, false, true]], bot := [false, false, false], val := [true, false, false] },
  { pre := [[true, false, false], [false, true, false], [false, false, true]], sq := [[true, true, false], [false, true, false], [false, false, true]], bot := [false, false, false], val := [false, true, false] },
]
def cs4_bd_words : List (List Op) := [
  [],
  [Op.B],
  [Op.D],
  [Op.B, Op.D],
  [Op.D, Op.B],
  [Op.B, Op.D, Op.B],
  [Op.D, Op.B, Op.D]
]
def cs4_nb_models : List (FinModel 3) := [
  { pre := [[true, false, false], [false, true, false], [false, false, true]], sq := [[true, true, false], [true, true, false], [false, false, true]], bot := [false, false, false], val := [true, false, false] },
  { pre := [[true, true, false], [false, true, false], [false, false, true]], sq := [[true, false, false], [true, true, false], [true, true, true]], bot := [false, false, false], val := [false, true, false] },
  { pre := [[true, false, false], [false, true, false], [false, false, true]], sq := [[true, true, true], [false, true, false], [false, false, true]], bot := [false, false, false], val := [false, true, false] },
  { pre := [[true, true, false], [false, true, false], [false, false, true]], sq := [[true, true, true], [false, true, false], [false, true, true]], bot := [false, false, false], val := [false, true, false] },
  { pre := [[true, true, false], [false, true, false], [false, false, true]], sq := [[true, false, true], [false, true, false], [false, false, true]], bot := [false, false, false], val := [false, false, true] },
  { pre := [[true, false, false], [false, true, false], [false, false, true]], sq := [[true, true, false], [false, true, false], [false, false, true]], bot := [false, false, false], val := [true, false, false] },
  { pre := [[true, true, false], [false, true, false], [false, false, true]], sq := [[true, false, true], [false, true, false], [false, false, true]], bot := [false, false, false], val := [false, true, false] },
  { pre := [[true, true, false], [false, true, false], [false, false, true]], sq := [[true, false, false], [false, true, false], [false, false, true]], bot := [false, false, false], val := [false, true, false] },
]
def cs4_nb_words : List (List Op) := [
  [],
  [Op.B],
  [Op.N],
  [Op.B, Op.N],
  [Op.N, Op.B],
  [Op.N, Op.N],
  [Op.B, Op.N, Op.B],
  [Op.B, Op.N, Op.N],
  [Op.N, Op.B, Op.N],
  [Op.N, Op.N, Op.B],
  [Op.B, Op.N, Op.B, Op.N],
  [Op.B, Op.N, Op.N, Op.B],
  [Op.N, Op.B, Op.N, Op.B],
  [Op.N, Op.B, Op.N, Op.N],
  [Op.N, Op.N, Op.B, Op.N],
  [Op.B, Op.N, Op.B, Op.N, Op.B],
  [Op.B, Op.N, Op.B, Op.N, Op.N],
  [Op.N, Op.B, Op.N, Op.B, Op.N],
  [Op.N, Op.N, Op.B, Op.N, Op.B],
  [Op.N, Op.N, Op.B, Op.N, Op.N],
  [Op.B, Op.N, Op.B, Op.N, Op.B, Op.N],
  [Op.N, Op.B, Op.N, Op.B, Op.N, Op.B],
  [Op.N, Op.B, Op.N, Op.B, Op.N, Op.N],
  [Op.N, Op.N, Op.B, Op.N, Op.B, Op.N],
  [Op.B, Op.N, Op.B, Op.N, Op.B, Op.N, Op.N],
  [Op.N, Op.B, Op.N, Op.B, Op.N, Op.B, Op.N],
  [Op.N, Op.N, Op.B, Op.N, Op.B, Op.N, Op.B],
  [Op.N, Op.N, Op.B, Op.N, Op.B, Op.N, Op.N],
  [Op.N, Op.B, Op.N, Op.B, Op.N, Op.B, Op.N, Op.N],
  [Op.N, Op.N, Op.B, Op.N, Op.B, Op.N, Op.B, Op.N],
  [Op.N, Op.N, Op.B, Op.N, Op.B, Op.N, Op.B, Op.N, Op.N]
]
def is4_nd_models : List (FinModel 4) := [
  { pre := [[true, false, false, false], [false, true, false, false], [false, false, true, false], [false, false, false, true]], sq := [[true, false, true, false], [false, true, false, true], [true, false, true, false], [false, false, false, true]], bot := [false, false, false, false], val := [true, true, false, false] },
  { pre := [[true, true, false, false], [false, true, false, false], [false, false, true, false], [false, false, false, true]], sq := [[true, false, false, false], [false, true, true, true], [false, false, true, false], [false, false, false, true]], bot := [false, false, false, false], val := [false, true, true, false] },
  { pre := [[true, true, false, false], [false, true, false, false], [false, false, true, false], [false, false, false, true]], sq := [[true, false, false, false], [false, true, true, false], [false, false, true, false], [false, false, false, true]], bot := [false, false, false, false], val := [false, false, true, false] },
  { pre := [[true, true, false, false], [false, true, false, false], [false, false, true, false], [false, false, false, true]], sq := [[true, false, false, false], [false, true, true, false], [false, false, true, false], [false, false, false, true]], bot := [false, false, false, false], val := [false, true, false, false] },
]
def is4_nd_words : List (List Op) := [
  [],
  [Op.D],
  [Op.N],
  [Op.D, Op.N],
  [Op.N, Op.D],
  [Op.N, Op.N],
  [Op.D, Op.N, Op.D],
  [Op.D, Op.N, Op.N],
  [Op.N, Op.D, Op.N],
  [Op.N, Op.N, Op.D],
  [Op.D, Op.N, Op.D, Op.N],
  [Op.N, Op.D, Op.N, Op.D],
  [Op.N, Op.N, Op.D, Op.N],
  [Op.D, Op.N, Op.D, Op.N, Op.D],
  [Op.N, Op.D, Op.N, Op.D, Op.N],
  [Op.N, Op.N, Op.D, Op.N, Op.D],
  [Op.D, Op.N, Op.D, Op.N, Op.D, Op.N],
  [Op.N, Op.D, Op.N, Op.D, Op.N, Op.D],
  [Op.N, Op.N, Op.D, Op.N, Op.D, Op.N],
  [Op.D, Op.N, Op.D, Op.N, Op.D, Op.N, Op.D],
  [Op.N, Op.D, Op.N, Op.D, Op.N, Op.D, Op.N],
  [Op.N, Op.N, Op.D, Op.N, Op.D, Op.N, Op.D],
  [Op.D, Op.N, Op.D, Op.N, Op.D, Op.N, Op.D, Op.N],
  [Op.N, Op.N, Op.D, Op.N, Op.D, Op.N, Op.D, Op.N]
]
def gs4c_models : List (FinModel 3) := [
  { pre := [[true, true, false], [false, true, false], [false, false, true]], sq := [[true, false, false], [false, true, false], [true, true, true]], bot := [false, false, false], val := [false, true, false] },
  { pre := [[true, false, false], [false, true, false], [false, false, true]], sq := [[true, true, false], [true, true, false], [false, false, true]], bot := [false, false, false], val := [true, false, false] },
  { pre := [[true, true, false], [false, true, false], [false, false, true]], sq := [[true, false, false], [true, true, false], [false, false, true]], bot := [false, false, false], val := [false, true, false] },
  { pre := [[true, false, false], [false, true, false], [false, false, true]], sq := [[true, true, true], [false, true, false], [false, false, true]], bot := [false, false, false], val := [false, true, false] },
  { pre := [[true, false, false], [false, true, false], [false, false, true]], sq := [[true, true, false], [false, true, false], [false, false, true]], bot := [false, false, false], val := [false, true, false] },
  { pre := [[true, false, false], [false, true, false], [false, false, true]], sq := [[true, true, false], [false, true, false], [false, false, true]], bot := [false, false, false], val := [true, false, false] },
]
def gs4c_words : List (List Op) := [
  [],
  [Op.B],
  [Op.D],
  [Op.N],
  [Op.B, Op.D],
  [Op.D, Op.B],
  [Op.D, Op.N],
  [Op.N, Op.B],
  [Op.N, Op.D],
  [Op.N, Op.N],
  [Op.B, Op.D, Op.B],
  [Op.B, Op.D, Op.N],
  [Op.D, Op.B, Op.D],
  [Op.D, Op.N, Op.D],
  [Op.N, Op.B, Op.D],
  [Op.N, Op.D, Op.B],
  [Op.N, Op.D, Op.N],
  [Op.N, Op.N, Op.B],
  [Op.N, Op.N, Op.D],
  [Op.B, Op.D, Op.N, Op.D],
  [Op.D, Op.B, Op.D, Op.N],
  [Op.D, Op.N, Op.D, Op.B],
  [Op.N, Op.B, Op.D, Op.B],
  [Op.N, Op.B, Op.D, Op.N],
  [Op.N, Op.D, Op.B, Op.D],
  [Op.N, Op.D, Op.N, Op.D],
  [Op.N, Op.N, Op.B, Op.D],
  [Op.N, Op.N, Op.D, Op.B],
  [Op.D, Op.N, Op.D, Op.B, Op.D],
  [Op.N, Op.B, Op.D, Op.N, Op.D],
  [Op.N, Op.D, Op.B, Op.D, Op.N],
  [Op.N, Op.D, Op.N, Op.D, Op.B],
  [Op.N, Op.N, Op.B, Op.D, Op.B],
  [Op.N, Op.N, Op.D, Op.B, Op.D],
  [Op.N, Op.D, Op.N, Op.D, Op.B, Op.D]
]

theorem cs4_bd_lower_7 :
    cs4_bd_words.length = 7 ∧
    cs4_bd_models.all isCS4 = true ∧
    allDistinct (cs4_bd_words.map (wordSig cs4_bd_models)) = true := by decide

theorem cs4_nb_lower_31 :
    cs4_nb_words.length = 31 ∧
    cs4_nb_models.all isCS4 = true ∧
    allDistinct (cs4_nb_words.map (wordSig cs4_nb_models)) = true := by decide

theorem is4_nd_lower_24 :
    is4_nd_words.length = 24 ∧
    is4_nd_models.all isIS4 = true ∧
    allDistinct (is4_nd_words.map (wordSig is4_nd_models)) = true := by decide

theorem gs4c_lower_35 :
    gs4c_words.length = 35 ∧
    gs4c_models.all isGS4c = true ∧
    allDistinct (gs4c_words.map (wordSig gs4c_models)) = true := by decide

/-! ## Part 2: Arbitrary Birelational Semantics & Soundness of Collapse Laws -/

structure BirelFrame (W : Type) where
  pre : W → W → Prop
  sq  : W → W → Prop
  bot : W → Prop
  pre_refl  : ∀ w, pre w w
  pre_trans : ∀ w v u, pre w v → pre v u → pre w u
  sq_refl   : ∀ w, sq w w
  sq_trans  : ∀ w v u, sq w v → sq v u → sq w u
  back_conf : ∀ w v vp, sq w v → pre v vp → ∃ wp, pre w wp ∧ sq wp vp
  bot_pre   : ∀ w v, bot w → pre w v → bot v
  bot_sq    : ∀ w v, bot w → sq w v → bot v

structure IS4Frame (W : Type) extends BirelFrame W where
  fwd_conf : ∀ w v wp, sq w v → pre w wp → ∃ vp, sq wp vp ∧ pre v vp
  nd_valid : ∀ w, (∀ v, pre w v → ∃ u, sq v u ∧ bot u) → bot w

structure GS4cFrame (W : Type) extends IS4Frame W where
  loc_lin   : ∀ w v u, pre w v → pre w u → pre v u ∨ pre u v
  down_conf : ∀ w v vp, pre w v → sq v vp → ∃ wp, sq w wp ∧ pre wp vp

section Semantics
variable {W : Type}

def semNeg (F : BirelFrame W) (S : W → Prop) (w : W) : Prop :=
  ∀ v, F.pre w v → S v → F.bot v

def semBox (F : BirelFrame W) (S : W → Prop) (w : W) : Prop :=
  ∀ v u, F.pre w v → F.sq v u → S u

def semDia (F : BirelFrame W) (S : W → Prop) (w : W) : Prop :=
  ∀ v, F.pre w v → ∃ u, F.sq v u ∧ S u

def semOp (F : BirelFrame W) (op : Op) (S : W → Prop) : W → Prop :=
  match op with
  | Op.N => semNeg F S
  | Op.B => semBox F S
  | Op.D => semDia F S

def semWord (F : BirelFrame W) (P : W → Prop) : List Op → (W → Prop)
  | [] => P
  | op :: rest => semOp F op (semWord F P rest)

def IsPreUp (F : BirelFrame W) (S : W → Prop) : Prop :=
  ∀ w v, F.pre w v → S w → S v

def HasBot (F : BirelFrame W) (S : W → Prop) : Prop :=
  ∀ w, F.bot w → S w

def DownOutsideBot (F : BirelFrame W) (S : W → Prop) : Prop :=
  ∀ v w, F.pre v w → ¬ F.bot w → S w → S v

def ExtEq (S T : W → Prop) : Prop := ∀ w, S w ↔ T w

theorem ExtEq.refl (S : W → Prop) : ExtEq S S := fun _ => Iff.rfl
theorem ExtEq.symm {S T : W → Prop} (h : ExtEq S T) : ExtEq T S := fun w => (h w).symm
theorem ExtEq.trans {R S T : W → Prop} (h1 : ExtEq R S) (h2 : ExtEq S T) : ExtEq R T :=
  fun w => (h1 w).trans (h2 w)

theorem semNeg_preUp (F : BirelFrame W) (S : W → Prop) : IsPreUp F (semNeg F S) := by
  intro w v hwv h v' hvv' hv'
  exact h v' (F.pre_trans w v v' hwv hvv') hv'

theorem semBox_preUp (F : BirelFrame W) (S : W → Prop) : IsPreUp F (semBox F S) := by
  intro w v hwv h v' u hvv' hvu
  exact h v' u (F.pre_trans w v v' hwv hvv') hvu

theorem semDia_preUp (F : BirelFrame W) (S : W → Prop) : IsPreUp F (semDia F S) := by
  intro w v hwv h v' hvv'
  exact h v' (F.pre_trans w v v' hwv hvv')

theorem semWord_preUp (F : BirelFrame W) (P : W → Prop) (hP : IsPreUp F P) :
    ∀ w : List Op, IsPreUp F (semWord F P w)
  | [] => hP
  | Op.N :: _ => semNeg_preUp F _
  | Op.B :: _ => semBox_preUp F _
  | Op.D :: _ => semDia_preUp F _

theorem semWord_hasBot (F : BirelFrame W) (P : W → Prop) (hbP : HasBot F P) :
    ∀ w : List Op, HasBot F (semWord F P w)
  | [] => hbP
  | Op.N :: _ => fun _ hbot v hp _ => F.bot_pre _ v hbot hp
  | Op.B :: rest => fun _ hbot v u hp hq =>
      semWord_hasBot F P hbP rest u (F.bot_sq v u (F.bot_pre _ v hbot hp) hq)
  | Op.D :: rest => fun _ hbot v hp =>
      ⟨v, F.sq_refl v, semWord_hasBot F P hbP rest v (F.bot_pre _ v hbot hp)⟩

theorem semOp_congr (F : BirelFrame W) (op : Op) {S T : W → Prop} (h : ExtEq S T) :
    ExtEq (semOp F op S) (semOp F op T) := by
  intro w
  cases op <;> constructor <;> intro hw
  · intro v hp hs; exact hw v hp ((h v).2 hs)
  · intro v hp hs; exact hw v hp ((h v).1 hs)
  · intro v u hp hq; exact (h u).1 (hw v u hp hq)
  · intro v u hp hq; exact (h u).2 (hw v u hp hq)
  · intro v hp; rcases hw v hp with ⟨u, hq, hu⟩; exact ⟨u, hq, (h u).1 hu⟩
  · intro v hp; rcases hw v hp with ⟨u, hq, hu⟩; exact ⟨u, hq, (h u).2 hu⟩

theorem semWord_congr_left (F : BirelFrame W) :
    ∀ (l : List Op) {S T : W → Prop}, ExtEq S T →
      ExtEq (semWord F S l) (semWord F T l)
  | [], _, _, h => h
  | op :: rest, S, T, h => semOp_congr F op (semWord_congr_left F rest h)

theorem semWord_append (F : BirelFrame W) (P : W → Prop) (l r : List Op) :
    semWord F P (l ++ r) = semWord F (semWord F P r) l := by
  induction l with
  | nil => rfl
  | cons op rest ih => simp [semWord, ih]

/- ### Base CS4 Rules -/

theorem cs4_t_box (F : BirelFrame W) (S : W → Prop) (w : W) : semBox F S w → S w :=
  fun h => h w w (F.pre_refl w) (F.sq_refl w)

theorem cs4_t_dia (F : BirelFrame W) (S : W → Prop) (hup : IsPreUp F S) (w : W) :
    S w → semDia F S w :=
  fun hw v hp => ⟨v, F.sq_refl v, hup w v hp hw⟩

theorem cs4_k_box (F : BirelFrame W) {S T : W → Prop} (h : ∀ x, S x → T x) (w : W) :
    semBox F S w → semBox F T w :=
  fun hs v u hp hq => h u (hs v u hp hq)

theorem cs4_k_dia (F : BirelFrame W) {S T : W → Prop} (h : ∀ x, S x → T x) (w : W) :
    semDia F S w → semDia F T w := by
  intro hs v hp; rcases hs v hp with ⟨u, hq, hu⟩; exact ⟨u, hq, h u hu⟩

theorem sem_dni (F : BirelFrame W) (S : W → Prop) (hup : IsPreUp F S) (w : W) :
    S w → semNeg F (semNeg F S) w :=
  fun hw v hp hn => hn v (F.pre_refl v) (hup w v hp hw)

theorem sem_contrapose (F : BirelFrame W) {S T : W → Prop} (h : ∀ x, S x → T x) (w : W) :
    semNeg F T w → semNeg F S w :=
  fun hnt v hp hs => hnt v hp (h v hs)

theorem cs4_nnn (F : BirelFrame W) (S : W → Prop) (hup : IsPreUp F S) :
    ExtEq (semNeg F (semNeg F (semNeg F S))) (semNeg F S) := by
  intro w; constructor
  · intro h; exact sem_contrapose F (sem_dni F S hup) w h
  · exact sem_dni F (semNeg F S) (semNeg_preUp F S) w

theorem cs4_bb (F : BirelFrame W) (S : W → Prop) :
    ExtEq (semBox F (semBox F S)) (semBox F S) := by
  intro w; constructor
  · intro h v u hp hq; exact cs4_t_box F S u (h v u hp hq)
  · intro h v u hp hq v' u' hvv' hu'
    rcases F.back_conf v u v' hq hvv' with ⟨w1, hvw1, hw1v'⟩
    exact h w1 u' (F.pre_trans w v w1 hp hvw1) (F.sq_trans w1 v' u' hw1v' hu')

theorem cs4_dd (F : BirelFrame W) (S : W → Prop) :
    ExtEq (semDia F (semDia F S)) (semDia F S) := by
  intro w; constructor
  · intro h v hp
    rcases h v hp with ⟨u, hvu, hu⟩
    rcases hu u (F.pre_refl u) with ⟨u', huu', hu'⟩
    exact ⟨u', F.sq_trans v u u' hvu huu', hu'⟩
  · intro h v hp
    exact ⟨v, F.sq_refl v, fun v' hvv' => h v' (F.pre_trans w v v' hp hvv')⟩

theorem cs4_bdbd (F : BirelFrame W) (S : W → Prop) :
    ExtEq (semBox F (semDia F (semBox F (semDia F S)))) (semBox F (semDia F S)) := by
  intro w; constructor
  · intro h v u hp hq vp hvp
    rcases h v u hp hq vp hvp with ⟨u1, hq1, hu1⟩
    rcases (cs4_t_box F (semDia F S) u1 hu1) u1 (F.pre_refl u1) with ⟨u2, hq2, hu2⟩
    exact ⟨u2, F.sq_trans vp u1 u2 hq1 hq2, hu2⟩
  · intro h v u hp hq vp hvp
    refine ⟨vp, F.sq_refl vp, ?_⟩
    rcases F.back_conf v u vp hq hvp with ⟨w1, hvw1, hw1vp⟩
    exact ((cs4_bb F (semDia F S) w).2 h) w1 vp (F.pre_trans w v w1 hp hvw1) hw1vp

theorem cs4_dbdb (F : BirelFrame W) (S : W → Prop) :
    ExtEq (semDia F (semBox F (semDia F (semBox F S)))) (semDia F (semBox F S)) := by
  intro w; constructor
  · intro h v hp
    rcases h v hp with ⟨u1, hq1, hu1⟩
    have hd : semDia F (semBox F S) u1 := cs4_t_box F _ u1 hu1
    rcases hd u1 (F.pre_refl u1) with ⟨u2, hq2, hu2⟩
    exact ⟨u2, F.sq_trans v u1 u2 hq1 hq2, hu2⟩
  · intro h v hp
    rcases h v hp with ⟨u, hq, hu⟩
    refine ⟨u, hq, cs4_k_box F (fun x hx => cs4_t_dia F (semBox F S) (semBox_preUp F S) x hx) u (((cs4_bb F S u).2 hu))⟩

theorem cs4_bnnBn (F : BirelFrame W) (S : W → Prop) (hup : IsPreUp F S) :
    ExtEq (semBox F (semNeg F (semNeg F (semBox F (semNeg F S))))) (semBox F (semNeg F S)) := by
  intro w; constructor
  · intro h
    apply cs4_k_box F (fun x hx => (cs4_nnn F S hup x).1
      (sem_contrapose F (fun y hy => sem_contrapose F (fun z hz => cs4_t_box F (semNeg F S) z hz) y hy) x hx)) w h
  · intro h
    exact cs4_k_box F (fun x hx => sem_dni F (semBox F (semNeg F S)) (semBox_preUp F _) x hx) w ((cs4_bb F (semNeg F S) w).2 h)

theorem cs4_nbnnb (F : BirelFrame W) (S : W → Prop) :
    ExtEq (semNeg F (semBox F (semNeg F (semNeg F (semBox F S))))) (semNeg F (semBox F S)) := by
  intro w; constructor
  · intro h
    exact sem_contrapose F (fun x hx => cs4_k_box F (fun y hy => sem_dni F (semBox F S) (semBox_preUp F S) y hy) x ((cs4_bb F S x).2 hx)) w h
  · intro h
    exact sem_contrapose F (cs4_t_box F _) w ((cs4_nnn F (semBox F S) (semBox_preUp F S) w).2 h)

theorem cs4_bnbnbnb (F : BirelFrame W) (S : W → Prop) :
    ExtEq (semBox F (semNeg F (semBox F (semNeg F (semBox F (semNeg F (semBox F S)))))))
          (semBox F (semNeg F (semBox F S))) := by
  intro w; constructor
  · intro h
    have step1 : ∀ x, semBox F S x → semNeg F (semBox F (semNeg F (semBox F S))) x := fun x hbx =>
      sem_contrapose F (cs4_t_box F (semNeg F (semBox F S))) x (sem_dni F (semBox F S) (semBox_preUp F S) x hbx)
    have step2 : ∀ x, semBox F S x → semBox F (semNeg F (semBox F (semNeg F (semBox F S)))) x := fun x hbx =>
      cs4_k_box F step1 x ((cs4_bb F S x).2 hbx)
    exact cs4_k_box F (sem_contrapose F step2) w h
  · intro h
    have step1 : ∀ x, semBox F (semNeg F (semBox F S)) x →
        semNeg F (semBox F (semNeg F (semBox F (semNeg F (semBox F S))))) x := fun x hx =>
      sem_contrapose F (cs4_t_box F _) x (sem_dni F _ (semBox_preUp F _) x hx)
    exact cs4_k_box F step1 w ((cs4_bb F (semNeg F (semBox F S)) w).2 h)

theorem cs4_bnbnbnbn (F : BirelFrame W) (S : W → Prop) :
    ExtEq (semBox F (semNeg F (semBox F (semNeg F (semBox F (semNeg F (semBox F (semNeg F S))))))))
          (semBox F (semNeg F (semBox F (semNeg F S)))) :=
  cs4_bnbnbnb F (semNeg F S)

/- ### IS4 Rules -/

theorem is4_bot_sq_back (F : IS4Frame W) (w u : W) (hq : F.sq w u) (hb : F.bot u) : F.bot w := by
  apply F.nd_valid w
  intro v hvv
  rcases F.fwd_conf w u v hq hvv with ⟨u', hvq, huu'⟩
  exact ⟨u', hvq, F.bot_pre u u' hb huu'⟩

theorem is4_bn_eq_nd (F : IS4Frame W) (S : W → Prop) (hup : IsPreUp F.toBirelFrame S) :
    ExtEq (semBox F.toBirelFrame (semNeg F.toBirelFrame S))
          (semNeg F.toBirelFrame (semDia F.toBirelFrame S)) := by
  intro w; constructor
  · intro h v hp hd
    rcases hd v (F.pre_refl v) with ⟨u, hvq, hu⟩
    exact is4_bot_sq_back F v u hvq ((h v u hp hvq) u (F.pre_refl u) hu)
  · intro h v u hp hq vp hvp hs
    rcases F.back_conf v u vp hq hvp with ⟨w1, hvw1, hw1vp⟩
    have hd : semDia F.toBirelFrame S w1 := by
      intro w2 hw12
      rcases F.fwd_conf w1 vp w2 hw1vp hw12 with ⟨z, hw2z, hvpz⟩
      exact ⟨z, hw2z, hup vp z hvpz hs⟩
    exact F.bot_sq w1 vp (h w1 (F.pre_trans w v w1 hp hvw1) hd) hw1vp

theorem is4_ndnn (F : IS4Frame W) (S : W → Prop) (hup : IsPreUp F.toBirelFrame S) :
    ExtEq (semNeg F.toBirelFrame (semDia F.toBirelFrame (semNeg F.toBirelFrame (semNeg F.toBirelFrame S))))
          (semNeg F.toBirelFrame (semDia F.toBirelFrame S)) := by
  intro w
  have e1 := (is4_bn_eq_nd F (semNeg F.toBirelFrame (semNeg F.toBirelFrame S)) (semNeg_preUp F.toBirelFrame _) w).symm
  have e2 := semOp_congr F.toBirelFrame Op.B (cs4_nnn F.toBirelFrame S hup) w
  exact e1.trans (e2.trans (is4_bn_eq_nd F S hup w))

theorem is4_dnnd (F : IS4Frame W) (S : W → Prop) (hup : IsPreUp F.toBirelFrame S) :
    ExtEq (semDia F.toBirelFrame (semNeg F.toBirelFrame (semNeg F.toBirelFrame (semDia F.toBirelFrame S))))
          (semNeg F.toBirelFrame (semNeg F.toBirelFrame (semDia F.toBirelFrame S))) := by
  intro w; constructor
  · intro h
    have imp : ∀ x, semNeg F.toBirelFrame (semDia F.toBirelFrame S) x →
        semNeg F.toBirelFrame (semDia F.toBirelFrame (semNeg F.toBirelFrame (semNeg F.toBirelFrame (semDia F.toBirelFrame S)))) x := by
      intro x hx
      have hx1 := (is4_bn_eq_nd F S hup x).2 hx
      have hx2 := (cs4_bb F.toBirelFrame _ x).2 hx1
      have hx3 := cs4_k_box F.toBirelFrame (fun y hy => (is4_bn_eq_nd F S hup y).1 hy) x hx2
      have hx4 := cs4_k_box F.toBirelFrame (fun y hy =>
        (cs4_nnn F.toBirelFrame (semDia F.toBirelFrame S) (semDia_preUp F.toBirelFrame S) y).2 hy) x hx3
      exact (is4_bn_eq_nd F (semNeg F.toBirelFrame (semNeg F.toBirelFrame (semDia F.toBirelFrame S)))
        (semNeg_preUp F.toBirelFrame _) x).1 hx4
    have hnn := sem_dni F.toBirelFrame _ (semDia_preUp F.toBirelFrame _) w h
    exact sem_contrapose F.toBirelFrame imp w hnn
  · exact cs4_t_dia F.toBirelFrame _ (semNeg_preUp F.toBirelFrame _) w

theorem is4_ndnnd (F : IS4Frame W) (S : W → Prop) (hup : IsPreUp F.toBirelFrame S) :
    ExtEq (semNeg F.toBirelFrame (semDia F.toBirelFrame (semNeg F.toBirelFrame (semNeg F.toBirelFrame (semDia F.toBirelFrame S)))))
          (semNeg F.toBirelFrame (semDia F.toBirelFrame S)) := by
  intro w
  exact (is4_ndnn F (semDia F.toBirelFrame S) (semDia_preUp F.toBirelFrame S) w).trans
    ((semOp_congr F.toBirelFrame Op.N (cs4_dd F.toBirelFrame S)) w)

theorem is4_ndndndnd (F : IS4Frame W) (S : W → Prop) (hup : IsPreUp F.toBirelFrame S) :
    ExtEq (semNeg F.toBirelFrame (semDia F.toBirelFrame (semNeg F.toBirelFrame (semDia F.toBirelFrame (semNeg F.toBirelFrame (semDia F.toBirelFrame (semNeg F.toBirelFrame (semDia F.toBirelFrame S))))))))
          (semNeg F.toBirelFrame (semDia F.toBirelFrame (semNeg F.toBirelFrame (semDia F.toBirelFrame S)))) := by
  intro w
  let S1 := semNeg F.toBirelFrame (semDia F.toBirelFrame S)
  let S2 := semNeg F.toBirelFrame (semDia F.toBirelFrame S1)
  let S3 := semNeg F.toBirelFrame (semDia F.toBirelFrame S2)
  have e1 : ExtEq S1 (semBox F.toBirelFrame (semNeg F.toBirelFrame S)) := (is4_bn_eq_nd F S hup).symm
  have e2 : ExtEq S2 (semBox F.toBirelFrame (semNeg F.toBirelFrame S1)) := (is4_bn_eq_nd F S1 (semNeg_preUp F.toBirelFrame _)).symm
  have e3 : ExtEq S3 (semBox F.toBirelFrame (semNeg F.toBirelFrame S2)) := (is4_bn_eq_nd F S2 (semNeg_preUp F.toBirelFrame _)).symm
  have e4 : ExtEq (semNeg F.toBirelFrame (semDia F.toBirelFrame S3)) (semBox F.toBirelFrame (semNeg F.toBirelFrame S3)) :=
    (is4_bn_eq_nd F S3 (semNeg_preUp F.toBirelFrame _)).symm
  have c3 := semOp_congr F.toBirelFrame Op.B (semOp_congr F.toBirelFrame Op.N e3)
  have c2 := semOp_congr F.toBirelFrame Op.B (semOp_congr F.toBirelFrame Op.N (semOp_congr F.toBirelFrame Op.B (semOp_congr F.toBirelFrame Op.N e2)))
  have c1 := semOp_congr F.toBirelFrame Op.B (semOp_congr F.toBirelFrame Op.N (semOp_congr F.toBirelFrame Op.B (semOp_congr F.toBirelFrame Op.N (semOp_congr F.toBirelFrame Op.B (semOp_congr F.toBirelFrame Op.N e1)))))
  have hb := e4.trans (c3.trans (c2.trans c1))
  have hb2 := (semOp_congr F.toBirelFrame Op.B (semOp_congr F.toBirelFrame Op.N e1.symm)).trans e2.symm
  exact (hb w).trans ((cs4_bnbnbnbn F.toBirelFrame S w).trans (hb2 w))

theorem is4_dnb (F : IS4Frame W) (S : W → Prop) :
    ExtEq (semDia F.toBirelFrame (semNeg F.toBirelFrame (semBox F.toBirelFrame S)))
          (semNeg F.toBirelFrame (semBox F.toBirelFrame S)) := by
  intro w; constructor
  · intro h v hp hbv
    rcases h v hp with ⟨u, hvq, hnu⟩
    have hbu : semBox F.toBirelFrame S u := ((cs4_bb F.toBirelFrame S v).2 hbv) v u (F.pre_refl v) hvq
    exact is4_bot_sq_back F v u hvq (hnu u (F.pre_refl u) hbu)
  · exact cs4_t_dia F.toBirelFrame _ (semNeg_preUp F.toBirelFrame _) w

theorem is4_dbdnd (F : IS4Frame W) (S : W → Prop) (hup : IsPreUp F.toBirelFrame S) :
    ExtEq (semDia F.toBirelFrame (semBox F.toBirelFrame (semDia F.toBirelFrame (semNeg F.toBirelFrame (semDia F.toBirelFrame S)))))
          (semDia F.toBirelFrame (semNeg F.toBirelFrame (semDia F.toBirelFrame S))) := by
  intro w
  have e := is4_bn_eq_nd F S hup
  have c1 := semOp_congr F.toBirelFrame Op.D (semOp_congr F.toBirelFrame Op.B (semOp_congr F.toBirelFrame Op.D e.symm))
  have c2 := cs4_dbdb F.toBirelFrame (semNeg F.toBirelFrame S)
  have c3 := semOp_congr F.toBirelFrame Op.D e
  exact ((c1 w).trans ((c2 w).trans (c3 w)))

theorem is4_bdndb (F : IS4Frame W) (S : W → Prop) :
    ExtEq (semBox F.toBirelFrame (semDia F.toBirelFrame (semNeg F.toBirelFrame (semDia F.toBirelFrame (semBox F.toBirelFrame S)))))
          (semNeg F.toBirelFrame (semDia F.toBirelFrame (semBox F.toBirelFrame S))) := by
  intro w
  have hB : IsPreUp F.toBirelFrame (semBox F.toBirelFrame S) := semBox_preUp F.toBirelFrame S
  have e := (is4_bn_eq_nd F (semBox F.toBirelFrame S) hB).symm
  have c1 := semOp_congr F.toBirelFrame Op.B (semOp_congr F.toBirelFrame Op.D e)
  have hmid : ExtEq (semBox F.toBirelFrame (semDia F.toBirelFrame (semBox F.toBirelFrame (semNeg F.toBirelFrame (semBox F.toBirelFrame S)))))
      (semBox F.toBirelFrame (semNeg F.toBirelFrame (semBox F.toBirelFrame S))) := by
    intro x; constructor
    · intro hx
      exact cs4_k_box F.toBirelFrame (fun y hy => (is4_dnb F S y).1 (cs4_k_dia F.toBirelFrame (cs4_t_box F.toBirelFrame _) y hy)) x hx
    · intro hx
      exact cs4_k_box F.toBirelFrame
        (fun y hy => cs4_t_dia F.toBirelFrame (semBox F.toBirelFrame (semNeg F.toBirelFrame (semBox F.toBirelFrame S)))
          (semBox_preUp F.toBirelFrame (semNeg F.toBirelFrame (semBox F.toBirelFrame S))) y hy)
        x ((cs4_bb F.toBirelFrame (semNeg F.toBirelFrame (semBox F.toBirelFrame S)) x).2 hx)
  exact ((c1 w).trans ((hmid w).trans ((e w).symm)))

/- ### GS4c Lemmas 15–17 (with DownOutsideBot invariant patching Lemma 15 for W^bot != empty) -/

theorem gs4c_neg_down (F : GS4cFrame W) (S : W → Prop) (hup : IsPreUp F.toBirelFrame S) :
    DownOutsideBot F.toBirelFrame (semNeg F.toBirelFrame S) := by
  intro v w hvw hnbot hw u hvu hsu
  rcases F.loc_lin v w u hvw hvu with hwu | huw
  · exact hw u hwu hsu
  · exfalso; exact hnbot (hw w (F.pre_refl w) (hup u w huw hsu))

theorem gs4c_box_down (F : GS4cFrame W) (S : W → Prop) (hdown : DownOutsideBot F.toBirelFrame S) :
    DownOutsideBot F.toBirelFrame (semBox F.toBirelFrame S) := by
  intro v w hvw hnbot hw v1 u hv1 hqu
  rcases F.loc_lin v w v1 hvw hv1 with hwv1 | hv1w
  · exact hw v1 u hwv1 hqu
  · rcases F.fwd_conf v1 u w hqu hv1w with ⟨wp, hwp, huwp⟩
    have hswp : S wp := hw w wp (F.pre_refl w) hwp
    have hnbwp : ¬ F.bot wp := fun hb => hnbot (is4_bot_sq_back F.toIS4Frame w wp hwp hb)
    exact hdown u wp huwp hnbwp hswp

theorem gs4c_dia_down (F : GS4cFrame W) (S : W → Prop) (hdown : DownOutsideBot F.toBirelFrame S) :
    DownOutsideBot F.toBirelFrame (semDia F.toBirelFrame S) := by
  intro v w hvw hnbot hw v1 hv1
  rcases F.loc_lin v w v1 hvw hv1 with hwv1 | hv1w
  · exact hw v1 hwv1
  · rcases hw w (F.pre_refl w) with ⟨wp, hwp, hswp⟩
    rcases F.down_conf v1 w wp hv1w hwp with ⟨u, hqu, huwp⟩
    have hnbwp : ¬ F.bot wp := fun hb => hnbot (is4_bot_sq_back F.toIS4Frame w wp hwp hb)
    exact ⟨u, hqu, hdown u wp huwp hnbwp hswp⟩

theorem gs4c_hasN_down (F : GS4cFrame W) (P : W → Prop) (hP : IsPreUp F.toBirelFrame P) :
    ∀ w : List Op, (w.contains Op.N = true) → DownOutsideBot F.toBirelFrame (semWord F.toBirelFrame P w)
  | [], h => by simp at h
  | Op.N :: rest, _ => gs4c_neg_down F _ (semWord_preUp F.toBirelFrame P hP rest)
  | Op.B :: rest, h => gs4c_box_down F _ (gs4c_hasN_down F P hP rest h)
  | Op.D :: rest, h => gs4c_dia_down F _ (gs4c_hasN_down F P hP rest h)

theorem gs4c_nn_updown (F : GS4cFrame W) (S : W → Prop)
    (hup : IsPreUp F.toBirelFrame S) (hbot : HasBot F.toBirelFrame S) (hdown : DownOutsideBot F.toBirelFrame S) :
    ExtEq (semNeg F.toBirelFrame (semNeg F.toBirelFrame S)) S := by
  intro w; constructor
  · intro hnn
    by_cases hbw : F.bot w
    · exact hbot w hbw
    · apply Classical.byContradiction
      intro hns
      have hn : semNeg F.toBirelFrame S w := by
        intro v hp hsv
        apply Classical.byContradiction
        intro hbv
        exact hns (hdown w v hp hbv hsv)
      exact hbw (hnn w (F.pre_refl w) hn)
  · exact sem_dni F.toBirelFrame S hup w

theorem gs4c_dn_updown (F : GS4cFrame W) (S : W → Prop)
    (hup : IsPreUp F.toBirelFrame S) (hbot : HasBot F.toBirelFrame S) (hdown : DownOutsideBot F.toBirelFrame S) :
    ExtEq (semDia F.toBirelFrame (semNeg F.toBirelFrame S)) (semNeg F.toBirelFrame (semBox F.toBirelFrame S)) := by
  intro w; constructor
  · intro h v hp hbv
    rcases h v hp with ⟨u, hvq, hnu⟩
    exact is4_bot_sq_back F.toIS4Frame v u hvq (hnu u (F.pre_refl u) (hbv v u (F.pre_refl v) hvq))
  · intro h v hp
    by_cases hbv : F.bot v
    · refine ⟨v, F.sq_refl v, fun x hx _ => F.bot_pre v x hbv hx⟩
    · have hnb : ¬ (∀ u, F.sq v u → S u) := by
        intro hall
        have hbv2 : semBox F.toBirelFrame S v := by
          intro v' u' hvv' hvq
          rcases F.down_conf v v' u' hvv' hvq with ⟨wp, hvwp, hwpu'⟩
          exact hup wp u' hwpu' (hall wp hvwp)
        exact hbv (h v hp hbv2)
      rcases Classical.not_forall.mp hnb with ⟨u, hnot⟩
      rcases Classical.not_imp.mp hnot with ⟨hvu, hnsu⟩
      refine ⟨u, hvu, fun z huz hsz => ?_⟩
      apply Classical.byContradiction
      intro hnbz
      exact hnsu (hdown u z huz hnbz hsz)

/-! ## Part 3: Rewrite Trace Checker & Complete Upper Bounds (<= 7, 31, 24, 35) -/

def rulePat : Nat → List Op
  | 0  => [Op.B, Op.B]
  | 1  => [Op.D, Op.D]
  | 2  => [Op.N, Op.N, Op.N]
  | 3  => [Op.B, Op.D, Op.B, Op.D]
  | 4  => [Op.D, Op.B, Op.D, Op.B]
  | 5  => [Op.B, Op.N, Op.N, Op.B, Op.N]
  | 6  => [Op.N, Op.B, Op.N, Op.N, Op.B]
  | 7  => [Op.B, Op.N, Op.B, Op.N, Op.B, Op.N, Op.B]
  | 8  => [Op.B, Op.N]
  | 9  => [Op.D, Op.N, Op.B]
  | 10 => [Op.D, Op.N, Op.N, Op.D]
  | 11 => [Op.D, Op.B, Op.D, Op.N, Op.D]
  | 12 => [Op.B, Op.D, Op.N, Op.D, Op.B]
  | 13 => [Op.N, Op.N]
  | 14 => [Op.D, Op.N]
  | 15 => [Op.N, Op.D, Op.N, Op.N]
  | 16 => [Op.N, Op.D, Op.N, Op.D, Op.N, Op.D, Op.N, Op.D]
  | 17 => [Op.N, Op.D, Op.N, Op.N, Op.D]
  | _  => []

def ruleRep : Nat → List Op
  | 0  => [Op.B]
  | 1  => [Op.D]
  | 2  => [Op.N]
  | 3  => [Op.B, Op.D]
  | 4  => [Op.D, Op.B]
  | 5  => [Op.B, Op.N]
  | 6  => [Op.N, Op.B]
  | 7  => [Op.B, Op.N, Op.B]
  | 8  => [Op.N, Op.D]
  | 9  => [Op.N, Op.B]
  | 10 => [Op.N, Op.N, Op.D]
  | 11 => [Op.D, Op.N, Op.D]
  | 12 => [Op.N, Op.D, Op.B]
  | 13 => []
  | 14 => [Op.N, Op.B]
  | 15 => [Op.N, Op.D]
  | 16 => [Op.N, Op.D, Op.N, Op.D]
  | 17 => [Op.N, Op.D]
  | _  => []

def stepOk (allowed : List Nat) (cur : List Op) (step : Nat × List Op × List Op) (nxt : List Op) : Bool :=
  let (rid, l, r) := step
  allowed.contains rid &&
  ((rid != 13 && rid != 14) || r.contains Op.N) &&
  (cur == l ++ rulePat rid ++ r) &&
  (nxt == l ++ ruleRep rid ++ r)

def traceOk (allowed : List Nat) : List Op → List (Nat × List Op × List Op) → List Op → Bool
  | cur, [], dst => cur == dst
  | cur, (rid, l, r) :: rest, dst =>
      let mid := l ++ ruleRep rid ++ r
      stepOk allowed cur (rid, l, r) mid && traceOk allowed mid rest dst

def tableOk (allowed : List Nat) (words : List (List Op)) (ops : List Op)
    (tbl : List (List Op × Op × List (Nat × List Op × List Op) × List Op)) : Bool :=
  words.all fun w =>
    ops.all fun op =>
      tbl.any fun (w', op', tr, dst) =>
        (w' == w) && (op' == op) && words.contains dst && traceOk allowed (op :: w) tr dst

def cs4_bd_table : List (List Op × Op × List (Nat × List Op × List Op) × List Op) := [
  ([], Op.B, [], [Op.B]),
  ([], Op.D, [], [Op.D]),
  ([Op.B], Op.B, [(0, [], [])], [Op.B]),
  ([Op.B], Op.D, [], [Op.D, Op.B]),
  ([Op.D], Op.B, [], [Op.B, Op.D]),
  ([Op.D], Op.D, [(1, [], [])], [Op.D]),
  ([Op.B, Op.D], Op.B, [(0, [], [Op.D])], [Op.B, Op.D]),
  ([Op.B, Op.D], Op.D, [], [Op.D, Op.B, Op.D]),
  ([Op.D, Op.B], Op.B, [], [Op.B, Op.D, Op.B]),
  ([Op.D, Op.B], Op.D, [(1, [], [Op.B])], [Op.D, Op.B]),
  ([Op.B, Op.D, Op.B], Op.B, [(0, [], [Op.D, Op.B])], [Op.B, Op.D, Op.B]),
  ([Op.B, Op.D, Op.B], Op.D, [(4, [], [])], [Op.D, Op.B]),
  ([Op.D, Op.B, Op.D], Op.B, [(3, [], [])], [Op.B, Op.D]),
  ([Op.D, Op.B, Op.D], Op.D, [(1, [], [Op.B, Op.D])], [Op.D, Op.B, Op.D]),
]
def cs4_nb_table : List (List Op × Op × List (Nat × List Op × List Op) × List Op) := [
  ([], Op.N, [], [Op.N]),
  ([], Op.B, [], [Op.B]),
  ([Op.B], Op.N, [], [Op.N, Op.B]),
  ([Op.B], Op.B, [(0, [], [])], [Op.B]),
  ([Op.N], Op.N, [], [Op.N, Op.N]),
  ([Op.N], Op.B, [], [Op.B, Op.N]),
  ([Op.B, Op.N], Op.N, [], [Op.N, Op.B, Op.N]),
  ([Op.B, Op.N], Op.B, [(0, [], [Op.N])], [Op.B, Op.N]),
  ([Op.N, Op.B], Op.N, [], [Op.N, Op.N, Op.B]),
  ([Op.N, Op.B], Op.B, [], [Op.B, Op.N, Op.B]),
  ([Op.N, Op.N], Op.N, [(2, [], [])], [Op.N]),
  ([Op.N, Op.N], Op.B, [], [Op.B, Op.N, Op.N]),
  ([Op.B, Op.N, Op.B], Op.N, [], [Op.N, Op.B, Op.N, Op.B]),
  ([Op.B, Op.N, Op.B], Op.B, [(0, [], [Op.N, Op.B])], [Op.B, Op.N, Op.B]),
  ([Op.B, Op.N, Op.N], Op.N, [], [Op.N, Op.B, Op.N, Op.N]),
  ([Op.B, Op.N, Op.N], Op.B, [(0, [], [Op.N, Op.N])], [Op.B, Op.N, Op.N]),
  ([Op.N, Op.B, Op.N], Op.N, [], [Op.N, Op.N, Op.B, Op.N]),
  ([Op.N, Op.B, Op.N], Op.B, [], [Op.B, Op.N, Op.B, Op.N]),
  ([Op.N, Op.N, Op.B], Op.N, [(2, [], [Op.B])], [Op.N, Op.B]),
  ([Op.N, Op.N, Op.B], Op.B, [], [Op.B, Op.N, Op.N, Op.B]),
  ([Op.B, Op.N, Op.B, Op.N], Op.N, [], [Op.N, Op.B, Op.N, Op.B, Op.N]),
  ([Op.B, Op.N, Op.B, Op.N], Op.B, [(0, [], [Op.N, Op.B, Op.N])], [Op.B, Op.N, Op.B, Op.N]),
  ([Op.B, Op.N, Op.N, Op.B], Op.N, [(6, [], [])], [Op.N, Op.B]),
  ([Op.B, Op.N, Op.N, Op.B], Op.B, [(0, [], [Op.N, Op.N, Op.B])], [Op.B, Op.N, Op.N, Op.B]),
  ([Op.N, Op.B, Op.N, Op.B], Op.N, [], [Op.N, Op.N, Op.B, Op.N, Op.B]),
  ([Op.N, Op.B, Op.N, Op.B], Op.B, [], [Op.B, Op.N, Op.B, Op.N, Op.B]),
  ([Op.N, Op.B, Op.N, Op.N], Op.N, [], [Op.N, Op.N, Op.B, Op.N, Op.N]),
  ([Op.N, Op.B, Op.N, Op.N], Op.B, [], [Op.B, Op.N, Op.B, Op.N, Op.N]),
  ([Op.N, Op.N, Op.B, Op.N], Op.N, [(2, [], [Op.B, Op.N])], [Op.N, Op.B, Op.N]),
  ([Op.N, Op.N, Op.B, Op.N], Op.B, [(5, [], [])], [Op.B, Op.N]),
  ([Op.B, Op.N, Op.B, Op.N, Op.B], Op.N, [], [Op.N, Op.B, Op.N, Op.B, Op.N, Op.B]),
  ([Op.B, Op.N, Op.B, Op.N, Op.B], Op.B, [(0, [], [Op.N, Op.B, Op.N, Op.B])], [Op.B, Op.N, Op.B, Op.N, Op.B]),
  ([Op.B, Op.N, Op.B, Op.N, Op.N], Op.N, [], [Op.N, Op.B, Op.N, Op.B, Op.N, Op.N]),
  ([Op.B, Op.N, Op.B, Op.N, Op.N], Op.B, [(0, [], [Op.N, Op.B, Op.N, Op.N])], [Op.B, Op.N, Op.B, Op.N, Op.N]),
  ([Op.N, Op.B, Op.N, Op.B, Op.N], Op.N, [], [Op.N, Op.N, Op.B, Op.N, Op.B, Op.N]),
  ([Op.N, Op.B, Op.N, Op.B, Op.N], Op.B, [], [Op.B, Op.N, Op.B, Op.N, Op.B, Op.N]),
  ([Op.N, Op.N, Op.B, Op.N, Op.B], Op.N, [(2, [], [Op.B, Op.N, Op.B])], [Op.N, Op.B, Op.N, Op.B]),
  ([Op.N, Op.N, Op.B, Op.N, Op.B], Op.B, [(5, [], [Op.B])], [Op.B, Op.N, Op.B]),
  ([Op.N, Op.N, Op.B, Op.N, Op.N], Op.N, [(2, [], [Op.B, Op.N, Op.N])], [Op.N, Op.B, Op.N, Op.N]),
  ([Op.N, Op.N, Op.B, Op.N, Op.N], Op.B, [(5, [], [Op.N])], [Op.B, Op.N, Op.N]),
  ([Op.B, Op.N, Op.B, Op.N, Op.B, Op.N], Op.N, [], [Op.N, Op.B, Op.N, Op.B, Op.N, Op.B, Op.N]),
  ([Op.B, Op.N, Op.B, Op.N, Op.B, Op.N], Op.B, [(0, [], [Op.N, Op.B, Op.N, Op.B, Op.N])], [Op.B, Op.N, Op.B, Op.N, Op.B, Op.N]),
  ([Op.N, Op.B, Op.N, Op.B, Op.N, Op.B], Op.N, [], [Op.N, Op.N, Op.B, Op.N, Op.B, Op.N, Op.B]),
  ([Op.N, Op.B, Op.N, Op.B, Op.N, Op.B], Op.B, [(7, [], [])], [Op.B, Op.N, Op.B]),
  ([Op.N, Op.B, Op.N, Op.B, Op.N, Op.N], Op.N, [], [Op.N, Op.N, Op.B, Op.N, Op.B, Op.N, Op.N]),
  ([Op.N, Op.B, Op.N, Op.B, Op.N, Op.N], Op.B, [], [Op.B, Op.N, Op.B, Op.N, Op.B, Op.N, Op.N]),
  ([Op.N, Op.N, Op.B, Op.N, Op.B, Op.N], Op.N, [(2, [], [Op.B, Op.N, Op.B, Op.N])], [Op.N, Op.B, Op.N, Op.B, Op.N]),
  ([Op.N, Op.N, Op.B, Op.N, Op.B, Op.N], Op.B, [(5, [], [Op.B, Op.N])], [Op.B, Op.N, Op.B, Op.N]),
  ([Op.B, Op.N, Op.B, Op.N, Op.B, Op.N, Op.N], Op.N, [], [Op.N, Op.B, Op.N, Op.B, Op.N, Op.B, Op.N, Op.N]),
  ([Op.B, Op.N, Op.B, Op.N, Op.B, Op.N, Op.N], Op.B, [(0, [], [Op.N, Op.B, Op.N, Op.B, Op.N, Op.N])], [Op.B, Op.N, Op.B, Op.N, Op.B, Op.N, Op.N]),
  ([Op.N, Op.B, Op.N, Op.B, Op.N, Op.B, Op.N], Op.N, [], [Op.N, Op.N, Op.B, Op.N, Op.B, Op.N, Op.B, Op.N]),
  ([Op.N, Op.B, Op.N, Op.B, Op.N, Op.B, Op.N], Op.B, [(7, [], [Op.N])], [Op.B, Op.N, Op.B, Op.N]),
  ([Op.N, Op.N, Op.B, Op.N, Op.B, Op.N, Op.B], Op.N, [(2, [], [Op.B, Op.N, Op.B, Op.N, Op.B])], [Op.N, Op.B, Op.N, Op.B, Op.N, Op.B]),
  ([Op.N, Op.N, Op.B, Op.N, Op.B, Op.N, Op.B], Op.B, [(5, [], [Op.B, Op.N, Op.B])], [Op.B, Op.N, Op.B, Op.N, Op.B]),
  ([Op.N, Op.N, Op.B, Op.N, Op.B, Op.N, Op.N], Op.N, [(2, [], [Op.B, Op.N, Op.B, Op.N, Op.N])], [Op.N, Op.B, Op.N, Op.B, Op.N, Op.N]),
  ([Op.N, Op.N, Op.B, Op.N, Op.B, Op.N, Op.N], Op.B, [(5, [], [Op.B, Op.N, Op.N])], [Op.B, Op.N, Op.B, Op.N, Op.N]),
  ([Op.N, Op.B, Op.N, Op.B, Op.N, Op.B, Op.N, Op.N], Op.N, [], [Op.N, Op.N, Op.B, Op.N, Op.B, Op.N, Op.B, Op.N, Op.N]),
  ([Op.N, Op.B, Op.N, Op.B, Op.N, Op.B, Op.N, Op.N], Op.B, [(7, [], [Op.N, Op.N])], [Op.B, Op.N, Op.B, Op.N, Op.N]),
  ([Op.N, Op.N, Op.B, Op.N, Op.B, Op.N, Op.B, Op.N], Op.N, [(2, [], [Op.B, Op.N, Op.B, Op.N, Op.B, Op.N])], [Op.N, Op.B, Op.N, Op.B, Op.N, Op.B, Op.N]),
  ([Op.N, Op.N, Op.B, Op.N, Op.B, Op.N, Op.B, Op.N], Op.B, [(5, [], [Op.B, Op.N, Op.B, Op.N])], [Op.B, Op.N, Op.B, Op.N, Op.B, Op.N]),
  ([Op.N, Op.N, Op.B, Op.N, Op.B, Op.N, Op.B, Op.N, Op.N], Op.N, [(2, [], [Op.B, Op.N, Op.B, Op.N, Op.B, Op.N, Op.N])], [Op.N, Op.B, Op.N, Op.B, Op.N, Op.B, Op.N, Op.N]),
  ([Op.N, Op.N, Op.B, Op.N, Op.B, Op.N, Op.B, Op.N, Op.N], Op.B, [(5, [], [Op.B, Op.N, Op.B, Op.N, Op.N])], [Op.B, Op.N, Op.B, Op.N, Op.B, Op.N, Op.N]),
]
def is4_nd_table : List (List Op × Op × List (Nat × List Op × List Op) × List Op) := [
  ([], Op.N, [], [Op.N]),
  ([], Op.D, [], [Op.D]),
  ([Op.D], Op.N, [], [Op.N, Op.D]),
  ([Op.D], Op.D, [(1, [], [])], [Op.D]),
  ([Op.N], Op.N, [], [Op.N, Op.N]),
  ([Op.N], Op.D, [], [Op.D, Op.N]),
  ([Op.D, Op.N], Op.N, [], [Op.N, Op.D, Op.N]),
  ([Op.D, Op.N], Op.D, [(1, [], [Op.N])], [Op.D, Op.N]),
  ([Op.N, Op.D], Op.N, [], [Op.N, Op.N, Op.D]),
  ([Op.N, Op.D], Op.D, [], [Op.D, Op.N, Op.D]),
  ([Op.N, Op.N], Op.N, [(2, [], [])], [Op.N]),
  ([Op.N, Op.N], Op.D, [], [Op.D, Op.N, Op.N]),
  ([Op.D, Op.N, Op.D], Op.N, [], [Op.N, Op.D, Op.N, Op.D]),
  ([Op.D, Op.N, Op.D], Op.D, [(1, [], [Op.N, Op.D])], [Op.D, Op.N, Op.D]),
  ([Op.D, Op.N, Op.N], Op.N, [(15, [], [])], [Op.N, Op.D]),
  ([Op.D, Op.N, Op.N], Op.D, [(1, [], [Op.N, Op.N])], [Op.D, Op.N, Op.N]),
  ([Op.N, Op.D, Op.N], Op.N, [], [Op.N, Op.N, Op.D, Op.N]),
  ([Op.N, Op.D, Op.N], Op.D, [], [Op.D, Op.N, Op.D, Op.N]),
  ([Op.N, Op.N, Op.D], Op.N, [(2, [], [Op.D])], [Op.N, Op.D]),
  ([Op.N, Op.N, Op.D], Op.D, [(10, [], [])], [Op.N, Op.N, Op.D]),
  ([Op.D, Op.N, Op.D, Op.N], Op.N, [], [Op.N, Op.D, Op.N, Op.D, Op.N]),
  ([Op.D, Op.N, Op.D, Op.N], Op.D, [(1, [], [Op.N, Op.D, Op.N])], [Op.D, Op.N, Op.D, Op.N]),
  ([Op.N, Op.D, Op.N, Op.D], Op.N, [], [Op.N, Op.N, Op.D, Op.N, Op.D]),
  ([Op.N, Op.D, Op.N, Op.D], Op.D, [], [Op.D, Op.N, Op.D, Op.N, Op.D]),
  ([Op.N, Op.N, Op.D, Op.N], Op.N, [(2, [], [Op.D, Op.N])], [Op.N, Op.D, Op.N]),
  ([Op.N, Op.N, Op.D, Op.N], Op.D, [(10, [], [Op.N])], [Op.N, Op.N, Op.D, Op.N]),
  ([Op.D, Op.N, Op.D, Op.N, Op.D], Op.N, [], [Op.N, Op.D, Op.N, Op.D, Op.N, Op.D]),
  ([Op.D, Op.N, Op.D, Op.N, Op.D], Op.D, [(1, [], [Op.N, Op.D, Op.N, Op.D])], [Op.D, Op.N, Op.D, Op.N, Op.D]),
  ([Op.N, Op.D, Op.N, Op.D, Op.N], Op.N, [], [Op.N, Op.N, Op.D, Op.N, Op.D, Op.N]),
  ([Op.N, Op.D, Op.N, Op.D, Op.N], Op.D, [], [Op.D, Op.N, Op.D, Op.N, Op.D, Op.N]),
  ([Op.N, Op.N, Op.D, Op.N, Op.D], Op.N, [(2, [], [Op.D, Op.N, Op.D])], [Op.N, Op.D, Op.N, Op.D]),
  ([Op.N, Op.N, Op.D, Op.N, Op.D], Op.D, [(10, [], [Op.N, Op.D])], [Op.N, Op.N, Op.D, Op.N, Op.D]),
  ([Op.D, Op.N, Op.D, Op.N, Op.D, Op.N], Op.N, [], [Op.N, Op.D, Op.N, Op.D, Op.N, Op.D, Op.N]),
  ([Op.D, Op.N, Op.D, Op.N, Op.D, Op.N], Op.D, [(1, [], [Op.N, Op.D, Op.N, Op.D, Op.N])], [Op.D, Op.N, Op.D, Op.N, Op.D, Op.N]),
  ([Op.N, Op.D, Op.N, Op.D, Op.N, Op.D], Op.N, [], [Op.N, Op.N, Op.D, Op.N, Op.D, Op.N, Op.D]),
  ([Op.N, Op.D, Op.N, Op.D, Op.N, Op.D], Op.D, [], [Op.D, Op.N, Op.D, Op.N, Op.D, Op.N, Op.D]),
  ([Op.N, Op.N, Op.D, Op.N, Op.D, Op.N], Op.N, [(2, [], [Op.D, Op.N, Op.D, Op.N])], [Op.N, Op.D, Op.N, Op.D, Op.N]),
  ([Op.N, Op.N, Op.D, Op.N, Op.D, Op.N], Op.D, [(10, [], [Op.N, Op.D, Op.N])], [Op.N, Op.N, Op.D, Op.N, Op.D, Op.N]),
  ([Op.D, Op.N, Op.D, Op.N, Op.D, Op.N, Op.D], Op.N, [(16, [], [])], [Op.N, Op.D, Op.N, Op.D]),
  ([Op.D, Op.N, Op.D, Op.N, Op.D, Op.N, Op.D], Op.D, [(1, [], [Op.N, Op.D, Op.N, Op.D, Op.N, Op.D])], [Op.D, Op.N, Op.D, Op.N, Op.D, Op.N, Op.D]),
  ([Op.N, Op.D, Op.N, Op.D, Op.N, Op.D, Op.N], Op.N, [], [Op.N, Op.N, Op.D, Op.N, Op.D, Op.N, Op.D, Op.N]),
  ([Op.N, Op.D, Op.N, Op.D, Op.N, Op.D, Op.N], Op.D, [], [Op.D, Op.N, Op.D, Op.N, Op.D, Op.N, Op.D, Op.N]),
  ([Op.N, Op.N, Op.D, Op.N, Op.D, Op.N, Op.D], Op.N, [(2, [], [Op.D, Op.N, Op.D, Op.N, Op.D])], [Op.N, Op.D, Op.N, Op.D, Op.N, Op.D]),
  ([Op.N, Op.N, Op.D, Op.N, Op.D, Op.N, Op.D], Op.D, [(10, [], [Op.N, Op.D, Op.N, Op.D])], [Op.N, Op.N, Op.D, Op.N, Op.D, Op.N, Op.D]),
  ([Op.D, Op.N, Op.D, Op.N, Op.D, Op.N, Op.D, Op.N], Op.N, [(16, [], [Op.N])], [Op.N, Op.D, Op.N, Op.D, Op.N]),
  ([Op.D, Op.N, Op.D, Op.N, Op.D, Op.N, Op.D, Op.N], Op.D, [(1, [], [Op.N, Op.D, Op.N, Op.D, Op.N, Op.D, Op.N])], [Op.D, Op.N, Op.D, Op.N, Op.D, Op.N, Op.D, Op.N]),
  ([Op.N, Op.N, Op.D, Op.N, Op.D, Op.N, Op.D, Op.N], Op.N, [(2, [], [Op.D, Op.N, Op.D, Op.N, Op.D, Op.N])], [Op.N, Op.D, Op.N, Op.D, Op.N, Op.D, Op.N]),
  ([Op.N, Op.N, Op.D, Op.N, Op.D, Op.N, Op.D, Op.N], Op.D, [(10, [], [Op.N, Op.D, Op.N, Op.D, Op.N])], [Op.N, Op.N, Op.D, Op.N, Op.D, Op.N, Op.D, Op.N]),
]
def gs4c_table : List (List Op × Op × List (Nat × List Op × List Op) × List Op) := [
  ([], Op.N, [], [Op.N]),
  ([], Op.B, [], [Op.B]),
  ([], Op.D, [], [Op.D]),
  ([Op.B], Op.N, [], [Op.N, Op.B]),
  ([Op.B], Op.B, [(0, [], [])], [Op.B]),
  ([Op.B], Op.D, [], [Op.D, Op.B]),
  ([Op.D], Op.N, [], [Op.N, Op.D]),
  ([Op.D], Op.B, [], [Op.B, Op.D]),
  ([Op.D], Op.D, [(1, [], [])], [Op.D]),
  ([Op.N], Op.N, [], [Op.N, Op.N]),
  ([Op.N], Op.B, [(8, [], [])], [Op.N, Op.D]),
  ([Op.N], Op.D, [], [Op.D, Op.N]),
  ([Op.B, Op.D], Op.N, [], [Op.N, Op.B, Op.D]),
  ([Op.B, Op.D], Op.B, [(0, [], [Op.D])], [Op.B, Op.D]),
  ([Op.B, Op.D], Op.D, [], [Op.D, Op.B, Op.D]),
  ([Op.D, Op.B], Op.N, [], [Op.N, Op.D, Op.B]),
  ([Op.D, Op.B], Op.B, [], [Op.B, Op.D, Op.B]),
  ([Op.D, Op.B], Op.D, [(1, [], [Op.B])], [Op.D, Op.B]),
  ([Op.D, Op.N], Op.N, [], [Op.N, Op.D, Op.N]),
  ([Op.D, Op.N], Op.B, [], [Op.B, Op.D, Op.N]),
  ([Op.D, Op.N], Op.D, [(1, [], [Op.N])], [Op.D, Op.N]),
  ([Op.N, Op.B], Op.N, [], [Op.N, Op.N, Op.B]),
  ([Op.N, Op.B], Op.B, [(8, [], [Op.B])], [Op.N, Op.D, Op.B]),
  ([Op.N, Op.B], Op.D, [(9, [], [])], [Op.N, Op.B]),
  ([Op.N, Op.D], Op.N, [], [Op.N, Op.N, Op.D]),
  ([Op.N, Op.D], Op.B, [(8, [], [Op.D]), (1, [Op.N], [])], [Op.N, Op.D]),
  ([Op.N, Op.D], Op.D, [], [Op.D, Op.N, Op.D]),
  ([Op.N, Op.N], Op.N, [(2, [], [])], [Op.N]),
  ([Op.N, Op.N], Op.B, [(8, [], [Op.N])], [Op.N, Op.D, Op.N]),
  ([Op.N, Op.N], Op.D, [(14, [], [Op.N]), (8, [Op.N], [])], [Op.N, Op.N, Op.D]),
  ([Op.B, Op.D, Op.B], Op.N, [], [Op.N, Op.B, Op.D, Op.B]),
  ([Op.B, Op.D, Op.B], Op.B, [(0, [], [Op.D, Op.B])], [Op.B, Op.D, Op.B]),
  ([Op.B, Op.D, Op.B], Op.D, [(4, [], [])], [Op.D, Op.B]),
  ([Op.B, Op.D, Op.N], Op.N, [], [Op.N, Op.B, Op.D, Op.N]),
  ([Op.B, Op.D, Op.N], Op.B, [(0, [], [Op.D, Op.N])], [Op.B, Op.D, Op.N]),
  ([Op.B, Op.D, Op.N], Op.D, [], [Op.D, Op.B, Op.D, Op.N]),
  ([Op.D, Op.B, Op.D], Op.N, [], [Op.N, Op.D, Op.B, Op.D]),
  ([Op.D, Op.B, Op.D], Op.B, [(3, [], [])], [Op.B, Op.D]),
  ([Op.D, Op.B, Op.D], Op.D, [(1, [], [Op.B, Op.D])], [Op.D, Op.B, Op.D]),
  ([Op.D, Op.N, Op.D], Op.N, [], [Op.N, Op.D, Op.N, Op.D]),
  ([Op.D, Op.N, Op.D], Op.B, [], [Op.B, Op.D, Op.N, Op.D]),
  ([Op.D, Op.N, Op.D], Op.D, [(1, [], [Op.N, Op.D])], [Op.D, Op.N, Op.D]),
  ([Op.N, Op.B, Op.D], Op.N, [], [Op.N, Op.N, Op.B, Op.D]),
  ([Op.N, Op.B, Op.D], Op.B, [(8, [], [Op.B, Op.D])], [Op.N, Op.D, Op.B, Op.D]),
  ([Op.N, Op.B, Op.D], Op.D, [(9, [], [Op.D])], [Op.N, Op.B, Op.D]),
  ([Op.N, Op.D, Op.B], Op.N, [], [Op.N, Op.N, Op.D, Op.B]),
  ([Op.N, Op.D, Op.B], Op.B, [(8, [], [Op.D, Op.B]), (1, [Op.N], [Op.B])], [Op.N, Op.D, Op.B]),
  ([Op.N, Op.D, Op.B], Op.D, [], [Op.D, Op.N, Op.D, Op.B]),
  ([Op.N, Op.D, Op.N], Op.N, [(13, [], [Op.D, Op.N])], [Op.D, Op.N]),
  ([Op.N, Op.D, Op.N], Op.B, [(8, [], [Op.D, Op.N]), (1, [Op.N], [Op.N])], [Op.N, Op.D, Op.N]),
  ([Op.N, Op.D, Op.N], Op.D, [(14, [], [Op.D, Op.N])], [Op.N, Op.B, Op.D, Op.N]),
  ([Op.N, Op.N, Op.B], Op.N, [(2, [], [Op.B])], [Op.N, Op.B]),
  ([Op.N, Op.N, Op.B], Op.B, [(8, [], [Op.N, Op.B]), (9, [Op.N], [])], [Op.N, Op.N, Op.B]),
  ([Op.N, Op.N, Op.B], Op.D, [(14, [], [Op.N, Op.B]), (8, [Op.N], [Op.B])], [Op.N, Op.N, Op.D, Op.B]),
  ([Op.N, Op.N, Op.D], Op.N, [(2, [], [Op.D])], [Op.N, Op.D]),
  ([Op.N, Op.N, Op.D], Op.B, [(8, [], [Op.N, Op.D])], [Op.N, Op.D, Op.N, Op.D]),
  ([Op.N, Op.N, Op.D], Op.D, [(10, [], [])], [Op.N, Op.N, Op.D]),
  ([Op.B, Op.D, Op.N, Op.D], Op.N, [], [Op.N, Op.B, Op.D, Op.N, Op.D]),
  ([Op.B, Op.D, Op.N, Op.D], Op.B, [(0, [], [Op.D, Op.N, Op.D])], [Op.B, Op.D, Op.N, Op.D]),
  ([Op.B, Op.D, Op.N, Op.D], Op.D, [(11, [], [])], [Op.D, Op.N, Op.D]),
  ([Op.D, Op.B, Op.D, Op.N], Op.N, [], [Op.N, Op.D, Op.B, Op.D, Op.N]),
  ([Op.D, Op.B, Op.D, Op.N], Op.B, [(3, [], [Op.N])], [Op.B, Op.D, Op.N]),
  ([Op.D, Op.B, Op.D, Op.N], Op.D, [(1, [], [Op.B, Op.D, Op.N])], [Op.D, Op.B, Op.D, Op.N]),
  ([Op.D, Op.N, Op.D, Op.B], Op.N, [], [Op.N, Op.D, Op.N, Op.D, Op.B]),
  ([Op.D, Op.N, Op.D, Op.B], Op.B, [(12, [], [])], [Op.N, Op.D, Op.B]),
  ([Op.D, Op.N, Op.D, Op.B], Op.D, [(1, [], [Op.N, Op.D, Op.B])], [Op.D, Op.N, Op.D, Op.B]),
  ([Op.N, Op.B, Op.D, Op.B], Op.N, [], [Op.N, Op.N, Op.B, Op.D, Op.B]),
  ([Op.N, Op.B, Op.D, Op.B], Op.B, [(8, [], [Op.B, Op.D, Op.B]), (4, [Op.N], [])], [Op.N, Op.D, Op.B]),
  ([Op.N, Op.B, Op.D, Op.B], Op.D, [(9, [], [Op.D, Op.B])], [Op.N, Op.B, Op.D, Op.B]),
  ([Op.N, Op.B, Op.D, Op.N], Op.N, [(13, [], [Op.B, Op.D, Op.N])], [Op.B, Op.D, Op.N]),
  ([Op.N, Op.B, Op.D, Op.N], Op.B, [(8, [], [Op.B, Op.D, Op.N])], [Op.N, Op.D, Op.B, Op.D, Op.N]),
  ([Op.N, Op.B, Op.D, Op.N], Op.D, [(9, [], [Op.D, Op.N])], [Op.N, Op.B, Op.D, Op.N]),
  ([Op.N, Op.D, Op.B, Op.D], Op.N, [], [Op.N, Op.N, Op.D, Op.B, Op.D]),
  ([Op.N, Op.D, Op.B, Op.D], Op.B, [(8, [], [Op.D, Op.B, Op.D]), (1, [Op.N], [Op.B, Op.D])], [Op.N, Op.D, Op.B, Op.D]),
  ([Op.N, Op.D, Op.B, Op.D], Op.D, [], [Op.D, Op.N, Op.D, Op.B, Op.D]),
  ([Op.N, Op.D, Op.N, Op.D], Op.N, [(13, [], [Op.D, Op.N, Op.D])], [Op.D, Op.N, Op.D]),
  ([Op.N, Op.D, Op.N, Op.D], Op.B, [(8, [], [Op.D, Op.N, Op.D]), (1, [Op.N], [Op.N, Op.D])], [Op.N, Op.D, Op.N, Op.D]),
  ([Op.N, Op.D, Op.N, Op.D], Op.D, [(14, [], [Op.D, Op.N, Op.D])], [Op.N, Op.B, Op.D, Op.N, Op.D]),
  ([Op.N, Op.N, Op.B, Op.D], Op.N, [(2, [], [Op.B, Op.D])], [Op.N, Op.B, Op.D]),
  ([Op.N, Op.N, Op.B, Op.D], Op.B, [(8, [], [Op.N, Op.B, Op.D]), (9, [Op.N], [Op.D])], [Op.N, Op.N, Op.B, Op.D]),
  ([Op.N, Op.N, Op.B, Op.D], Op.D, [(14, [], [Op.N, Op.B, Op.D]), (8, [Op.N], [Op.B, Op.D])], [Op.N, Op.N, Op.D, Op.B, Op.D]),
  ([Op.N, Op.N, Op.D, Op.B], Op.N, [(2, [], [Op.D, Op.B])], [Op.N, Op.D, Op.B]),
  ([Op.N, Op.N, Op.D, Op.B], Op.B, [(8, [], [Op.N, Op.D, Op.B])], [Op.N, Op.D, Op.N, Op.D, Op.B]),
  ([Op.N, Op.N, Op.D, Op.B], Op.D, [(10, [], [Op.B])], [Op.N, Op.N, Op.D, Op.B]),
  ([Op.D, Op.N, Op.D, Op.B, Op.D], Op.N, [], [Op.N, Op.D, Op.N, Op.D, Op.B, Op.D]),
  ([Op.D, Op.N, Op.D, Op.B, Op.D], Op.B, [(12, [], [Op.D])], [Op.N, Op.D, Op.B, Op.D]),
  ([Op.D, Op.N, Op.D, Op.B, Op.D], Op.D, [(1, [], [Op.N, Op.D, Op.B, Op.D])], [Op.D, Op.N, Op.D, Op.B, Op.D]),
  ([Op.N, Op.B, Op.D, Op.N, Op.D], Op.N, [(13, [], [Op.B, Op.D, Op.N, Op.D])], [Op.B, Op.D, Op.N, Op.D]),
  ([Op.N, Op.B, Op.D, Op.N, Op.D], Op.B, [(8, [], [Op.B, Op.D, Op.N, Op.D]), (11, [Op.N], [])], [Op.N, Op.D, Op.N, Op.D]),
  ([Op.N, Op.B, Op.D, Op.N, Op.D], Op.D, [(9, [], [Op.D, Op.N, Op.D])], [Op.N, Op.B, Op.D, Op.N, Op.D]),
  ([Op.N, Op.D, Op.B, Op.D, Op.N], Op.N, [(13, [], [Op.D, Op.B, Op.D, Op.N])], [Op.D, Op.B, Op.D, Op.N]),
  ([Op.N, Op.D, Op.B, Op.D, Op.N], Op.B, [(8, [], [Op.D, Op.B, Op.D, Op.N]), (1, [Op.N], [Op.B, Op.D, Op.N])], [Op.N, Op.D, Op.B, Op.D, Op.N]),
  ([Op.N, Op.D, Op.B, Op.D, Op.N], Op.D, [(14, [], [Op.D, Op.B, Op.D, Op.N]), (3, [Op.N], [Op.N])], [Op.N, Op.B, Op.D, Op.N]),
  ([Op.N, Op.D, Op.N, Op.D, Op.B], Op.N, [(13, [], [Op.D, Op.N, Op.D, Op.B])], [Op.D, Op.N, Op.D, Op.B]),
  ([Op.N, Op.D, Op.N, Op.D, Op.B], Op.B, [(8, [], [Op.D, Op.N, Op.D, Op.B]), (1, [Op.N], [Op.N, Op.D, Op.B])], [Op.N, Op.D, Op.N, Op.D, Op.B]),
  ([Op.N, Op.D, Op.N, Op.D, Op.B], Op.D, [(14, [], [Op.D, Op.N, Op.D, Op.B]), (12, [Op.N], [])], [Op.N, Op.N, Op.D, Op.B]),
  ([Op.N, Op.N, Op.B, Op.D, Op.B], Op.N, [(2, [], [Op.B, Op.D, Op.B])], [Op.N, Op.B, Op.D, Op.B]),
  ([Op.N, Op.N, Op.B, Op.D, Op.B], Op.B, [(8, [], [Op.N, Op.B, Op.D, Op.B]), (9, [Op.N], [Op.D, Op.B])], [Op.N, Op.N, Op.B, Op.D, Op.B]),
  ([Op.N, Op.N, Op.B, Op.D, Op.B], Op.D, [(14, [], [Op.N, Op.B, Op.D, Op.B]), (8, [Op.N], [Op.B, Op.D, Op.B]), (4, [Op.N, Op.N], [])], [Op.N, Op.N, Op.D, Op.B]),
  ([Op.N, Op.N, Op.D, Op.B, Op.D], Op.N, [(2, [], [Op.D, Op.B, Op.D])], [Op.N, Op.D, Op.B, Op.D]),
  ([Op.N, Op.N, Op.D, Op.B, Op.D], Op.B, [(8, [], [Op.N, Op.D, Op.B, Op.D])], [Op.N, Op.D, Op.N, Op.D, Op.B, Op.D]),
  ([Op.N, Op.N, Op.D, Op.B, Op.D], Op.D, [(10, [], [Op.B, Op.D])], [Op.N, Op.N, Op.D, Op.B, Op.D]),
  ([Op.N, Op.D, Op.N, Op.D, Op.B, Op.D], Op.N, [(13, [], [Op.D, Op.N, Op.D, Op.B, Op.D])], [Op.D, Op.N, Op.D, Op.B, Op.D]),
  ([Op.N, Op.D, Op.N, Op.D, Op.B, Op.D], Op.B, [(8, [], [Op.D, Op.N, Op.D, Op.B, Op.D]), (1, [Op.N], [Op.N, Op.D, Op.B, Op.D])], [Op.N, Op.D, Op.N, Op.D, Op.B, Op.D]),
  ([Op.N, Op.D, Op.N, Op.D, Op.B, Op.D], Op.D, [(14, [], [Op.D, Op.N, Op.D, Op.B, Op.D]), (12, [Op.N], [Op.D])], [Op.N, Op.N, Op.D, Op.B, Op.D]),
]

theorem tables_verified :
    tableOk [0,1,3,4] cs4_bd_words [Op.B, Op.D] cs4_bd_table = true ∧
    tableOk [0,2,5,6,7] cs4_nb_words [Op.N, Op.B] cs4_nb_table = true ∧
    tableOk [1,2,10,15,16,17] is4_nd_words [Op.N, Op.D] is4_nd_table = true ∧
    tableOk [0,1,2,3,4,8,9,10,11,12,13,14] gs4c_words [Op.N, Op.B, Op.D] gs4c_table = true := by
  decide

theorem stepOk_sound_cs4 (F : BirelFrame W) (P : W → Prop) (hP : IsPreUp F P)
    {cur nxt : List Op} {rid : Nat} {l r : List Op}
    (hal : rid ∈ [0,1,2,3,4,5,6,7])
    (hs : stepOk [0,1,2,3,4,5,6,7] cur (rid, l, r) nxt = true) :
    ExtEq (semWord F P cur) (semWord F P nxt) := by
  simp only [stepOk, Bool.and_eq_true, beq_iff_eq] at hs
  rcases hs with ⟨⟨⟨_, _⟩, hc⟩, hn⟩
  subst hc hn
  rw [semWord_append, semWord_append, semWord_append, semWord_append]
  apply semWord_congr_left F l
  have hup := semWord_preUp F P hP r
  rcases List.mem_cons.mp hal with r0 | h1
  · subst r0; exact cs4_bb F _
  rcases List.mem_cons.mp h1 with r1 | h2
  · subst r1; exact cs4_dd F _
  rcases List.mem_cons.mp h2 with r2 | h3
  · subst r2; exact cs4_nnn F _ hup
  rcases List.mem_cons.mp h3 with r3 | h4
  · subst r3; exact cs4_bdbd F _
  rcases List.mem_cons.mp h4 with r4 | h5
  · subst r4; exact cs4_dbdb F _
  rcases List.mem_cons.mp h5 with r5 | h6
  · subst r5; exact cs4_bnnBn F _ hup
  rcases List.mem_cons.mp h6 with r6 | h7
  · subst r6; exact cs4_nbnnb F _
  rcases List.mem_cons.mp h7 with r7 | h8
  · subst r7; exact cs4_bnbnbnb F _
  · cases h8

theorem stepOk_sound_is4 (F : IS4Frame W) (P : W → Prop) (hP : IsPreUp F.toBirelFrame P)
    {cur nxt : List Op} {rid : Nat} {l r : List Op}
    (hs : stepOk [0,1,2,3,4,5,6,7,8,9,10,11,12,15,16,17] cur (rid, l, r) nxt = true) :
    ExtEq (semWord F.toBirelFrame P cur) (semWord F.toBirelFrame P nxt) := by
  simp only [stepOk, Bool.and_eq_true, beq_iff_eq] at hs
  rcases hs with ⟨⟨⟨hmem, _⟩, hc⟩, hn⟩
  subst hc hn
  rw [semWord_append, semWord_append, semWord_append, semWord_append]
  apply semWord_congr_left F.toBirelFrame l
  have hup := semWord_preUp F.toBirelFrame P hP r
  simp only [List.contains_iff_mem, List.mem_cons, List.not_mem_nil, or_false] at hmem
  rcases hmem with
    rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact cs4_bb F.toBirelFrame _
  · exact cs4_dd F.toBirelFrame _
  · exact cs4_nnn F.toBirelFrame _ hup
  · exact cs4_bdbd F.toBirelFrame _
  · exact cs4_dbdb F.toBirelFrame _
  · exact cs4_bnnBn F.toBirelFrame _ hup
  · exact cs4_nbnnb F.toBirelFrame _
  · exact cs4_bnbnbnb F.toBirelFrame _
  · exact is4_bn_eq_nd F _ hup
  · exact is4_dnb F _
  · exact is4_dnnd F _ hup
  · exact is4_dbdnd F _ hup
  · exact is4_bdndb F _
  · exact is4_ndnn F _ hup
  · exact is4_ndndndnd F _ hup
  · exact is4_ndnnd F _ hup

theorem needN_imp_contains : ∀ (rid : Nat) (r : List Op),
    (rid = 13 ∨ rid = 14) →
    ((rid != 13 && rid != 14) || r.contains Op.N) = true →
    r.contains Op.N = true := by
  intro rid r hr h
  rcases hr with rfl | rfl <;> simpa using h

theorem stepOk_sound_gs4c (F : GS4cFrame W) (P : W → Prop)
    (hP : IsPreUp F.toBirelFrame P) (hbP : HasBot F.toBirelFrame P)
    {cur nxt : List Op} {rid : Nat} {l r : List Op}
    (hs : stepOk [0,1,2,3,4,8,9,10,11,12,13,14] cur (rid, l, r) nxt = true) :
    ExtEq (semWord F.toBirelFrame P cur) (semWord F.toBirelFrame P nxt) := by
  simp only [stepOk, Bool.and_eq_true, beq_iff_eq] at hs
  rcases hs with ⟨⟨⟨hmem, hneedN⟩, hc⟩, hn⟩
  subst hc hn
  rw [semWord_append, semWord_append, semWord_append, semWord_append]
  apply semWord_congr_left F.toBirelFrame l
  have hup := semWord_preUp F.toBirelFrame P hP r
  have hbot := semWord_hasBot F.toBirelFrame P hbP r
  simp only [List.contains_iff_mem, List.mem_cons, List.not_mem_nil, or_false] at hmem
  rcases hmem with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact cs4_bb F.toBirelFrame _
  · exact cs4_dd F.toBirelFrame _
  · exact cs4_nnn F.toBirelFrame _ hup
  · exact cs4_bdbd F.toBirelFrame _
  · exact cs4_dbdb F.toBirelFrame _
  · exact is4_bn_eq_nd F.toIS4Frame _ hup
  · exact is4_dnb F.toIS4Frame _
  · exact is4_dnnd F.toIS4Frame _ hup
  · exact is4_dbdnd F.toIS4Frame _ hup
  · exact is4_bdndb F.toIS4Frame _
  · have hN := needN_imp_contains 13 r (Or.inl rfl) hneedN
    exact gs4c_nn_updown F _ hup hbot (gs4c_hasN_down F P hP r hN)
  · have hN := needN_imp_contains 14 r (Or.inr rfl) hneedN
    exact gs4c_dn_updown F _ hup hbot (gs4c_hasN_down F P hP r hN)

-- Trace soundness and upper-bound completeness for ALL words w : List Op!
theorem traceOk_sound_cs4 (F : BirelFrame W) (P : W → Prop) (hP : IsPreUp F P)
    (allowed : List Nat) (hsub : ∀ x, allowed.contains x = true → x ∈ [0,1,2,3,4,5,6,7])
    {cur dst : List Op} {tr : List (Nat × List Op × List Op)}
    (htr : traceOk allowed cur tr dst = true) :
    ExtEq (semWord F P cur) (semWord F P dst) := by
  induction tr generalizing cur with
  | nil =>
      simp only [traceOk, beq_iff_eq] at htr; subst htr; exact ExtEq.refl _
  | cons step rest ih =>
      rcases step with ⟨rid, l, r⟩
      simp only [traceOk, Bool.and_eq_true] at htr
      rcases htr with ⟨hs, hrest⟩
      have hmem : allowed.contains rid = true := by
        simp only [stepOk, Bool.and_eq_true] at hs; exact hs.1.1.1
      have hs' : stepOk [0,1,2,3,4,5,6,7] cur (rid, l, r) (l ++ ruleRep rid ++ r) = true := by
        simp only [stepOk, Bool.and_eq_true] at hs ⊢
        refine ⟨⟨⟨?_, hs.1.1.2⟩, hs.1.2⟩, hs.2⟩
        have hmx := hsub rid hmem
        simp only [List.contains_iff_mem]
        exact hmx
      exact (stepOk_sound_cs4 F P hP (hsub rid hmem) hs').trans (ih hrest)

theorem traceOk_sound_is4 (F : IS4Frame W) (P : W → Prop) (hP : IsPreUp F.toBirelFrame P)
    (allowed : List Nat) (hsub : ∀ x, allowed.contains x = true → [0,1,2,3,4,5,6,7,8,9,10,11,12,15,16,17].contains x = true)
    {cur dst : List Op} {tr : List (Nat × List Op × List Op)}
    (htr : traceOk allowed cur tr dst = true) :
    ExtEq (semWord F.toBirelFrame P cur) (semWord F.toBirelFrame P dst) := by
  induction tr generalizing cur with
  | nil =>
      simp only [traceOk, beq_iff_eq] at htr; subst htr; exact ExtEq.refl _
  | cons step rest ih =>
      rcases step with ⟨rid, l, r⟩
      simp only [traceOk, Bool.and_eq_true] at htr
      rcases htr with ⟨hs, hrest⟩
      have hs' : stepOk [0,1,2,3,4,5,6,7,8,9,10,11,12,15,16,17] cur (rid, l, r) (l ++ ruleRep rid ++ r) = true := by
        simp only [stepOk, Bool.and_eq_true] at hs ⊢
        exact ⟨⟨⟨hsub rid hs.1.1.1, hs.1.1.2⟩, hs.1.2⟩, hs.2⟩
      exact (stepOk_sound_is4 F P hP hs').trans (ih hrest)

theorem traceOk_sound_gs4c (F : GS4cFrame W) (P : W → Prop) (hP : IsPreUp F.toBirelFrame P) (hbP : HasBot F.toBirelFrame P)
    {cur dst : List Op} {tr : List (Nat × List Op × List Op)}
    (htr : traceOk [0,1,2,3,4,8,9,10,11,12,13,14] cur tr dst = true) :
    ExtEq (semWord F.toBirelFrame P cur) (semWord F.toBirelFrame P dst) := by
  induction tr generalizing cur with
  | nil =>
      simp only [traceOk, beq_iff_eq] at htr; subst htr; exact ExtEq.refl _
  | cons step rest ih =>
      rcases step with ⟨rid, l, r⟩
      simp only [traceOk, Bool.and_eq_true] at htr
      exact (stepOk_sound_gs4c F P hP hbP htr.1).trans (ih htr.2)

theorem cs4_bd_upper_7 (F : BirelFrame W) (P : W → Prop) (hP : IsPreUp F P)
    (w : List Op) (hw : ∀ x ∈ w, x ∈ [Op.B, Op.D]) :
    ∃ dst ∈ cs4_bd_words, ExtEq (semWord F P w) (semWord F P dst) := by
  induction w with
  | nil => exact ⟨[], by decide, ExtEq.refl _⟩
  | cons op rest ih =>
      have hrest : ∀ x ∈ rest, x ∈ [Op.B, Op.D] := fun x hx => hw x (List.mem_cons_of_mem op hx)
      rcases ih hrest with ⟨mid, hmid, heq⟩
      have hop : op ∈ [Op.B, Op.D] := hw op List.mem_cons_self
      have htbl : tableOk [0,1,3,4] cs4_bd_words [Op.B, Op.D] cs4_bd_table = true := tables_verified.1
      simp only [tableOk, List.all_eq_true, List.any_eq_true, Bool.and_eq_true, beq_iff_eq, List.contains_iff_mem] at htbl
      rcases htbl mid hmid op hop with ⟨⟨w', op', tr, dst⟩, _, ⟨⟨⟨hw', hop'⟩, hdst⟩, htr⟩⟩
      dsimp only at hw' hop' hdst htr
      have h1 : ExtEq (semWord F P (op :: rest)) (semWord F P (op :: mid)) := semOp_congr F op heq
      have hsub : ∀ x, [0,1,3,4].contains x = true → x ∈ [0,1,2,3,4,5,6,7] := by
        intro x hx; simp at hx ⊢; rcases hx with rfl | rfl | rfl | rfl <;> simp
      have h2 := traceOk_sound_cs4 F P hP [0,1,3,4] hsub htr
      exact ⟨dst, hdst, h1.trans h2⟩

theorem cs4_nb_upper_31 (F : BirelFrame W) (P : W → Prop) (hP : IsPreUp F P)
    (w : List Op) (hw : ∀ x ∈ w, x ∈ [Op.N, Op.B]) :
    ∃ dst ∈ cs4_nb_words, ExtEq (semWord F P w) (semWord F P dst) := by
  induction w with
  | nil => exact ⟨[], by decide, ExtEq.refl _⟩
  | cons op rest ih =>
      rcases ih (fun x hx => hw x (List.mem_cons_of_mem op hx)) with ⟨mid, hmid, heq⟩
      have hop : op ∈ [Op.N, Op.B] := hw op List.mem_cons_self
      have htbl : tableOk [0,2,5,6,7] cs4_nb_words [Op.N, Op.B] cs4_nb_table = true := tables_verified.2.1
      simp only [tableOk, List.all_eq_true, List.any_eq_true, Bool.and_eq_true, beq_iff_eq, List.contains_iff_mem] at htbl
      rcases htbl mid hmid op hop with ⟨⟨w', op', tr, dst⟩, _, ⟨⟨⟨hw', hop'⟩, hdst⟩, htr⟩⟩
      dsimp only at hw' hop' hdst htr
      have h1 := semOp_congr F op heq
      have hsub : ∀ x, [0,2,5,6,7].contains x = true → x ∈ [0,1,2,3,4,5,6,7] := by
        intro x hx; simp at hx ⊢; rcases hx with rfl | rfl | rfl | rfl | rfl <;> simp
      have h2 := traceOk_sound_cs4 F P hP [0,2,5,6,7] hsub htr
      exact ⟨dst, hdst, h1.trans h2⟩

theorem is4_nd_upper_24 (F : IS4Frame W) (P : W → Prop) (hP : IsPreUp F.toBirelFrame P)
    (w : List Op) (hw : ∀ x ∈ w, x ∈ [Op.N, Op.D]) :
    ∃ dst ∈ is4_nd_words, ExtEq (semWord F.toBirelFrame P w) (semWord F.toBirelFrame P dst) := by
  induction w with
  | nil => exact ⟨[], by decide, ExtEq.refl _⟩
  | cons op rest ih =>
      rcases ih (fun x hx => hw x (List.mem_cons_of_mem op hx)) with ⟨mid, hmid, heq⟩
      have hop : op ∈ [Op.N, Op.D] := hw op List.mem_cons_self
      have htbl : tableOk [1,2,10,15,16,17] is4_nd_words [Op.N, Op.D] is4_nd_table = true := tables_verified.2.2.1
      simp only [tableOk, List.all_eq_true, List.any_eq_true, Bool.and_eq_true, beq_iff_eq, List.contains_iff_mem] at htbl
      rcases htbl mid hmid op hop with ⟨⟨w', op', tr, dst⟩, _, ⟨⟨⟨hw', hop'⟩, hdst⟩, htr⟩⟩
      dsimp only at hw' hop' hdst htr
      have h1 := semOp_congr F.toBirelFrame op heq
      have hsub : ∀ x, [1,2,10,15,16,17].contains x = true → [0,1,2,3,4,5,6,7,8,9,10,11,12,15,16,17].contains x = true := by
        intro x hx; simp at hx ⊢; rcases hx with rfl | rfl | rfl | rfl | rfl | rfl <;> decide
      have h2 := traceOk_sound_is4 F P hP [1,2,10,15,16,17] hsub htr
      exact ⟨dst, hdst, h1.trans h2⟩

theorem gs4c_upper_35 (F : GS4cFrame W) (P : W → Prop)
    (hP : IsPreUp F.toBirelFrame P) (hbP : HasBot F.toBirelFrame P)
    (w : List Op) :
    ∃ dst ∈ gs4c_words, ExtEq (semWord F.toBirelFrame P w) (semWord F.toBirelFrame P dst) := by
  induction w with
  | nil => exact ⟨[], by decide, ExtEq.refl _⟩
  | cons op rest ih =>
      rcases ih with ⟨mid, hmid, heq⟩
      have hop : op ∈ [Op.N, Op.B, Op.D] := by cases op <;> simp
      have htbl : tableOk [0,1,2,3,4,8,9,10,11,12,13,14] gs4c_words [Op.N, Op.B, Op.D] gs4c_table = true := tables_verified.2.2.2
      simp only [tableOk, List.all_eq_true, List.any_eq_true, Bool.and_eq_true, beq_iff_eq, List.contains_iff_mem] at htbl
      rcases htbl mid hmid op hop with ⟨⟨w', op', tr, dst⟩, _, ⟨⟨⟨hw', hop'⟩, hdst⟩, htr⟩⟩
      dsimp only at hw' hop' hdst htr
      have h1 := semOp_congr F.toBirelFrame op heq
      have h2 := traceOk_sound_gs4c F P hP hbP htr
      exact ⟨dst, hdst, h1.trans h2⟩

end Semantics

#print axioms cs4_bd_lower_7
#print axioms cs4_nb_lower_31
#print axioms is4_nd_lower_24
#print axioms gs4c_lower_35
#print axioms cs4_bd_upper_7
#print axioms cs4_nb_upper_31
#print axioms is4_nd_upper_24
#print axioms gs4c_upper_35
