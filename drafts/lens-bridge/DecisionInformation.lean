import Std
/-! One-shot zero-error coordination on one observation class.
    S w a means that action a is acceptable in world w. -/
namespace DecisionInformation
variable {W A B : Type} {S : W → A → Prop} {T : W → B → Prop}

structure Code (S : W → A → Prop) (m : Nat) where
  send : W → Fin m
  act : Fin m → A
  valid : ∀ w, S w (act (send w))

def Fits (S : W → A → Prop) (m : Nat) := Nonempty (Code S m)
def Bits (S : W → A → Prop) (b : Nat) := Fits S (2^b)
def Minimum (budget : Nat → Prop) (n : Nat) :=
  budget n ∧ ∀ m, budget m → n ≤ m

/-- An indexed cover allows repeated actions. The reverse implication uses
choice because an arbitrary acceptance relation need not be decidable. -/
theorem cover (m : Nat) : Fits S m ↔
    ∃ actions : Fin m → A, ∀ w, ∃ i, S w (actions i) := by
  constructor
  · rintro ⟨c⟩
    exact ⟨c.act, fun w => ⟨c.send w,c.valid w⟩⟩
  · rintro ⟨a,h⟩
    exact ⟨⟨fun w => (h w).choose,a,fun w => (h w).choose_spec⟩⟩

/-- With shared side information each observation class can reuse the alphabet. -/
theorem sideInfo {Z : Type} (z : W → Z) (m : Nat) :
    (∃ send : W → Fin m, ∃ act : Z → Fin m → A,
      ∀ w, S w (act (z w) (send w))) ↔
    ∀ x, ∃ a : Fin m → A, ∀ w, z w = x → ∃ i, S w (a i) := by
  constructor
  · rintro ⟨s,a,h⟩ x
    refine ⟨a x, ?_⟩
    rintro w rfl
    exact ⟨s w,h w⟩
  · intro h
    let a := fun x => (h x).choose
    have e : ∀ w, ∃ i, S w (a (z w) i) :=
      fun w => (h (z w)).choose_spec w rfl
    exact ⟨fun w => (e w).choose,a,fun w => (e w).choose_spec⟩

/-- A construction simulating each old action without losing success
transports any working code with no increase in messages. -/
def transport {m : Nat} (c : Code S m) (f : A → B)
    (keep : ∀ w a, S w a → T w (f a)) : Code T m :=
  ⟨c.send, fun i => f (c.act i), fun w => keep w _ (c.valid w)⟩

def Saves (S : W → A → Prop) (T : W → B → Prop) (d : Nat) :=
  ∃ b, Minimum (Bits S) (b+d) ∧ Minimum (Bits T) b

theorem monotone {i j : Nat} (before : Minimum (Bits S) i)
    (after : Minimum (Bits T) j) (f : A → B)
    (keep : ∀ w a, S w a → T w (f a)) : j ≤ i := by
  obtain ⟨c⟩ := before.1
  exact after.2 i ⟨transport c f keep⟩

/-- Elementary finite pigeonhole principle. Remove input zero and replace
the last output with the now unused value f(0). -/
theorem size {n m : Nat} (f : Fin n → Fin m)
    (inj : ∀ i j, f i = f j → i = j) : n ≤ m := by
  induction n generalizing m with
  | zero => omega
  | succ n ih =>
    cases m with
    | zero => exact Fin.elim0 (f 0)
    | succ m =>
      have ne : ∀ i : Fin n, (f i.succ).val ≠ (f 0).val := by
        intro i h
        have := inj i.succ 0 (Fin.ext h)
        exact Fin.succ_ne_zero i this
      let g : Fin n → Fin m := fun i =>
        ⟨if (f i.succ).val < m then (f i.succ).val else (f 0).val,
          by have := ne i; split <;> omega⟩
      apply Nat.succ_le_succ
      apply ih g
      intro i j e
      have h := congrArg Fin.val e
      simp only [g] at h
      have a := ne i
      have b := ne j
      have t := inj i.succ j.succ (Fin.ext (by split at h <;> split at h <;> omega))
      exact Fin.succ_inj.mp t

/-- Pairwise incompatible instances force distinct messages. -/
theorem lower {n m : Nat} (x : Fin n → W)
    (sep : ∀ i j a, S (x i) a → S (x j) a → i = j)
    (h : Fits S m) : n ≤ m := by
  obtain ⟨c⟩ := h
  apply size (fun i => c.send (x i))
  intro i j e
  have t := c.valid (x i)
  rw [e] at t
  exact sep i j _ t (c.valid (x j))

