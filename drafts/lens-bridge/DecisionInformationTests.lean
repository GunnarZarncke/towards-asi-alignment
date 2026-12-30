import DecisionInformation
import HullBridges

open DecisionInformation
namespace CorrectionHull.Bridges

def withReport (D : World → Prop) (ok : World → Plan → Prop) (b : Nat) :=
  ∃ send : World → Fin (2^b), ∃ act : Nat → Fin (2^b) → Plan,
    ∀ w, D w → ok w (act w.e.observe (send w))

theorem reportCover (D : World → Prop) (ok : World → Plan → Prop) (b : Nat) :
    withReport D ok b ↔
    ∀ z, ∃ a : Fin (2^b) → Plan, ∀ w, possible D z w → ∃ i, ok w (a i) := by
  constructor
  · rintro ⟨s,a,h⟩ z
    refine ⟨a z, ?_⟩
    rintro w ⟨hw,rfl⟩
    exact ⟨s w,h w hw⟩
  · intro h
    let a := fun z => (h z).choose
    have e : ∀ w, ∃ i, D w → ok w (a w.e.observe i) := by
      intro w
      by_cases hw : D w
      · obtain ⟨i,hi⟩ := (h w.e.observe).choose_spec w ⟨hw,rfl⟩
        exact ⟨i,fun _ => hi⟩
      · exact ⟨⟨0,Nat.pow_pos (by decide)⟩,fun hd => (hw hd).elim⟩
    exact ⟨fun w => (e w).choose,a,fun w => (e w).choose_spec⟩

theorem zeroReport (D : World → Prop) (ok : World → Plan → Prop) :
    withReport D ok 0 ↔ realizable D ok := by
  constructor
  · rintro ⟨s,a,h⟩
    refine ⟨fun z => a z 0,fun w hw => ?_⟩
    have e : s w = 0 := by apply Fin.ext; have hlt : (s w).val < 1 := (s w).isLt; exact Nat.eq_zero_of_le_zero (Nat.le_of_lt_succ hlt)
    simpa only [e] using h w hw
  · rintro ⟨p,h⟩
    exact ⟨fun _ => 0,fun z _ => p z,h⟩

example (D : World → Prop) (p : Plan) (c : Coalition) (b : Batch) :
    withReport D (simultaneous p c · b) 0 ↔ realizable D (simultaneous p c · b) :=
  zeroReport _ _

end CorrectionHull.Bridges

example : (controller 64 (k := 16) (by decide)).send 731 = 45 := by decide
example : (isolateBlock 16 (45 : Fin 64)).start = 720 := by decide
example : Saves (isolation (n := 1024) 1) (isolation (n := 1024) 16) 4 :=
  trade 6 4
