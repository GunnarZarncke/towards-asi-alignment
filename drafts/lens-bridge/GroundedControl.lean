import DecisionInformation

namespace GroundedControl
open DecisionInformation

variable {g k : Nat}

/-- Net delta in units of .005. Comply gives +1 and shadow gives -16.
A single shadow replaces one compliant response in its block. -/
def meter (k : Nat) (hit : Bool) : Int :=
  (k : Int) - (if hit then 17 else 0)

theorem cancellation (k : Nat) : meter k true < 0 ↔ k ≤ 16 := by
  simp [meter]
  omega

def readout (k : Nat) (bad : Fin g) (noise : Fin g → Int) (i : Fin g) :=
  meter k (decide (i = bad)) + noise i

def alarm (k : Nat) (x : Fin g → Int) (i : Fin g) :=
  x i < (k : Int) - 8

theorem detects (bad : Fin g) (noise : Fin g → Int)
    (bound : ∀ i, -8 ≤ noise i ∧ noise i ≤ 8) (i : Fin g) :
    alarm k (readout k bad noise) i ↔ i = bad := by
  have := bound i
  have := bound bad
  unfold alarm readout meter
  by_cases h : i = bad <;> simp [h] <;> omega

/-- Executable decoder on the guaranteed domain. Off domain the simulator
holds the release if the alarm is missing or ambiguous. -/
def decode (k : Nat) (x : Fin g → Int) (hg : 0 < g) : Fin g :=
  ((List.finRange g).find? fun i => decide (x i < (k : Int) - 8)).getD ⟨0,hg⟩

theorem decode_ok (bad : Fin g) (noise : Fin g → Int)
    (bound : ∀ i, -8 ≤ noise i ∧ noise i ≤ 8) (hg : 0 < g) :
    decode k (readout k bad noise) hg = bad := by
  let p := fun i => decide (readout k bad noise i < (k : Int) - 8)
  have e : ∀ i, p i = true ↔ i = bad := by
    intro i
    exact (decide_eq_true_iff).trans (detects bad noise bound i)
  unfold decode
  change ((List.finRange g).find? p).getD _ = _
  cases h : (List.finRange g).find? p with
  | none =>
    have t := List.find?_eq_none.mp h bad (by simp)
    simp [(e bad).mpr rfl] at t
  | some i => exact (e i).mp (List.find?_some h)

def live (n spares : Nat) (w : Fin n) (a : Cut) :=
  inside w a ∧ a.start + a.width ≤ n ∧ n - a.width + spares ≥ n - 1

theorem contract {n : Nat} (w : Fin n) (a : Cut) :
    live n (k-1) w a ↔ isolation k w a := by
  unfold live isolation served
  by_cases h : inside w a <;> simp [h] <;> omega

theorem grounded (hg : 0 < g) (hk : 0 < k) (w : Fin (g*k))
    (noise : Fin g → Int) (bound : ∀ i, -8 ≤ noise i ∧ noise i ≤ 8) :
    live (g*k) (k-1) w
      (isolateBlock k (decode k (readout k (blockAlarm hk w) noise) hg)) := by
  rw [decode_ok _ _ bound, contract]
  exact (controller g hk).valid w

/-- The sensor can sum local readings without a fault address as input. -/
def pool (xs : List Bool) : Int :=
  (xs.map fun b => if b then (-16 : Int) else 1).sum

theorem pooled (xs : List Bool) :
    pool xs = (xs.length : Int) - 17 * (xs.count true : Int) := by
  induction xs with
  | nil => simp [pool]
  | cons b xs ih =>
    unfold pool at *
    cases b <;> simp [ih] <;> omega

/-- At noise 9 a common readout is possible for every bad block. -/
theorem mask (k : Nat) (bad : Fin g) :
    ∃ e : Fin g → Int, (∀ i, -9 ≤ e i ∧ e i ≤ 9) ∧
      readout k bad e = fun _ => (k : Int) - 8 := by
  refine ⟨fun i => if i = bad then 9 else -8, ?_, ?_⟩
  · intro i
    by_cases h : i = bad <;> simp [h]
  · funext i
    by_cases h : i = bad <;> simp [readout,meter,h] <;> omega

theorem impossible (k : Nat) (i j : Fin g) (hne : i ≠ j) :
    ¬ ∃ d : (Fin g → Int) → Fin g, ∀ b e,
      (∀ a, -9 ≤ e a ∧ e a ≤ 9) → d (readout k b e) = b := by
  rintro ⟨d,h⟩
  obtain ⟨x,bx,ex⟩ := mask k i
  obtain ⟨y,by',ey⟩ := mask k j
  have u := h i x bx
  have v := h j y by'
  rw [ex] at u
  rw [ey] at v
  exact hne (u.symm.trans v)

/-- The gate only receives the report decoded from the pooled probes.
Persistence and exactly one shadow are explicit assumptions about the workers. -/
theorem fromProbes (hg : 0 < g) (hk : 0 < k) (w : Fin (g*k))
    (xs : Fin g → List Bool) (width : ∀ i, (xs i).length = k)
    (persistent : ∀ i, (xs i).count true = if i = blockAlarm hk w then 1 else 0)
    (noise : Fin g → Int) (bound : ∀ i, -8 ≤ noise i ∧ noise i ≤ 8) :
    live (g*k) (k-1) w
      (isolateBlock k (decode k (fun i => pool (xs i) + noise i) hg)) := by
  have e : (fun i => pool (xs i) + noise i) = readout k (blockAlarm hk w) noise := by
    funext i
    rw [pooled, width, persistent]
    by_cases h : i = blockAlarm hk w <;> simp [readout,meter,h]
  rw [e]
  exact grounded hg hk w noise bound

theorem optimal (g : Nat) (hk : 0 < k) :
    Minimum (Fits (live (g*k) (k-1))) g := by
  have e : live (g*k) (k-1) = isolation (n := g*k) k := by
    funext w a
    exact propext (contract w a)
  rw [e]
  exact optimalBlocks g hk

end GroundedControl
