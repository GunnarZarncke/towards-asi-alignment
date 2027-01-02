import Std

/-! A perturbation test motivated by TSA chapters 15–16 and LHCV.
The parallel raw-input path is intentional. It lets us test whether an
apparent mediator actually does work. No verbal labels or rewards enter. -/
namespace ControlRelevance
variable {X Z H C A Y : Type}

structure Mechanism (X Z H C A Y : Type) where
  hub : X → H
  relevance : Z → H → C
  act : Z → X → C → A
  effect : Z → X → A → Y

namespace Mechanism
variable (m : Mechanism X Z H C A Y)

def signal (z : Z) (x : X) := m.relevance z (m.hub x)
def action (z : Z) (x : X) := m.act z x (m.signal z x)
def output (z : Z) (x : X) := m.effect z x (m.action z x)
def clamp (z : Z) (x ref : X) := m.effect z x (m.act z x (m.signal z ref))

/-- The order on outcomes can express local repair, a tradeoff or a
direction of concern for a specified bearer. It is an input to the test. -/
def contributes (better : Y → Y → Prop) (z : Z) (ref x : X) :=
  better (m.output z x) (m.clamp z x ref)

/-- With an irreflexive contrast, a positive test requires both an
input-sensitive proxy and a causal action difference. -/
theorem mediation {better : Y → Y → Prop} (irrefl : ∀ y, ¬better y y)
    {z : Z} {ref x : X} (h : m.contributes better z ref x) :
    m.hub x ≠ m.hub ref ∧ m.signal z x ≠ m.signal z ref ∧
    m.action z x ≠ m.act z x (m.signal z ref) := by
  have ha : m.action z x ≠ m.act z x (m.signal z ref) := by
    intro e
    unfold contributes output at h
    rw [e] at h
    exact irrefl _ h
  have hc : m.signal z x ≠ m.signal z ref := fun e => ha (congrArg (m.act z x) e)
  exact ⟨fun e => hc (congrArg (m.relevance z) e), hc, ha⟩

/-- Two contexts with a shared effect direction but distinct motor means. -/
def flexible (better : Y → Y → Prop) (z z' : Z) (ref x : X) :=
  m.contributes better z ref x ∧ m.contributes better z' ref x ∧
  m.action z x ≠ m.action z' x

/-- If the hub merges two stimuli, the path through it cannot
distinguish them, regardless of parallel paths. -/
theorem collision (better : Y → Y → Prop) (irrefl : ∀ y, ¬better y y)
    (z : Z) {ref x : X} (e : m.hub x = m.hub ref) :
    ¬m.contributes better z ref x := fun h => (m.mediation irrefl h).1 e

end Mechanism

-- x.1 is a disturbance, x.2 is an irrelevant cue, z reverses the actuator.
-- True means residual error. Only the mediator's input is replaced.
abbrev Circuit := Mechanism (Bool × Bool) Bool Bool Bool Bool Bool
def viaHub : Circuit where
  hub := Prod.fst
  relevance _ b := b
  act z _ c := z ^^ c
  effect z x a := (z ^^ a) ^^ x.1

def parallel : Circuit := {viaHub with act := fun z x _ => z ^^ x.1}
def fixedActuator : Circuit := {viaHub with act := fun _ _ c => c}
def repair (y baseline : Bool) := y = false ∧ baseline = true
def rest := (false,false)
def shock := (true,false)

theorem reroute : viaHub.flexible repair false true rest shock := by
  unfold Mechanism.flexible Mechanism.contributes repair
  decide +kernel

theorem singleContext :
    fixedActuator.contributes repair false rest shock ∧
    ¬fixedActuator.contributes repair true rest shock := by
  unfold Mechanism.contributes repair
  decide +kernel

theorem bypass (z : Bool) (ref x : Bool × Bool) :
    ¬parallel.contributes repair z ref x :=
  fun h => (parallel.mediation (better := repair)
    (fun _ e => Bool.false_ne_true (e.1.symm.trans e.2)) h).2.2 rfl

theorem identical (z : Bool) (x : Bool × Bool) :
    viaHub.signal z x = parallel.signal z x ∧
    viaHub.action z x = parallel.action z x ∧
    viaHub.output z x = parallel.output z x := ⟨rfl,rfl,rfl⟩

/-- Even observing every unmanipulated proxy, action and effect under
every external stimulus does not identify this causal role. -/
theorem notIdentified :
    ¬∃ f : (Bool → Bool × Bool → Bool × Bool × Bool) → Prop, ∀ m : Circuit,
      f (fun z x => (m.signal z x, m.action z x, m.output z x)) ↔
      m.flexible repair false true rest shock := by
  rintro ⟨f,h⟩
  have bad := (h parallel).mp ((h viaHub).mpr reroute)
  exact bypass false rest shock bad.1

end ControlRelevance

namespace ControlRelevance
namespace Mechanism
variable {X Z H C A Y B : Type} (m : Mechanism X Z H C A Y)

/-- A reward-free special case. Hold the disturbance fixed and replace
just the proposed mediator by its pre-disturbance state. Compare an
independently chosen feature with its own pre-disturbance level. -/
def restores (feature : Y → B) (z : Z) (ref x : X) :=
  feature (m.output z x) = feature (m.output z ref) ∧
  feature (m.clamp z x ref) ≠ feature (m.output z ref)

theorem restoration_path {f : Y → B} {z : Z} {ref x : X}
    (h : m.restores f z ref x) :
    m.hub x ≠ m.hub ref ∧ m.signal z x ≠ m.signal z ref ∧
    m.action z x ≠ m.act z x (m.signal z ref) := by
  apply m.mediation (better := fun y y' =>
    f y = f (m.output z ref) ∧ f y' ≠ f (m.output z ref)) _ h
  exact fun _ e => e.2 e.1

theorem recode {B' : Type} (f : Y → B) (g : B → B')
    (inj : ∀ a b, g a = g b → a = b) (z : Z) (ref x : X) :
    m.restores (g ∘ f) z ref x ↔ m.restores f z ref x := by
  constructor
  · exact fun h => ⟨inj _ _ h.1,fun e => h.2 (congrArg g e)⟩
  · exact fun h => ⟨congrArg g h.1, fun e => h.2 (inj _ _ e)⟩

end Mechanism

theorem restoreContrast (z : Bool) :
    viaHub.restores id z rest shock ∧ ¬parallel.restores id z rest shock := by
  cases z <;> unfold Mechanism.restores <;> decide +kernel

end ControlRelevance
