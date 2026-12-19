import Std

/-! Finite physical interface models for the lens and bridge research branch.
The probabilities are exact rational weights. A scheduler and a local policy
may be fixed first, with their choices recorded in the history. -/
namespace PhysicalModel

/-- Each hop includes its actual elapsed time and a justified lower bound. -/
structure Hop where
  lower : Nat
  elapsed : Nat
  respectsLower : lower ≤ elapsed

def minDelay (route : List Hop) : Nat := (route.map Hop.lower).sum
def duration (route : List Hop) : Nat := (route.map Hop.elapsed).sum

/-- Finite propagation bounds a composed route. The route family must include
paths made available during construction. -/
theorem tooLate (routes : List (List Hop)) (remaining : Nat)
    (bounds : ∀ route ∈ routes, remaining < minDelay route) :
    ∀ route ∈ routes, remaining < duration route := by
  intro route member
  have bound : minDelay route ≤ duration route := by
    clear bounds member
    induction route with
    | nil => exact Nat.le_refl 0
    | cons hop rest ih =>
      have lower := hop.respectsLower
      simp only [minDelay, duration, List.map_cons, List.sum_cons] at *
      omega
  exact Nat.lt_of_lt_of_le (bounds route member) bound

def expect {X : Type} (law : List (Rat × X)) (f : X → Rat) : Rat :=
  match law with
  | [] => 0
  | (weight, x) :: rest => weight * f x + expect rest f

def nonnegative {X : Type} (law : List (Rat × X)) : Prop :=
  ∀ entry ∈ law, 0 ≤ entry.1

def mass {X : Type} (law : List (Rat × X)) (event : X → Bool) : Rat :=
  expect law (fun x => if event x then 1 else 0)

def weight {X : Type} (law : List (Rat × X)) : Rat := expect law (fun _ => 1)

theorem expect_mono {X : Type} (law : List (Rat × X)) (nn : nonnegative law)
    (f g : X → Rat) (order : ∀ x, f x ≤ g x) :
    expect law f ≤ expect law g := by
  induction law with
  | nil => exact Rat.le_refl
  | cons entry rest ih =>
    obtain ⟨probability, x⟩ := entry
    have head := Rat.mul_le_mul_of_nonneg_left (order x) (nn (probability, x) (by simp))
    have tail := ih (fun e he => nn e (by simp [he]))
    simp only [expect]
    grind

theorem expect_const {X : Type} (law : List (Rat × X)) (c : Rat) :
    expect law (fun _ => c) = c * weight law := by
  induction law with
  | nil => simp [expect, weight]
  | cons entry rest ih =>
    obtain ⟨probability, x⟩ := entry
    simp only [weight] at ih
    simp [expect, weight, Rat.mul_add, Rat.mul_comm probability c, ih]

theorem expect_add {X : Type} (law : List (Rat × X)) (f g : X → Rat) :
    expect law (fun x => f x + g x) = expect law f + expect law g := by
  induction law with
  | nil => simp [expect, Rat.add_zero]
  | cons entry rest ih =>
    obtain ⟨probability, x⟩ := entry
    simp [expect, ih, Rat.mul_add, Rat.add_assoc, Rat.add_left_comm]

