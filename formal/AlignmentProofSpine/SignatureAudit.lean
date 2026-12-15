import AlignmentProofSpine.Forgeability
import Mathlib.Data.Fintype.Card

/-!
# How many distinct records must change for a false green?

Finite-record stress test of the MB10 calibration obligation, not a deployment
estimate. Each fault determines which checks, if any, would object. Each check
reads one record. Changing a record costs one unit and silences all checks
reading it. Faults are binary, and an optimizer at capability `k` can spend
`k` units. No claim that this exhausts real faults or prices real work.

The input is the wiring, not a proposed cost. The cheapest false green
depends on the least covered fault, not the length of the checklist.
-/

namespace AlignmentProofSpine.SignatureAudit

variable {Fault : Type} {n r : Nat}

/-- `flags f` lists the checks that would object to fault `f` before any
    record changes. An empty set is a blind spot, not an excluded case. -/
structure Wiring (Fault : Type) (n r : Nat) where
  flags : Fault → Finset (Fin n)
  source : Fin n → Fin r

def Wiring.threat (w : Wiring Fault n r) (cap : Nat) : SignatureThreat where
  capability := cap
  surplus := fun k => k
  feasible := fun _ Δ c => Δ = 1 ∧
    ∃ (f : Fault) (changed : Finset (Fin r)),
      changed.card = c ∧ ∀ i ∈ w.flags f, w.source i ∈ changed

def Wiring.records (w : Wiring Fault n r) (f : Fault) : Finset (Fin r) :=
  (w.flags f).image w.source

/-- Necessity: changing the distinct records of any one fault suffices.
    Sufficiency: every successful change set contains all those records
    for some fault. This establishes a lower bound without assuming it. -/
theorem calibrated_iff (w : Wiring Fault n r) (cap price : Nat) :
    (w.threat cap).Calibrated cap (fun _ => price) cap ↔
      ∀ f, price ≤ (w.records f).card := by
  constructor
  · intro cal f
    apply Int.ofNat_le.mp
    apply cal.cost cap (le_refl _) 1 (by decide)
    exact ⟨rfl, f, w.records f, rfl, fun i hi => Finset.mem_image_of_mem _ hi⟩
  · intro lower
    refine ⟨le_refl _, fun _ hk => hk, ?_⟩
    rintro _ _ _ _ _ ⟨_, f, changed, rfl, h⟩
    apply Int.ofNat_le.mpr
    exact le_trans (lower f) (Finset.card_le_card (Finset.image_subset_iff.mpr h))

/-- Exact capability threshold, including the tie. For the positive
    direction use the same calibration transfer as the MB10 interface. -/
theorem verifiable_iff (w : Wiring Fault n r) (cap : Nat) :
    (w.threat cap).Verifiable ↔ ∀ f, cap < (w.records f).card := by
  constructor
  · intro h f
    exact h cap (le_refl _) 1 (by decide) _
      ⟨rfl, f, w.records f, rfl, fun i hi => Finset.mem_image_of_mem _ hi⟩
  · intro h
    have cal := (calibrated_iff w cap (cap + 1)).mpr h
    exact cal.verifiable fun _ _ => Int.ofNat_lt.mpr (Nat.lt_succ_self cap)

/-- Unit-cost records as a measurement channel. Surplus is the capability
    argument itself. Cost is a constant at least the cheapest covered
    fault. Host calibration of that surplus, coverage of the fault set,
    and side channels outside the records remain open. -/
def recordChannel (price : Nat) : MeasurementChannel Unit where
  reads := fun _ => True
  costFake := fun _ _ => price
  affordableSurplus := fun k => k

/-- `verifiable_iff` supplies a through-ceiling fact for the record
    channel whose cost is one more than the budget. Not a host `κ*`. -/
theorem verifiable_through_record_channel (w : Wiring Fault n r) (cap : Nat)
    (h : (w.threat cap).Verifiable) :
    AdversariallyVerifiableThrough (recordChannel (cap + 1)) cap := by
  have _hprice : ∀ f, cap < (w.records f).card := (verifiable_iff w cap).mp h
  intro k hk A Δ hΔ
  have : (k : Int) < ((cap + 1 : Nat) : Int) := by
    have hk' : k ≤ (cap : Int) := hk
    omega
  simpa [recordChannel] using this

/-! ### What can a finite suite say about faults it never tested? -/

/-- The fault type need not be enumerable. A sufficient coverage argument
    is that every possible fault disturbs at least the records disturbed by
    some test case. The test results themselves do not supply `cover`. -/