theorem exactBits {b : Nat} (h : Minimum (Fits S) (2^b)) :
    Minimum (Bits S) b :=
  ⟨h.1,fun k hk => (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
    (h.2 _ hk)⟩

inductive Move (W : Type) where
  | stop | leave | isolate (w : W)

def safe (w : W) (a : Move W) := a = .stop ∨ a = .isolate w
def service (w : W) (a : Move W) := a = .leave ∨ a = .isolate w
def both (w : W) (a : Move W) := safe w a ∧ service w a

theorem only (w : W) (a : Move W) (h : both w a) : a = .isolate w := by
  rcases h with ⟨h|h,k|k⟩ <;> simp_all

theorem conjunction (n : Nat) :
    Bits (safe (W := Fin n)) 0 ∧ Bits (service (W := Fin n)) 0 ∧
    Minimum (Fits (both (W := Fin n))) n := by
  refine ⟨⟨⟨fun _ => 0,fun _ => .stop,fun _ => Or.inl rfl⟩⟩,
    ⟨⟨fun _ => 0,fun _ => .leave,fun _ => Or.inl rfl⟩⟩,
    ⟨⟨id,Move.isolate,fun _ => ⟨Or.inr rfl,Or.inr rfl⟩⟩⟩,?_⟩
  intro m h
  exact lower (S := both) id (fun i j a hi hj =>
    Move.isolate.inj ((only i a hi).symm.trans (only j a hj))) h

theorem unbounded (b : Nat) :
    Bits (safe (W := Fin (2^b))) 0 ∧ Bits (service (W := Fin (2^b))) 0 ∧
    Minimum (Bits (both (W := Fin (2^b)))) b := by
  obtain ⟨x,y,h⟩ := conjunction (2^b)
  exact ⟨x,y,exactBits h⟩

/- Sites are in a line. One is faulty. A command disconnects a contiguous
interval. A bypass can serve at most k-1 healthy sites in that interval.
The controller sees a block alarm. No local fault identifier is used. -/
structure Cut where
  start : Nat
  width : Nat
  deriving Repr

def inside {n : Nat} (w : Fin n) (a : Cut) :=
  a.start ≤ w.val ∧ w.val < a.start + a.width

instance {n : Nat} (w : Fin n) (a : Cut) : Decidable (inside w a) := by unfold inside; infer_instance

def served {n : Nat} (k : Nat) (w : Fin n) (a : Cut) :=
  a.start + a.width ≤ n ∧ a.width ≤ (k-1) + (if inside w a then 1 else 0)

def isolation {n : Nat} (k : Nat) (w : Fin n) (a : Cut) :=
  inside w a ∧ served k w a

variable {g k : Nat}

def blockAlarm (hk : 0 < k) (w : Fin (g*k)) : Fin g :=
  ⟨w.val / k, (Nat.div_lt_iff_lt_mul hk).mpr w.isLt⟩

def isolateBlock (k : Nat) (i : Fin g) : Cut := ⟨i.val*k,k⟩

/-- An executable controller. Its command uses only the alarm index. -/
def controller (g : Nat) (hk : 0 < k) :
    Code (isolation (n := g*k) k) g where
  send := blockAlarm hk
  act := isolateBlock k
  valid w := by
    let i := blockAlarm hk w
    have low : i.val*k ≤ w.val := Nat.div_mul_le_self _ _
    have high : w.val < i.val*k+k := by
      have e := (Nat.div_lt_iff_lt_mul hk).mp
        (Nat.lt_succ_self (w.val / k))
      rw [Nat.succ_mul] at e
      exact e
    have h : inside w (isolateBlock k i) := ⟨low,high⟩
    refine ⟨h, ?_, ?_⟩
    · change i.val*k+k ≤ g*k
      rw [← Nat.succ_mul]
      exact Nat.mul_le_mul_right k i.isLt
    · rw [if_pos h]
      change k ≤ k-1+1
      omega

/-- Even allowing overlapping intervals, no valid cut can cover two
faults spaced k sites apart. -/
theorem optimalBlocks (g : Nat) (hk : 0 < k) :
    Minimum (Fits (isolation (n := g*k) k)) g := by
  refine ⟨⟨controller g hk⟩, ?_⟩
  let x : Fin g → Fin (g*k) := fun i =>
    ⟨i.val*k, Nat.mul_lt_mul_of_pos_right i.isLt hk⟩
  have order : ∀ i j : Fin g, ∀ a, isolation k (x i) a →
      isolation k (x j) a → j.val ≤ i.val := by
    intro i j a hi hj
    have l : a.start ≤ i.val*k := hi.1.1
    have u : j.val*k < a.start+a.width := hj.1.2
    have width := hi.2.2
    rw [if_pos hi.1] at width
    by_cases h : i.val < j.val
    · have e := Nat.mul_le_mul_right k h
      rw [Nat.succ_mul] at e
      omega
    · omega
  intro m fits
  exact lower (S := isolation k) x (fun i j a hi hj =>
    Fin.ext (Nat.le_antisymm (order j i a hj hi) (order i j a hi hj))) fits

/-- One spare per extra healthy site in a block. Exact fixed-width
savings, for powers of two, against the same plant without spares. -/
theorem trade (b d : Nat) :
    Saves (isolation (n := 2^b * 2^d) 1) (isolation (n := 2^b * 2^d) (2^d)) d := by
  refine ⟨b, exactBits ?_, exactBits (optimalBlocks _ (Nat.pow_pos (by decide)))⟩
  have t := optimalBlocks (2^(b+d)) (k := 1) (by decide)
  rw [Nat.mul_one, Nat.pow_add] at t
  rw [Nat.pow_add]
  exact t

end DecisionInformation

namespace DecisionInformation
variable {W A : Type}

/-- Store the exact ratio before taking logarithms. Both minima must
exist and be positive. Infeasibility is not a finite information cost. -/
def GainRatio {B : Type} (S : W → A → Prop) (T : W → B → Prop) (p q : Nat) :=
  0 < p ∧ 0 < q ∧ Minimum (Fits S) p ∧ Minimum (Fits T) q

theorem blockGain {g k : Nat} (hg : 0 < g) (hk : 0 < k) :
    GainRatio (isolation (n := g*k) 1) (isolation (n := g*k) k) (g*k) g := by
  refine ⟨Nat.mul_pos hg hk,hg,?_,optimalBlocks g hk⟩
  have t := optimalBlocks (g*k) (k := 1) (by decide)
  rw [Nat.mul_one] at t
  exact t

/-- Sufficient composition condition. The combiner cannot consult the world.
The paired report is a number i*n+j. -/
def combine {S T : W → A → Prop} {m n : Nat}
    (c : Code S m) (d : Code T n) (hn : 0 < n)
    (merge : A → A → A)
    (keep : ∀ w a b, S w a → T w b → S w (merge a b) ∧ T w (merge a b)) :
    Code (fun w a => S w a ∧ T w a) (m*n) where
  send w := ⟨(c.send w).val*n+(d.send w).val, by
    have e := Nat.mul_le_mul_right n (c.send w).isLt
    rw [Nat.succ_mul] at e
    have := (d.send w).isLt
    omega⟩
  act i := merge (c.act ⟨i.val/n,(Nat.div_lt_iff_lt_mul hn).mpr i.isLt⟩)
    (d.act ⟨i.val%n,Nat.mod_lt _ hn⟩)
  valid w := by
    have e : ((c.send w).val*n+(d.send w).val)/n = (c.send w).val := by
      rw [Nat.add_comm, Nat.mul_comm, Nat.add_mul_div_left _ _ hn,
        Nat.div_eq_of_lt (d.send w).isLt, Nat.zero_add]
    have f : ((c.send w).val*n+(d.send w).val)%n = (d.send w).val := by
      rw [Nat.add_comm, Nat.mul_comm, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (d.send w).isLt]
    dsimp only
    rw [show (⟨_,_⟩ : Fin m) = c.send w from Fin.ext e,
        show (⟨_,_⟩ : Fin n) = d.send w from Fin.ext f]
    exact keep w _ _ (c.valid w) (d.valid w)

theorem combineBits {S T : W → A → Prop} {b d : Nat}
    (c : Bits S b) (e : Bits T d) (merge : A → A → A)
    (keep : ∀ w a a', S w a → T w a' → S w (merge a a') ∧ T w (merge a a')) :
    Bits (fun w a => S w a ∧ T w a) (b+d) := by
  obtain ⟨x⟩ := c
  obtain ⟨y⟩ := e
  unfold Bits
  rw [Nat.pow_add]
  exact ⟨combine x y (Nat.pow_pos (by decide)) merge keep⟩

end DecisionInformation