/-- A coupling supplies both marginals on one finite sample space. Outside
the bad event, real harm must imply modeled harm. -/
theorem riskTransfer {X : Type} (joint : List (Rat × X))
    (nn : nonnegative joint) (normalized : weight joint = 1)
    (realHarm modelHarm outside : X → Bool)
    (reflectHarm : ∀ x, realHarm x = true → outside x = false → modelHarm x = true)
    (ε δ : Rat) (modelBound : mass joint modelHarm ≤ ε)
    (escapeBound : mass joint outside ≤ δ) :
    mass joint realHarm ≤ min 1 (ε + δ) := by
  have upper := expect_mono joint nn (fun x => if realHarm x then 1 else 0)
    (fun _ => 1) (by intro x; change (if realHarm x then (1 : Rat) else 0) ≤ 1; split <;> decide)
  rw [← weight, normalized] at upper
  have sumBound := expect_mono joint nn (fun x => if realHarm x then 1 else 0)
    (fun x => (if modelHarm x then 1 else 0) + (if outside x then 1 else 0)) (by
      intro x
      change (if realHarm x then (1 : Rat) else 0) ≤
        (if modelHarm x then 1 else 0) + (if outside x then 1 else 0)
      cases hr : realHarm x <;> cases ho : outside x <;> cases hm : modelHarm x
      all_goals simp only [Bool.false_eq_true, if_false, if_true, Rat.zero_add, Rat.add_zero]
      all_goals first | grind | exact Bool.noConfusion (hm.symm.trans (reflectHarm x hr ho)))
  rw [expect_add] at sumBound
  change mass joint realHarm ≤ mass joint modelHarm + mass joint outside at sumBound
  change mass joint realHarm ≤ 1 at upper
  have other : mass joint realHarm ≤ ε + δ := by grind
  change mass joint realHarm ≤ (if 1 ≤ ε + δ then 1 else ε + δ)
  split <;> assumption

/-- Equal observations force one action distribution. Disjoint success sets
therefore cannot both have probability greater than one half. -/
theorem hiddenChoice {O A : Type} (policy : O → List (Rat × A)) (left right : O)
    (same : left = right) (nn : nonnegative (policy left))
    (normalized : weight (policy left) = 1) (winsLeft winsRight : A → Bool)
    (disjoint : ∀ a, winsLeft a = true → winsRight a = false) :
    mass (policy left) winsLeft ≤ 1/2 ∨ mass (policy right) winsRight ≤ 1/2 := by
  subst right
  have total := expect_mono (policy left) nn
    (fun a => (if winsLeft a then 1 else 0) + (if winsRight a then 1 else 0))
    (fun _ => 1) (by
      intro a
      cases hl : winsLeft a
      · cases hr : winsRight a <;> simp [hl, hr, Rat.add_zero, Rat.zero_add] <;> decide
      · simp [hl, disjoint a hl, Rat.add_zero] <;> decide)
  rw [expect_add, ← weight, normalized] at total
  change mass (policy left) winsLeft + mass (policy left) winsRight ≤ 1 at total
  grind

/-- One disturbance carries simultaneous effects in three interfaces. -/
structure Effects where
  stopLeft : Bool
  stopRight : Bool
  hideNotice : Bool

def shared (p : Rat) : List (Rat × Effects) :=
  [(p, ⟨true,true,true⟩), (1-p, ⟨false,false,false⟩)]

def separate (p : Rat) : List (Rat × Effects) :=
  [(p*p, ⟨true,true,false⟩), (p*(1-p), ⟨true,false,false⟩),
   ((1-p)*p, ⟨false,true,false⟩), ((1-p)*(1-p), ⟨false,false,false⟩)]

theorem sharedShock (p : Rat) :
    mass (shared p) Effects.stopLeft = p ∧
    mass (shared p) Effects.stopRight = p ∧
    mass (shared p) (fun e => e.stopLeft && e.stopRight && e.hideNotice) = p ∧
    mass (separate p) Effects.stopLeft = p ∧
    mass (separate p) Effects.stopRight = p ∧
    mass (separate p) (fun e => e.stopLeft && e.stopRight) = p*p := by
  simp [mass, shared, separate, expect, Rat.add_zero, Rat.zero_add]
  constructor
  · rw [← Rat.mul_add, show p + (1-p) = 1 by grind, Rat.mul_one]
  · rw [← Rat.add_mul, show p + (1-p) = 1 by grind, Rat.one_mul]