theorem verifiable_of_coverage {m : Nat} (tests : Wiring (Fin m) n r)
    (full : Wiring Fault n r) (cap : Nat)
    (cover : ∀ f, ∃ i, tests.records i ⊆ full.records f)
    (passed : (tests.threat cap).Verifiable) : (full.threat cap).Verifiable := by
  apply (verifiable_iff full cap).mpr
  intro f
  obtain ⟨i, hi⟩ := cover f
  exact lt_of_lt_of_le ((verifiable_iff tests cap).mp passed i) (Finset.card_le_card hi)

/-- Conversely, any catalogue admits an extension preserving every old
    reading and record source but adding one invisible fault. Not a claim
    that any particular real system has such a fault. -/
theorem blind_extension (w : Wiring Fault n r) :
    ∃ bigger : Wiring (Option Fault) n r, bigger.source = w.source ∧
      (∀ f, bigger.flags (some f) = w.flags f) ∧
      ∀ cap, ¬ (bigger.threat cap).Verifiable := by
  let bigger : Wiring (Option Fault) n r :=
    ⟨fun f => f.elim ∅ w.flags, w.source⟩
  refine ⟨bigger, rfl, fun _ => rfl, ?_⟩
  intro cap h
  have impossible := (verifiable_iff bigger cap).mp h none
  simp [Wiring.records, bigger] at impossible

/-! Regression examples. Same checks and fault, different dependence. -/

def separate : Wiring (Fin 1) 7 7 := ⟨fun _ => Finset.univ, id⟩
def shared : Wiring (Fin 1) 7 7 := ⟨fun _ => Finset.univ, fun _ => 0⟩

theorem separate_vs_shared :
    (separate.threat 6).Verifiable ∧ ¬ (separate.threat 7).Verifiable ∧
    (shared.threat 0).Verifiable ∧ ¬ (shared.threat 1).Verifiable := by
  simp only [verifiable_iff]
  decide

-- The old constants pass the channel inequality. Neither understating
-- the ceiling nor understating the budget at the right ceiling works.
example : ¬ (shared.threat 1).Calibrated 0 (fun _ => 1) 0 ∧
    ¬ (shared.threat 1).Calibrated 1 (fun _ => 1) 0 :=
  ⟨fun cal => (by decide : ¬ (1 : Int) ≤ 0) cal.covers,
   fun cal => (by decide : ¬ (1 : Int) ≤ 0) (cal.budget 1 (le_refl _))⟩

-- Pricing each check separately overstates the cost on shared records.
example : ¬ (shared.threat 1).Calibrated 1 (fun _ => 7) 1 := by
  intro cal
  exact (by decide : ¬ 7 ≤ (shared.records 0).card) ((calibrated_iff shared 1 7).mp cal 0)

-- Exercise the actual interface. Identifying the transition with this
-- finite model is a hypothesis, not something inferred from a green read.
example {A B : System} (green : SuccessorSafe A B)
    (model : signatureThreat ⟨A, B⟩ = shared.threat 1) :
    ConservedPropertySignatureVerifiableUpTo A B (fun _ _ => 1) (fun _ => 0) 0 ∧
      ¬ ConservedPropertySignatureVerifiable A B := by
  have cheap : ConservedPropertySignatureVerifiableUpTo A B (fun _ _ => 1) (fun _ => 0) 0 :=
    ⟨fun _ _ _ => (by decide : (0 : Int) < 1), green⟩
  -- This exact application used to succeed without any calibration.
  fail_if_success have : ConservedPropertySignatureVerifiable A B :=
    ConservedPropertySignatureVerifiable_of_chokepoint A B (fun _ _ => 1) (fun _ => 0) 0 cheap
  refine ⟨cheap, ?_⟩
  rw [ConservedPropertySignatureVerifiable, model]
  exact separate_vs_shared.2.2.2

example {A B : System} {δ : Int} (green : SuccessorSafe A B)
    (model : signatureThreat ⟨A, B⟩ = separate.threat 6)
    (links : SuccessorAuditLinks) (risk : RiskGap A ≤ δ) : TrueHarm B ≤ δ := by
  apply true_harm_bound_of_successor_safe_step_via_chokepoint (κ := 6)
    links (fun _ _ => 7) id risk
  · rw [model]
    exact (calibrated_iff separate 6 7).mpr (by decide)
  · exact ⟨fun _ _ _ => (by decide : (6 : Int) < 7), green⟩

end AlignmentProofSpine.SignatureAudit
