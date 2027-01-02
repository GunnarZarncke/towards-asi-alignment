import AgencyLenses
import ControlRelevance

/-! Contrasts on the same intervention experiment. A facet is not a
sufficient or necessary condition for calling a system an agent. -/
namespace AgencyLenses
open CorrectionHull DecisionInformation

def efficacy (h : Full) (a b : Plan) (event : Event) :=
  probability h a event - probability h b event

/-- Population retention is an outcome of an intervention, not an identity
criterion for the population or the selection process. -/
def retention (h : Full) (a b : Plan) (population floor : Nat) : Rat :=
  (read (.stability a population floor) h : Rat) -
  (read (.stability b population floor) h : Rat)

/-- The uncommitted menu and restricted menu belong to different response
regimes. The best commitment can improve only through a changed response. -/
def commitment (free bound : Full) (all restricted : Outside) (e : Event) :=
  best bound restricted e - best free all e

theorem commitmentNeedsChange (free bound : Full) (all restricted : Outside) (e : Event)
    (inc : restricted.menu ⊆ all.menu)
    (gain : best free all e < best bound restricted e) :
    ∃ p ∈ restricted.menu, probability free p e < probability bound p e := by
  obtain ⟨p,hp,eq⟩ := (best_spec bound restricted e).1
  refine ⟨p,hp,?_⟩
  rw [eq]
  exact Rat.not_le.mp fun he => (Rat.not_le.mpr gain) (Rat.le_trans he ((best_spec free all e).2 _ (inc hp)))

/-- An observation intervention and a plant intervention can each reduce
the exact same message requirement. Keep the outcome contract fixed when
interpreting the two plants. -/
def gainBy {W A Z Y B : Type} (o : W → Z) (o' : W → Y) (s : W → A → Prop)
    (s' : W → B → Prop) (b d : Nat) :=
  Minimum (fun k => reported o s (2^k)) (b+d) ∧
  Minimum (fun k => reported o' s' (2^k)) b

def hidden (_ : Bool) := ()
def chooseSide (w a : Bool) := a = w
def bypass (w : Bool) (a : Option Bool) := a = none ∨ a = some w

theorem oneBit : Minimum (fun k => reported hidden chooseSide (2^k)) 1 := by
  constructor
  · exact ⟨fun b => if b then 1 else 0, fun _ i => decide (i = 1),
      fun b => by cases b <;> rfl⟩
  rintro k ⟨send,act,h⟩
  apply Classical.byContradiction
  intro hk
  have e : k = 0 := by omega
  subst k
  have se : send false = send true := by
    apply Fin.ext
    have a := (send true).isLt
    have b := (send false).isLt
    simp at a b
    omega
  have f := h false
  rw [se] at f
  exact Bool.false_ne_true (f.symm.trans (h true))

theorem informationOrConstruction :
    gainBy hidden id chooseSide chooseSide 0 1 ∧
    gainBy hidden hidden chooseSide bypass 0 1 := by
  exact ⟨⟨oneBit,⟨fun _ => 0,fun w _ => w,fun _ => rfl⟩,fun _ _ => Nat.zero_le _⟩,
         ⟨oneBit,⟨fun _ => 0,fun _ _ => none,fun _ => Or.inl rfl⟩,fun _ _ => Nat.zero_le _⟩⟩

/-- Forward witnesses transport recourse. Threat exclusion also needs
coverage of possible attacks in the reverse direction. -/
theorem exclusion {W X A B : Type} (source : X → W)
    (oldBad : W → A → Prop) (newBad : X → B → Prop)
    (reflects : ∀ x b, newBad x b → ∃ a, oldBad (source x) a)
    (safe : ∀ w a, ¬oldBad w a) : ∀ x b, ¬newBad x b := by
  intro x b h
  obtain ⟨a, ha⟩ := reflects x b h
  exact safe _ _ ha

theorem recourseAlone :
    Nonempty (Transport (id : Unit → Unit) (id : Unit → Unit)
      (fun _ (u : Unit) => u = ()) (fun _ (a : Bool) => a = false)) ∧
    (∀ a : Unit, ¬(a ≠ ())) ∧ (∃ b : Bool, b ≠ false) :=
  ⟨⟨⟨id,id,fun _ _ => false,fun _ _ _ => rfl,fun _ => rfl⟩⟩,
   fun a h => h (Subsingleton.elim _ _), true, by decide⟩

/-- Two persistent types. x/4 is type B's share, a/4 and b/4 their
conditional success rates. Return a numerator over 16. -/
def aggregate (x a b : Nat) := (4-x)*a + x*b

/-- Population snapshots of the binary outcome alone cannot identify
improvement within types. The initial states are identical. -/
theorem mixture :
    (∀ t, t ≤ 2 → aggregate (2+t) 0 4 = aggregate 2 (2*t) 4) ∧
    aggregate 2 0 4 < aggregate 3 0 4 ∧ aggregate 2 0 4 < aggregate 2 2 4 := by
  unfold aggregate
  refine ⟨?_,by decide,by decide⟩
  intro t ht
  omega

end AgencyLenses
