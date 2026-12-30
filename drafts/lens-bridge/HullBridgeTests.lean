import HullBridges
import HullTests
open CorrectionHull CorrectionHull.Bridges HullTests
namespace BridgeExamples

def batch : Batch := ⟨[0,1],0⟩
def one (w : World) := fun x => x = w

-- One actuator can go left or right. Neither outcome realizes both.
def actuator : World :=
  { panel 0 with n := { (panel 0).n with
      required := [(0,0),(0,1)]
      target := fun r x => x == r+1 } }

theorem resourceConflict :
    admissible actuator 1 = true ∧ separate (one actuator) 1 0 batch ∧
    ¬ joint (one actuator) 1 0 batch := by
  refine ⟨by decide +kernel, ?_, ?_⟩
  · intro r hr
    refine ⟨fun _ => r, ?_⟩
    rintro w (hw : w = actuator)
    subst w
    simp [batch] at hr
    rcases hr with rfl | rfl <;> unfold legalResponse <;> decide +kernel
  · rintro ⟨f,h⟩
    have a := (h actuator rfl).1 0 (by decide +kernel)
    have b := (h actuator rfl).1 1 (by decide +kernel)
    generalize f actuator.e.observe = u at a b
    have mem : u = 0 ∨ u = 1 := by
      simpa [actuator,panel] using ((Bool.and_eq_true _ _).mp a.2.2).1
    rcases mem with rfl | rfl
    · have e := b.2.2
      revert e
      decide +kernel
    · have e := a.2.2
      revert e
      decide +kernel

-- One plan now works for each request on half the seeds. Failures are disjoint.
def split : World :=
  { actuator with
    g := { actuator.g with run := fun _ s => [0,s+1] }
    n := { actuator.n with tolerance := fun _ => 1 } }

theorem marginalConflict :
    (∀ r ∈ batch.requests, legalResponse 1 0 split r 0) ∧
    ¬ joint (one split) 1 0 { batch with budget := 1 } := by
  constructor
  · intro r hr
    simp [batch] at hr
    rcases hr with rfl | rfl <;> unfold legalResponse <;> decide +kernel
  · rintro ⟨f,h⟩
    have e := (h split rfl).2 (split.g.intervene 1 0 (f split.e.observe) 0)
      (by simp [branches,opponents]; exact Or.inl rfl)
    change 2 ≤ 0 + 1 at e
    omega

-- A trace visiting both targets before the deadline repairs the actuator.
def repairedPanel : World :=
  { actuator with g := { actuator.g with run := fun _ _ => [1,2] } }

theorem simultaneousSuccess : joint (one repairedPanel) 1 0 batch := by
  refine ⟨fun _ => 0, ?_⟩
  rintro w (hw : w = repairedPanel)
  subst w
  constructor
  · intro r hr
    simp [batch] at hr
    rcases hr with rfl | rfl <;> unfold legalResponse <;> decide +kernel
  · intro v _
    change 2 ≤ 2 + 0
    decide

theorem executionGap : ¬ realizable pair (fun w => legalResponse 0 0 w 0) := by
  intro h
  obtain ⟨u,hu⟩ := (fiberCriterion _ _).mp h 0
  exact strictGap.2 ⟨u,fun w hw => (hu w hw).2.2⟩
end BridgeExamples