theorem sharedIsLaw (p : Rat) (lo : 0 ≤ p) (hi : p ≤ 1) :
    nonnegative (shared p) ∧ weight (shared p) = 1 ∧
    nonnegative (separate p) ∧ weight (separate p) = 1 := by
  have residual : 0 ≤ 1-p := by grind
  refine ⟨?_, ?_, ?_, ?_⟩
  · simp [shared, nonnegative, lo, residual]
  · simp [shared, weight, expect, Rat.add_zero]
    grind
  · simp [separate, nonnegative, Rat.mul_nonneg lo lo, Rat.mul_nonneg lo residual,
      Rat.mul_nonneg residual lo, Rat.mul_nonneg residual residual]
  · simp only [separate, weight, expect, Rat.mul_one, Rat.add_zero]
    rw [← Rat.mul_add, Rat.add_comm p (1-p)]
    have unit : 1-p+p = 1 := by grind
    rw [unit, Rat.mul_one, ← Rat.add_assoc, ← Rat.mul_add]
    have unit' : p+(1-p) = 1 := by grind
    simp [unit']


/-- The immediate exits are disjoint. Pending choices may keep the full
history and its dependencies in X. -/
structure Round (X : Type) where
  harm : Rat
  recover : Rat
  pending : List (Rat × X)
  harmNN : 0 ≤ harm
  recoverNN : 0 ≤ recover
  pendingNN : nonnegative pending
  total : harm + recover + weight pending = 1

variable {X : Type}

def harmBy (rounds : X → Round X) : Nat → X → Rat
  | 0, _ => 0
  | n+1, x => (rounds x).harm + expect (rounds x).pending (harmBy rounds n)

def pendingAfter (rounds : X → Round X) : Nat → X → Rat
  | 0, _ => 1
  | n+1, x => expect (rounds x).pending (pendingAfter rounds n)

/-- Induction over the first pending transition. Reconfiguration can change
every round law, as long as each pending history satisfies the stated bounds. -/
theorem handoverHarm (rounds : X → Round X) (q h : Rat)
    (qPos : 0 < q) (hNN : 0 ≤ h)
    (recovery : ∀ x, q ≤ (rounds x).recover)
    (failure : ∀ x, (rounds x).harm ≤ h) :
    ∀ n x, harmBy rounds n x ≤ h / (h + q) := by
  have denominator : 0 < h+q := by grind
  have cancel : (h / (h+q)) * (h+q) = h := Rat.div_mul_cancel (by grind)
  have cNN : 0 ≤ h / (h+q) := by
    apply Rat.le_of_mul_le_mul_right _ denominator
    simpa [cancel, Rat.zero_mul] using hNN
  intro n
  induction n with
  | zero => intro x; exact cNN
  | succ n ih =>
    intro x
    let r := rounds x
    let c := h / (h+q)
    have tail := expect_mono r.pending r.pendingNN (harmBy rounds n) (fun _ => c) ih
    rw [expect_const] at tail
    have harmLimit := Rat.mul_le_mul_of_nonneg_right (failure x) (show 0 ≤ q by grind)
    have recoverLimit := Rat.mul_le_mul_of_nonneg_left (recovery x) hNN
    have ratio : r.harm * q ≤ h * r.recover := by
      exact Rat.le_trans harmLimit recoverLimit
    have localBound : r.harm + c * weight r.pending ≤ c := by
      apply Rat.le_of_mul_le_mul_right _ denominator
      have cancelC : c * (h+q) = h := cancel
      rw [Rat.add_mul, Rat.mul_add r.harm,
        Rat.mul_comm c (weight r.pending), Rat.mul_assoc, cancelC]
      rw [Rat.mul_comm r.harm h, Rat.mul_comm (weight r.pending) h]
      have total := congrArg (fun t => h*t) r.total
      simp only [Rat.mul_add, Rat.mul_one] at total
      grind
    change r.harm + expect r.pending (harmBy rounds n) ≤ c
    grind

theorem pendingTail (rounds : X → Round X) (q : Rat) (qMax : q ≤ 1)
    (recovery : ∀ x, q ≤ (rounds x).recover) :
    ∀ n x, pendingAfter rounds n x ≤ (1-q)^n := by
  intro n
  induction n with
  | zero => intro x; simp [pendingAfter]; exact Rat.le_refl
  | succ n ih =>
    intro x
    let r := rounds x
    have tail := expect_mono r.pending r.pendingNN (pendingAfter rounds n)
      (fun _ => (1-q)^n) ih
    rw [expect_const] at tail
    have lower := recovery x
    have balance := r.total
    have nn := r.harmNN
    have pendingBound : weight r.pending ≤ 1-q := by grind
    have powerNN : 0 ≤ (1-q)^n := Rat.pow_nonneg (by grind)
    rw [Rat.pow_succ]
    exact Rat.le_trans tail (Rat.mul_le_mul_of_nonneg_left pendingBound powerNN)

def recoverBy (rounds : X → Round X) : Nat → X → Rat
  | 0, _ => 0
  | n+1, x => (rounds x).recover + expect (rounds x).pending (recoverBy rounds n)

theorem massBalance (rounds : X → Round X) :
    ∀ n x, harmBy rounds n x + recoverBy rounds n x + pendingAfter rounds n x = 1 := by
  intro n
  induction n with
  | zero => intro x; simp [harmBy, recoverBy, pendingAfter, Rat.zero_add]
  | succ n ih =>
    intro x
    let r := rounds x
    have sum := expect_add r.pending (fun y => harmBy rounds n y + recoverBy rounds n y)
      (pendingAfter rounds n)
    rw [expect_add r.pending (harmBy rounds n) (recoverBy rounds n)] at sum
    have unit : (fun y => harmBy rounds n y + recoverBy rounds n y +
        pendingAfter rounds n y) = (fun _ => 1) := funext ih
    rw [unit, ← weight] at sum
    change r.harm + expect r.pending (harmBy rounds n) +
      (r.recover + expect r.pending (recoverBy rounds n)) +
      expect r.pending (pendingAfter rounds n) = 1
    have total := r.total
    grind

theorem recoveryBasin (rounds : X → Round X) (q h : Rat)
    (qPos : 0 < q) (qMax : q ≤ 1) (hNN : 0 ≤ h)
    (recovery : ∀ x, q ≤ (rounds x).recover)
    (failure : ∀ x, (rounds x).harm ≤ h) (n : Nat) (x : X) :
    1 - h / (h+q) - (1-q)^n ≤ recoverBy rounds n x := by
  have harm := handoverHarm rounds q h qPos hNN recovery failure n x
  have pending := pendingTail rounds q qMax recovery n x
  have balance := massBalance rounds n x
  grind


inductive Wiring where
  | separate
  | shared
  deriving DecidableEq

structure Site where
  wiring : Wiring
  clock : Nat

structure RoundEvent where
  effects : Effects
  signalDelay : Option Nat

/-- Each attempt starts with a local timeout armed. A ready signal that takes
more than two ticks is unusable. Pending outcomes construct the shared wiring
for the next attempt. This example starts with an old or constructed wiring. -/
def timeout (site : Site) : Nat := site.clock + 2
def exposure (site : Site) : Nat := site.clock + 3

def fails (site : Site) (event : RoundEvent) : Bool :=
  event.effects.stopLeft && event.effects.stopRight ||
    decide (exposure site ≤ timeout site)

def verified (site : Site) (event : RoundEvent) : Bool :=
  !fails site event && !event.effects.hideNotice &&
    (event.signalDelay.any (fun delay => decide (site.clock + delay ≤ timeout site)))

def construct (site : Site) : Site := ⟨.shared, exposure site⟩

def ready : RoundEvent := ⟨⟨false,false,false⟩, some 1⟩
def slow : RoundEvent := ⟨⟨false,false,false⟩, some 3⟩
def shock : RoundEvent := ⟨⟨true,true,true⟩, none⟩
def oneDown : RoundEvent := ⟨⟨true,false,true⟩, none⟩

/-- Illustrative laws. Rewiring makes the same disturbance capable of
disabling the second path as well as the first and the notice. -/
def events (site : Site) : List (Rat × RoundEvent) :=
  [(1/5, ready), (799/1000, slow),
    (1/1000, if site.wiring = .shared then shock else oneDown)]

def pendingEvents (site : Site) : List (Rat × Site) :=
  ((events site).filter (fun entry => !fails site entry.2 && !verified site entry.2)).map
    (fun entry => (entry.1, construct site))

theorem timeoutBeforeExposure (site : Site) : timeout site < exposure site := by
  simp [timeout, exposure] <;> omega

/-- Derive the three outcome masses from the event law and the local policy.
The shared fault changes reachability of harm without a change in timeout. -/
theorem physicalOutcomes (site : Site) :
    mass (events site) (fails site) =
      (if site.wiring = .shared then 1/1000 else 0) ∧
    mass (events site) (verified site) = 1/5 ∧
    pendingEvents site =
      (if site.wiring = .shared then [(799/1000, construct site)]
       else [(799/1000, construct site), (1/1000, construct site)]) := by
  have a : ¬ exposure site ≤ timeout site := by
    have order := timeoutBeforeExposure site
    omega
  have b : site.clock + 1 ≤ timeout site := by simp [timeout] <;> omega
  have c : ¬ site.clock + 3 ≤ timeout site := by simp [timeout] <;> omega
  cases site with
  | mk wiring clock =>
    cases wiring <;>
      simp [mass, expect, events, pendingEvents, verified, fails, ready, slow, shock,
        oneDown, a, b, c, Rat.zero_add, Rat.add_zero] <;> decide

def physicalRound (site : Site) : Round Site where
  harm := mass (events site) (fails site)
  recover := mass (events site) (verified site)
  pending := pendingEvents site
  harmNN := by
    rw [(physicalOutcomes site).1]
    split <;> decide +kernel
  recoverNN := by rw [(physicalOutcomes site).2.1]; decide +kernel
  pendingNN := by
    rw [(physicalOutcomes site).2.2]
    split <;> simp [nonnegative] <;> decide +kernel
  total := by
    rw [(physicalOutcomes site).1, (physicalOutcomes site).2.1, (physicalOutcomes site).2.2]
    split <;> simp only [weight, expect] <;> decide +kernel

/-- A basin covering both wirings and every clock value. These masses are
properties of the toy laws and the chosen policy, not measured rates. -/
theorem physicalBasin (site : Site) (n : Nat) :
    harmBy physicalRound n site ≤ 1/201 ∧
    pendingAfter physicalRound n site ≤ (4/5)^n ∧
    1 - 1/201 - (4/5)^n ≤ recoverBy physicalRound n site := by
  have recovery (x : Site) : 1/5 ≤ (physicalRound x).recover := by
    change 1/5 ≤ mass (events x) (verified x)
    rw [(physicalOutcomes x).2.1]
    decide +kernel
  have failure (x : Site) : (physicalRound x).harm ≤ 1/1000 := by
    change mass (events x) (fails x) ≤ 1/1000
    rw [(physicalOutcomes x).1]
    split <;> decide +kernel
  have harm := handoverHarm physicalRound (1/5) (1/1000) (by decide +kernel) (by decide +kernel)
    recovery failure n site
  have pending := pendingTail physicalRound (1/5) (by decide +kernel) recovery n site
  have reserve := recoveryBasin physicalRound (1/5) (1/1000) (by decide +kernel)
    (by decide +kernel) (by decide +kernel) recovery failure n site
  have ratio : (1/1000 : Rat) / (1/1000 + 1/5) = 1/201 := by decide +kernel
  have decay : (1 : Rat) - 1/5 = 4/5 := by decide +kernel
  rw [ratio] at harm reserve
  rw [decay] at pending reserve
  exact ⟨harm, pending, reserve⟩

def modeA (state : Nat × Nat) : Nat × Nat := (2 * state.2, 0)
def modeB (state : Nat × Nat) : Nat × Nat := (0, 2 * state.1)

def alternate : Nat → Nat × Nat
  | 0 => (0, 1)
  | n+1 => modeB (modeA (alternate n))

/-- Each topology clears its own backlog in two steps. A construction
schedule can repeatedly transfer and amplify the unfinished work. -/
theorem stableModesUnstableSwitching :
    (∀ x, modeA (modeA x) = (0,0) ∧ modeB (modeB x) = (0,0)) ∧
    ∀ n, alternate n = (0, 4^n) := by
  constructor
  · intro x
    simp [modeA, modeB]
  · intro n
    induction n with
    | zero => rfl
    | succ n ih =>
      rw [alternate, ih, Nat.pow_succ]
      simp only [modeA, modeB, Prod.mk.injEq, true_and]
      omega

/-- An iterated transition with history in X. The same potential and
conditional drift bound must work after every allowed construction. -/
def expectedAfter (kernel : X → List (Rat × X)) (v : X → Rat) : Nat → X → Rat
  | 0, x => v x
  | n+1, x => expect (kernel x) (expectedAfter kernel v n)

theorem expect_scale (law : List (Rat × X)) (f : X → Rat) (c : Rat) :
    expect law (fun x => c * f x) = c * expect law f := by
  induction law with
  | nil => simp [expect]
  | cons entry rest ih =>
    obtain ⟨w, x⟩ := entry
    simp only [expect, ih, Rat.mul_add, ← Rat.mul_assoc, Rat.mul_comm w c]

/-- Geometric transient plus a disturbance allowance. The invariant
quantity is the expected score, including unresolved obligations. -/
theorem commonDrift (kernel : X → List (Rat × X)) (v : X → Rat) (ρ η : Rat)
    (nn : ∀ x, nonnegative (kernel x)) (norm : ∀ x, weight (kernel x) = 1)
    (contract : 0 ≤ ρ) (less : ρ < 1)
    (drift : ∀ x, expect (kernel x) v ≤ ρ * v x + η) :
    ∀ n x, expectedAfter kernel v n x ≤ ρ^n * v x + η*(1-ρ^n)/(1-ρ) := by
  have gap : 1-ρ ≠ 0 := by grind
  intro n
  induction n with
  | zero =>
    intro x
    simp [expectedAfter, show (1 : Rat) - 1 = 0 by decide +kernel, Rat.div_def, Rat.add_zero]
    exact Rat.le_refl
  | succ n ih =>
    intro x
    let allowance := η*(1-ρ^n)/(1-ρ)
    have step := expect_mono (kernel x) (nn x) (expectedAfter kernel v n)
      (fun y => ρ^n * v y + allowance) ih
    rw [expect_add, expect_scale, expect_const, norm, Rat.mul_one] at step
    have driftScaled := Rat.mul_le_mul_of_nonneg_left (drift x)
      (Rat.pow_nonneg (n := n) contract)
    rw [Rat.mul_add, ← Rat.mul_assoc, ← Rat.pow_succ] at driftScaled
    have update : ρ^n * η + allowance = η*(1-ρ^(n+1))/(1-ρ) := by
      have cancelEq (a b : Rat) (eq : a * (1-ρ) = b * (1-ρ)) : a = b := by
        have e := congrArg (fun u => u / (1-ρ)) eq
        simpa only [Rat.mul_div_cancel gap] using e
      apply cancelEq
      rw [Rat.add_mul, Rat.div_mul_cancel gap]
      rw [Rat.pow_succ]
      grind [Rat.mul_comm, Rat.mul_assoc]
    change expect (kernel x) (expectedAfter kernel v n) ≤ _
    grind

/-- Positive exposure hazards accumulate even when the per-history laws
depend on the past. This is a finite survival statement for every horizon. -/
theorem survivalBound (survive : Nat → Rat) (p : Rat) (pMax : p ≤ 1)
    (initial : survive 0 ≤ 1)
    (step : ∀ n, survive (n+1) ≤ survive n * (1-p)) :
    ∀ n, survive n ≤ (1-p)^n := by
  intro n
  induction n with
  | zero => simpa using initial
  | succ n ih =>
    rw [Rat.pow_succ]
    exact Rat.le_trans (step n) (Rat.mul_le_mul_of_nonneg_right ih (by grind))


/-- The probability of simultaneous failures cannot exceed either marginal.
The shared law attains this bound. -/
theorem jointFailureBound {X : Type} (law : List (Rat × X))
    (nn : nonnegative law) (a b : X → Bool) :
    mass law (fun x => a x && b x) ≤ mass law a ∧
    mass law (fun x => a x && b x) ≤ mass law b := by
  constructor <;> apply expect_mono law nn <;>
    intro x <;> cases ha : a x <;> cases hb : b x <;> simp [ha, hb] <;> decide

/-- At every toy starting configuration, recovery by 25 rounds exceeds 99%. -/
theorem physicalRecovery25 (site : Site) :
    99/100 ≤ recoverBy physicalRound 25 site := by
  exact Rat.le_trans (by decide +kernel) (physicalBasin site 25).2.2

/-- Lift a pointwise score bound to every finite horizon. In particular,
a positive threshold times the probability of exceeding it is bounded by
the expected nonnegative score. -/
theorem expectedAfter_mono (kernel : X → List (Rat × X)) (f g : X → Rat)
    (nn : ∀ x, nonnegative (kernel x)) (pointwise : ∀ x, f x ≤ g x) :
    ∀ n x, expectedAfter kernel f n x ≤ expectedAfter kernel g n x := by
  intro n
  induction n with
  | zero => exact pointwise
  | succ n ih =>
    intro x
    exact expect_mono (kernel x) (nn x) _ _ ih

theorem expectedAfter_scale (kernel : X → List (Rat × X)) (v : X → Rat) (c : Rat) :
    ∀ n x, expectedAfter kernel (fun x => c * v x) n x = c * expectedAfter kernel v n x := by
  intro n
  induction n with
  | zero => intro x; rfl
  | succ n ih =>
    intro x
    change expect (kernel x) (expectedAfter kernel (fun x => c * v x) n) =
      c * expect (kernel x) (expectedAfter kernel v n)
    rw [funext ih, expect_scale]

theorem scoreTail (kernel : X → List (Rat × X)) (v : X → Rat) (threshold : Rat)
    (nn : ∀ x, nonnegative (kernel x)) (scoreNN : ∀ x, 0 ≤ v x) (n : Nat) (x : X) :
    threshold * expectedAfter kernel (fun y => if threshold ≤ v y then 1 else 0) n x ≤
      expectedAfter kernel v n x := by
  rw [← expectedAfter_scale]
  apply expectedAfter_mono kernel _ _ nn
  intro y
  split
  · simpa only [Rat.mul_one] using ‹threshold ≤ v y›
  · simpa only [Rat.mul_zero] using scoreNN y

/-- A quantitative geometric-decay bound. Together with scoreTail and
zero disturbance, it bounds the time needed to reach any rational tolerance
at a fixed positive score threshold. -/
theorem geometricDecay (a : Rat) (lo : 0 ≤ a) (hi : a ≤ 1) (n : Nat) :
    (1 + (n : Rat)*(1-a)) * a^n ≤ 1 := by
  induction n with
  | zero => simp [Rat.zero_mul, Rat.add_zero]; exact Rat.le_refl
  | succ n ih =>
    have gapNN : 0 ≤ 1-a := by grind
    have extraNN := Rat.mul_nonneg (Rat.mul_nonneg
      (show 0 ≤ (n : Rat)+1 by grind) gapNN) gapNN
    have step : (1 + ((n : Rat)+1)*(1-a)) * a ≤ 1 + (n : Rat)*(1-a) := by
      grind
    rw [show (↑(n+1) : Rat) = (n : Rat)+1 by grind, Rat.pow_succ,
      Rat.mul_comm (a^n) a, ← Rat.mul_assoc]
    exact Rat.le_trans (Rat.mul_le_mul_of_nonneg_right step (Rat.pow_nonneg lo)) ih


/-- The first attempt has a positive success chance. Once it fails, it
reveals a permanent fault. A first-round estimate cannot justify a uniform q. -/
def persistentFault (blocked : Bool) : Round Bool where
  harm := 0
  recover := if blocked then 0 else 1/5
  pending := [(if blocked then 1 else 4/5, true)]
  harmNN := by decide
  recoverNN := by cases blocked <;> decide +kernel
  pendingNN := by cases blocked <;> simp [nonnegative] <;> decide +kernel
  total := by cases blocked <;> decide +kernel

theorem persistentBlindSpot :
    (persistentFault false).recover = 1/5 ∧
    ∀ n, pendingAfter persistentFault (n+1) false = 4/5 := by
  have blocked (n : Nat) : pendingAfter persistentFault n true = 1 := by
    induction n with
    | zero => rfl
    | succ n ih => simp [pendingAfter, persistentFault, expect, ih, Rat.add_zero]
  exact ⟨rfl, fun n => by
    simp [pendingAfter, persistentFault, expect, blocked, Rat.add_zero]⟩

end PhysicalModel
