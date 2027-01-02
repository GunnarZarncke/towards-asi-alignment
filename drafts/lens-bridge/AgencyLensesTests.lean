import AgencyFacets
import HullTests

namespace AgencyTests
open AgencyLenses CorrectionHull HullTests

def service : Pairing :=
  ⟨1, (·.contains 1), (·.contains 1), ⟨0, []⟩, ⟨0, []⟩, 0, 0⟩

example : (mutualism h service).margins = (1,1) := by decide +kernel
example : (mutualism h {service with controller := 1}).margins = (1,1) ∧
    (mutualism h {service with controller := 1}).correction = false := by decide +kernel
-- A replacement plan delivers the same service independently.
def redundantPlant : Full :=
  let w := panel 0
  pack id {w with g := {w.g with run := fun p _ => if p == 2 then [0,1] else [0,p]}}
example : (mutualism redundantPlant service).margins = (1,1) := by decide +kernel
example : (mutualism redundantPlant {service with withoutHuman := ⟨0,[2]⟩}).margins =
    (1,0) := by decide +kernel

-- Identical initial policies. One optimizer finds a higher proxy and loses service.
def scale : Optimizer := ⟨fun b => if b < 3 then 1 else 2, Int.ofNat, (·.contains 1), 0, 0⟩
def plateau : Optimizer := {scale with run := fun _ => 1}
example : responseAt h scale 0 = responseAt h plateau 0 := by decide +kernel
example : firstFailure h scale 1 5 = some 3 ∧ firstFailure h plateau 1 5 = none :=
  by decide +kernel
theorem proxyFailure : ¬ alignedOrder h scale :=
  reversal h scale (i := 0) (j := 3) (by decide +kernel) (by decide +kernel)

def gate : Probe := ⟨1,1,(·.contains 1),(·.contains 1)⟩
def backup : Probe := {gate with microPlan := 2, macroPlan := 2}
example : abstractionError redundantPlant h [gate] = some 0 := by decide +kernel
example : abstractionError redundantPlant h [gate, backup] = some 1 := by decide +kernel
example : bestAbstraction redundantPlant [h,redundantPlant] [gate,backup] = some 0 :=
  by decide +kernel
example : bestAbstraction h [h] [] = none := by decide +kernel
example : coordinationGap h ⟨0,[1]⟩ ⟨0,[]⟩ (·.contains 1) = 1 := by decide +kernel

-- A sensor sees the state, a separate actuator must match it.
def team (wire : Bool) : Team Bool Bool Bool Bool where
  see i w := if i || wire then w else false
  ok w a := a false = w

theorem privateGap : (team false).pooled ∧ ¬(team false).localWin ∧ (team true).localWin := by
  refine ⟨⟨fun z _ => z true,fun _ => rfl⟩,?_,⟨fun _ z => z,fun _ => rfl⟩⟩
  rintro ⟨f,hf⟩
  have a : f false false = false := hf false
  have b : f false false = true := hf true
  exact Bool.false_ne_true (a.symm.trans b)

-- The physical state is known, but two interpretations require opposite actions.
theorem hiddenAgency :
    (∀ g : Bool, DecisionInformation.Fits (fun _ : Unit => fun a => a = g) 1) ∧
    (∀ m, ¬ grounded (fun (_ : Unit) (_ : Bool) => True) (fun _ g a => a = g) m) := by
  refine ⟨fun g => ⟨⟨fun _ => 0,fun _ => g,fun _ => rfl⟩⟩, ?_⟩
  rintro m ⟨_,⟨c⟩⟩
  exact Bool.false_ne_true ((c.valid () false trivial).symm.trans (c.valid () true trivial))

example : grounded (fun (_ : Unit) (_ : Bool) => True)
    (fun _ g (a : Option Bool) => a = some g ∨ a = none) 1 := by
  apply (grounded_one _ _ (fun _ => ⟨true,trivial⟩)).mpr
  exact ⟨none, fun _ _ _ => Or.inr rfl⟩

def install (seen wire : Bool) : Installation :=
  let w := panel wire.toNat
  ⟨{w with e := {w.e with observe := if seen then wire.toNat else 0}},0,0,0⟩

theorem visiblePlan : ∃ f : Nat → Plan, ∀ b, correct (install true b)
    (f (observe (install true b))) := by
  exact ⟨id, by intro b; cases b <;> unfold correct Bridges.legalResponse <;> decide +kernel⟩

theorem hiddenPlan : ¬ ∃ f : Nat → Plan, ∀ b, correct (install false b)
    (f (observe (install false b))) := by
  rintro ⟨f,hf⟩
  have h0 := (hf false).2.2
  have h1 := (hf true).2.2
  change works (panel 0) 0 0 0 (f 0) = true at h0
  change works (panel 1) 0 0 0 (f 0) = true at h1
  have mem : f 0 ∈ [0,1] := by
    simpa [panel] using (Bool.and_eq_true _ _).mp h0 |>.1
  simp only [List.mem_cons,List.not_mem_nil,or_false] at mem
  rcases mem with e|e
  · rw [e] at h1; revert h1; decide +kernel
  · rw [e] at h0; revert h0; decide +kernel

theorem lostObservation :
    (∀ b, ∃ u, correct (install false b) u) ∧
    ¬ Nonempty (Transport (observe ∘ install true) (observe ∘ install false)
      (correct ∘ install true) (correct ∘ install false)) := by
  refine ⟨fun b => ⟨b.toNat,by cases b <;> unfold correct Bridges.legalResponse <;> decide +kernel⟩, ?_⟩
  rintro ⟨t⟩
  exact hiddenPlan (transportCorrection _ _ t visiblePlan)

def relabel : Transport (observe ∘ install true) (observe ∘ install true)
    (correct ∘ install true) (correct ∘ install true) where
  source := Bool.not
  recover z := 1-z
  translate _ a := 1-a
  visible x := by cases x <;> rfl
  keep x a h := by
    have mem : a ∈ [0,1] := by
      simpa [install,panel] using ((Bool.and_eq_true _ _).mp h.2.2).1
    simp only [List.mem_cons,List.not_mem_nil,or_false] at mem
    rcases mem with rfl|rfl <;> cases x <;> revert h <;> simp only [Function.comp_apply,correct,Bridges.legalResponse] <;> decide +kernel

example : ∃ f : Nat → Plan, ∀ b, correct (install true b) (f (observe (install true b))) :=
  transportCorrection _ _ (relabel.thenApply relabel) visiblePlan


-- The old action loses a service when unconstrained. A commitment
-- changes the response. The smaller menu alone cannot give this gain.
example : commitment h redundantPlant ⟨0,[2]⟩ ⟨2,[]⟩ (·.contains 1) = 1 ∧
    commitment h h ⟨0,[2]⟩ ⟨2,[]⟩ (·.contains 1) = 0 := by decide +kernel

example : efficacy h 1 0 (·.contains 1) = 1 ∧ retention h 1 0 0 1 = 0 := by
  decide +kernel

end AgencyTests
