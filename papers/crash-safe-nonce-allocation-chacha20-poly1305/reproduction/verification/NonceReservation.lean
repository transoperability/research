import Std

namespace NonceReservation

structure State where
  high : Nat
  next : Nat
  limit : Nat
  used : List Nat

def valid (s : State) : Prop :=
  s.next ≤ s.limit ∧ s.limit ≤ s.high ∧
  (∀ n ∈ s.used, n < s.high ∧ (n < s.next ∨ s.limit ≤ n)) ∧
  s.used.Nodup

def initial : State := ⟨0, 0, 0, []⟩

def reserve (s : State) (size : Nat) : State :=
  ⟨s.high + size, s.high, s.high + size, s.used⟩

def issue (s : State) : State :=
  ⟨s.high, s.next + 1, s.limit, s.next :: s.used⟩

def restart (s : State) : State :=
  ⟨s.high, s.high, s.high, s.used⟩

theorem initial_valid : valid initial := by
  simp [initial, valid]

theorem reserve_valid (s : State) (size : Nat) (h : valid s) :
    valid (reserve s size) := by
  rcases h with ⟨_, _, hall, hdup⟩
  change s.high ≤ s.high + size ∧ s.high + size ≤ s.high + size ∧
    (∀ n ∈ s.used, n < s.high + size ∧ (n < s.high ∨ s.high + size ≤ n)) ∧
    s.used.Nodup
  refine ⟨by omega, Nat.le_refl _, ?_, hdup⟩
  intro n hn
  have hnHigh := (hall n hn).1
  exact ⟨by omega, Or.inl hnHigh⟩

theorem issue_fresh (s : State) (h : valid s) (enabled : s.next < s.limit) :
    s.next ∉ s.used := by
  intro hn
  have hs := (h.2.2.1 s.next hn).2
  omega

theorem issue_valid (s : State) (h : valid s) (enabled : s.next < s.limit) :
    valid (issue s) := by
  have hf := issue_fresh s h enabled
  rcases h with ⟨_, hlimit, hall, hdup⟩
  change s.next + 1 ≤ s.limit ∧ s.limit ≤ s.high ∧
    (∀ n ∈ s.next :: s.used, n < s.high ∧ (n < s.next + 1 ∨ s.limit ≤ n)) ∧
    (s.next :: s.used).Nodup
  refine ⟨by omega, hlimit, ?_, List.nodup_cons.mpr ⟨hf, hdup⟩⟩
  intro n hn
  rcases List.mem_cons.mp hn with hn | hn
  · subst n
    exact ⟨by omega, Or.inl (by omega)⟩
  · rcases hall n hn with ⟨hb, hpos⟩
    exact ⟨hb, hpos.elim (fun x => Or.inl (by omega)) Or.inr⟩

theorem restart_valid (s : State) (h : valid s) : valid (restart s) := by
  rcases h with ⟨_, _, hall, hdup⟩
  change s.high ≤ s.high ∧ s.high ≤ s.high ∧
    (∀ n ∈ s.used, n < s.high ∧ (n < s.high ∨ s.high ≤ n)) ∧ s.used.Nodup
  exact ⟨Nat.le_refl _, Nat.le_refl _, fun n hn => ⟨(hall n hn).1, Or.inl (hall n hn).1⟩, hdup⟩

inductive Reachable (cap : Nat) : State → Prop where
  | start : Reachable cap initial
  | grant {s} (h : Reachable cap s) (size : Nat) (positive : 0 < size)
      (fits : s.high + size ≤ cap) : Reachable cap (reserve s size)
  | spend {s} (h : Reachable cap s) (enabled : s.next < s.limit) :
      Reachable cap (issue s)
  | crash {s} (h : Reachable cap s) : Reachable cap (restart s)

theorem reachable_valid {cap : Nat} {s : State} (h : Reachable cap s) :
    valid s ∧ s.high ≤ cap := by
  induction h with
  | start => exact ⟨initial_valid, Nat.zero_le cap⟩
  | grant _ _ _ fits ih => exact ⟨reserve_valid _ _ ih.1, fits⟩
  | spend _ enabled ih => exact ⟨issue_valid _ ih.1 enabled, ih.2⟩
  | crash _ ih => exact ⟨restart_valid _ ih.1, ih.2⟩

theorem reachable_issue_safe {cap : Nat} {s : State} (h : Reachable cap s)
    (enabled : s.next < s.limit) : s.next ∉ s.used ∧ s.next < cap := by
  have hv := reachable_valid h
  exact ⟨issue_fresh s hv.1 enabled, by
    have hl := hv.1.2.1
    have hc := hv.2
    omega⟩

def radix : Nat := 18446744073709551616

def encode (sender counter : Nat) : Nat := sender * radix + counter

theorem encode_injective (s₁ s₂ c₁ c₂ : Nat)
    (h₁ : c₁ < radix) (h₂ : c₂ < radix)
    (h : encode s₁ c₁ = encode s₂ c₂) : s₁ = s₂ ∧ c₁ = c₂ := by
  unfold encode radix at *
  omega

#print axioms initial_valid
#print axioms reserve_valid
#print axioms issue_fresh
#print axioms issue_valid
#print axioms restart_valid
#print axioms reachable_valid
#print axioms reachable_issue_safe
#print axioms encode_injective
#eval "NONCE_RESERVATION_LEAN_PASS"

end NonceReservation
