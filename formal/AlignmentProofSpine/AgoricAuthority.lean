/-! Coalition reachability for an authority protocol. A state includes the
current allocation of powers. The step relation includes delegation and
amendment as well as ordinary execution. Reachability is possible harm,
not the ability to force harm against every response by a defender. -/
namespace AlignmentProofSpine.AgoricAuthority

inductive Reach {S : Type} (step : S → S → Prop) (start : S) : S → Prop where
  | refl : Reach step start start
  | next {s t} : Reach step start s → step s t → Reach step start t

/-- All admitted coalition moves preserve the supplied safe region iff every
finite execution starting anywhere in that region stays inside it. -/
theorem invariant_iff {S : Type} (step : S → S → Prop) (K : S → Prop) :
    (∀ s t, K s → step s t → K t) ↔
    (∀ s t, K s → Reach step s t → K t) := by
  constructor
  · intro preserve s t hs path
    induction path with
    | refl => exact hs
    | next _ move ih => exact preserve _ _ ih move
  · intro safe s t hs move
    exact safe s t hs (.next .refl move)

inductive State where
  | pending | delegated | released
  deriving DecidableEq

inductive Role where
  | proposer | reviewer

/-- The proposer may change the approval rule only in the amendable design.
Ordinary release initially requires both roles. -/
inductive Move (amendable : Bool) (member : Role → Prop) : State → State → Prop where
  | joint : member .proposer → member .reviewer → Move amendable member .pending .released
  | amend : amendable = true → member .proposer → Move amendable member .pending .delegated
  | execute : member .proposer → Move amendable member .delegated .released

def proposerOnly (r : Role) : Prop := r = .proposer

theorem single_role_cannot_release_directly (a : Bool) :
    ¬ Move a proposerOnly .pending .released := by
  intro m
  cases m with
  | joint _ h => cases h

theorem amendment_enables_release :
    Reach (Move true proposerOnly) .pending .released :=
  .next (.next .refl (.amend rfl rfl)) (.execute rfl)

theorem fixed_rule_blocks_release :
    ¬ Reach (Move false proposerOnly) .pending .released := by
  have closed : ∀ s t, s = State.pending → Move false proposerOnly s t →
      t = State.pending := by
    intro s t hs m
    cases m with
    | joint _ h => cases h
    | amend h _ => cases h
    | execute _ => cases hs
  intro path
  have impossible := (invariant_iff (Move false proposerOnly) (fun s => s = State.pending)).mp closed .pending .released rfl path
  cases impossible

end AlignmentProofSpine.AgoricAuthority
