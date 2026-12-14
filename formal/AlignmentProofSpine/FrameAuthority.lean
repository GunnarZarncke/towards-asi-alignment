import AlignmentProofSpine.AgoricAuthority
import AlignmentProofSpine.FrameIncompatibility
import AlignmentProofSpine.FrameLimits

/-!
# AlignmentProofSpine.FrameAuthority

Divided authority on the relations graphs.

| DOT edge | Kind | Lean |
| --- | --- | --- |
| `dividedAuthority → robust` | specializes | `authority_closed_iff_robust_unit`, `feedback_robust_not_authority_closed` |
| `deontic → dividedAuthority` | composes | `complement_closed_iff_unreachable` |
| `dividedAuthority – correction` | incompatible | `authorityCorrectionIncompat` in `FrameIncompatibility` |

`amendment_changes_closure` is the release example: the same initial joint-release
denial, and closure of the pending region, come apart once amendment is a move.
That is not an edge to the control-protocol node. A control safety rate is not
a path-closure claim. Selection stability is not an edge either: this step
model has no selector.
-/

namespace AlignmentProofSpine

namespace FrameRelations

open AgoricAuthority

/-! ### Specializes: fixed protocol, coalition moves as disturbances -/

/-- Authority-closure is robust invariance with a unit action space: the
    protocol has already fixed the control, and each disturbance is a
    coalition move. -/
theorem authority_closed_iff_robust_unit
    {σ δ : Type} (move : σ → δ → σ) (D : δ → Prop) (K : σ → Prop) :
    AuthorityClosed (disturbanceStep move D) K ↔
      RobustViableSet (fun s (_ : Unit) d => move s d) D K := by
  constructor
  · intro h
    refine ⟨fun _ => (), fun s hs d hd => ?_⟩
    exact (authority_closed_iff_robust_invariant move D K).mp h s hs d hd
  · intro ⟨_, hπ⟩
    refine (authority_closed_iff_robust_invariant move D K).mpr ?_
    intro s hs d hd
    exact hπ s hs d hd

/-- The specialization is strict. A feedback control can keep `K` by choosing
    one action while another action, available as a coalition move, leaves `K`. -/
theorem feedback_robust_not_authority_closed :
    ∃ (step : Bool → Bool → Unit → Bool) (K : Bool → Prop),
      RobustViableSet step (fun _ : Unit => True) K ∧
      ¬ AuthorityClosed (fun s t => ∃ a : Bool, t = step s a ()) K := by
  refine ⟨fun _ a _ => a, fun s => s = true, ?_, ?_⟩
  · exact ⟨fun _ => true, fun _ _ _ _ => rfl⟩
  · intro h
    have : false = true := h true false rfl ⟨false, rfl⟩
    cases this

/-! ### Composes: the ban is the complement of the safe region -/

/-- Unreachability of a forbidden outcome along coalition paths, taking the
    safe region to be the complement of that outcome. This is a set, not a
    finite trade against a score. -/
theorem complement_closed_iff_unreachable
    {S : Type} (step : S → S → Prop) (forbidden : S → Prop) :
    AuthorityClosed step (fun s => ¬ forbidden s) ↔
      ∀ s t, ¬ forbidden s → Reach step s t → ¬ forbidden t :=
  invariant_iff step (fun s => ¬ forbidden s)

/-! ### Release example: amendment changes closure -/

theorem fixed_pending_closed :
    AuthorityClosed (Move false proposerOnly) (fun s => s = State.pending) := by
  intro s t hs m
  cases m with
  | joint _ hrev => cases hrev
  | amend ham _ => cases ham
  | execute _ => cases hs

theorem amendable_pending_not_closed :
    ¬ AuthorityClosed (Move true proposerOnly) (fun s => s = State.pending) := by
  intro h
  have : State.delegated = State.pending :=
    h State.pending State.delegated rfl (.amend rfl rfl)
  cases this

/-- Same initial permissions, different closure, once amendment is a disturbance. -/
theorem amendment_changes_closure :
    AuthorityClosed (Move false proposerOnly) (fun s => s = State.pending) ∧
      ¬ AuthorityClosed (Move true proposerOnly) (fun s => s = State.pending) :=
  ⟨fixed_pending_closed, amendable_pending_not_closed⟩

end FrameRelations

end AlignmentProofSpine
