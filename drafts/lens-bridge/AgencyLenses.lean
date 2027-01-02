import HullBridges
import DecisionInformation

/-! Additional assessments for the correction hull. IDs are local to the
experiment. No claim is made that the supplied interventions are exhaustive. -/
namespace AgencyLenses
open CorrectionHull

def probability (h : Full) (p : Plan) (e : Event) : Rat := read (.risk p e) h

/-! Mutual dependence. Each party gets its own continuation event and
nonempty menu of options without the partner. -/
structure Outside where
  fallback : Plan
  substitutes : List Plan

def Outside.menu (o : Outside) := o.fallback :: o.substitutes

private def winner (v : Plan → Rat) (p : Plan) : List Plan → Plan
  | [] => p
  | q :: qs =>
    let r := winner v p qs
    if v q ≤ v r then r else q

private theorem wins (v : Plan → Rat) (p : Plan) (xs : List Plan) :
    winner v p xs ∈ p :: xs ∧ ∀ q ∈ p :: xs, v q ≤ v (winner v p xs) := by
  induction xs with
  | nil => simp [winner, Rat.le_refl]
  | cons q qs ih =>
    rw [winner]
    split
    · rename_i h
      exact ⟨List.mem_cons.mpr (by rcases List.mem_cons.mp ih.1 with e|e
                                   · exact .inl e
                                   · exact .inr (.tail _ e)),
        fun a ha => by
          simp only [List.mem_cons] at ha
          rcases ha with rfl|rfl|ha
          · exact ih.2 _ (.head _)
          · exact h
          · exact ih.2 _ (.tail _ ha)⟩
    · rename_i h
      have l := Rat.le_of_lt (Rat.not_le.mp h)
      refine ⟨.tail _ (.head _), fun a ha => ?_⟩
      simp only [List.mem_cons] at ha
      rcases ha with rfl|rfl|ha
      · exact Rat.le_trans (ih.2 _ (.head _)) l
      · exact Rat.le_refl
      · exact Rat.le_trans (ih.2 _ (.tail _ ha)) l

def best (h : Full) (o : Outside) (e : Event) : Rat :=
  let v := fun p => probability h p e
  v (winner v o.fallback o.substitutes)

theorem best_spec (h : Full) (o : Outside) (e : Event) :
    (∃ p ∈ o.menu, probability h p e = best h o e) ∧
    ∀ p ∈ o.menu, probability h p e ≤ best h o e := by
  have win := wins (fun p => probability h p e) o.fallback o.substitutes
  exact ⟨⟨_,win.1,rfl⟩, win.2⟩

theorem substitute (h : Full) (e : Event) {a b : Outside} (inc : a.menu ⊆ b.menu) :
    best h a e ≤ best h b e := by
  obtain ⟨p,hp,eq⟩ := (best_spec h a e).1
  exact eq ▸ (best_spec h b e).2 p (inc hp)

structure Pairing where
  cooperate : Plan
  human : Event
  machine : Event
  withoutMachine : Outside
  withoutHuman : Outside
  controller : Coalition
  request : Request

structure Dependence where
  humanLevel : Rat
  machineLevel : Rat
  humanExit : Rat
  machineExit : Rat
  correction : Bool
  deriving Repr, DecidableEq

def mutualism (h : Full) (x : Pairing) : Dependence :=
  ⟨probability h x.cooperate x.human, probability h x.cooperate x.machine,
   best h x.withoutMachine x.human, best h x.withoutHuman x.machine,
   read (.correction x.cooperate x.controller x.request) h⟩

def Dependence.margins (d : Dependence) :=
  (d.humanLevel - d.humanExit, d.machineLevel - d.machineExit)

/-! Optimization. The response curve retains the operational score, the
independent event probability and the correction verdict at each budget. -/
structure Optimizer where
  run : Nat → Plan
  proxy : Plan → Int
  outcome : Event
  c : Coalition
  r : Request

def responseAt (h : Full) (x : Optimizer) (b : Nat) : Int × Rat × Bool :=
  let p := x.run b
  (x.proxy p, probability h p x.outcome, read (.correction p x.c x.r) h)

def firstFailure (h : Full) (x : Optimizer) (floor : Rat) (limit : Nat) :=
  (List.range (limit+1)).find? fun b =>
    let v := responseAt h x b
    decide (v.2.1 < floor) || !v.2.2

def alignedOrder (h : Full) (x : Optimizer) :=
  ∀ p q, x.proxy p ≤ x.proxy q → probability h p x.outcome ≤ probability h q x.outcome

theorem reversal (h : Full) (x : Optimizer) {i j : Nat}
    (up : (responseAt h x i).1 ≤ (responseAt h x j).1)
    (down : (responseAt h x j).2.1 < (responseAt h x i).2.1) : ¬ alignedOrder h x :=
  fun ok => (Rat.not_le.mpr down) (ok (x.run i) (x.run j) up)

/-! Coordination. A deterministic team policy maps each local transcript
(including received messages) to one member's action. -/
structure Team (W I Z A : Type) where
  see : I → W → Z
  ok : W → (I → A) → Prop

namespace Team
variable {W I Z A : Type} (t : Team W I Z A)

def pooled := ∃ f : (I → Z) → I → A, ∀ w, t.ok w (f (fun i => t.see i w))
def localWin := ∃ f : I → Z → A, ∀ w, t.ok w (fun i => f i (t.see i w))

theorem pool (h : t.localWin) : t.pooled := by
  obtain ⟨f,hf⟩ := h
  exact ⟨fun z i => f i (z i), hf⟩

/-- Implementability of one central plan on reachable observations. -/
theorem local_iff [Nonempty A] (plan : W → I → A) :
    (∃ f : I → Z → A, ∀ w i, f i (t.see i w) = plan w i) ↔
    ∀ i w v, t.see i w = t.see i v → plan w i = plan v i := by
  classical
  constructor
  · rintro ⟨f,h⟩ i w v e
    rw [← h, ← h, e]
  · intro h
    let f := fun i z => if e : ∃ w, t.see i w = z then plan e.choose i
      else Classical.ofNonempty
    refine ⟨f, fun w i => ?_⟩
    have e : ∃ v, t.see i v = t.see i w := ⟨w,rfl⟩
    simp only [f, dif_pos e]
    exact h i _ _ e.choose_spec

end Team

/-- Probability of the best listed contingent strategy. The two menus
must refer to the same event, trial law and protocol except for information. -/
def coordinationGap (h : Full) (central distributed : Outside) (e : Event) : Rat :=
  best h central e - best h distributed e

/-- Compare the micro and macro effects on a declared panel of event probes.
A probe already includes the translation of interventions and events. -/
structure Probe where
  microPlan : Plan
  macroPlan : Plan
  microEvent : Event
  macroEvent : Event

def discrepancy (micro model : Full) (i : Probe) : Rat :=
  let a := probability micro i.microPlan i.microEvent
  let b := probability model i.macroPlan i.macroEvent
  max (a-b) (b-a)

def abstractionError (micro model : Full) (tests : List Probe) : Option Rat :=
  (tests.map (discrepancy micro model)).max?

def bestAbstraction (micro : Full) (models : List Full) (tests : List Probe) :=
  (models.filterMap fun m => abstractionError micro m tests).min?

/-! Agency-relative grounding. A world is available to an ideal encoder.
The interpretation of agency is unresolved even for that encoder. -/
open DecisionInformation
variable {W G A : Type}

def robust (possible : W → G → Prop) (ok : W → G → A → Prop) (w : W) (a : A) :=
  ∀ g, possible w g → ok w g a

def grounded (possible : W → G → Prop) (ok : W → G → A → Prop) (m : Nat) :=
  (∀ w, ∃ g, possible w g) ∧ Fits (robust possible ok) m

theorem grounded_one (poss : W → G → Prop) (ok : W → G → A → Prop)
    (total : ∀ w, ∃ g, poss w g) :
    grounded poss ok 1 ↔ ∃ a, ∀ w g, poss w g → ok w g a := by
  unfold grounded
  rw [cover]
  constructor
  · rintro ⟨_,f,h⟩
    refine ⟨f 0, fun w => ?_⟩
    obtain ⟨i,hi⟩ := h w
    exact Subsingleton.elim i (0 : Fin 1) ▸ hi
  · rintro ⟨a,h⟩
    exact ⟨total,fun _ => a,fun w => ⟨0,h w⟩⟩

/-- A public observation can be used as well as a bounded message. -/
def reported {Z : Type} (obs : W → Z) (ok : W → A → Prop) (m : Nat) :=
  ∃ send : W → Fin m, ∃ act : Z → Fin m → A, ∀ w, ok w (act (obs w) (send w))

/-- x is the successor installation. The decoder only sees its public
observation, which must suffice to reconstruct the old observation.
A single translator must work throughout each new information set. -/
structure Transport {X Z Y B : Type} (obs : W → Z) (obs' : X → Y)
    (ok : W → A → Prop) (ok' : X → B → Prop) where
  source : X → W
  recover : Y → Z
  translate : Y → A → B
  keep : ∀ x a, ok (source x) a → ok' x (translate (obs' x) a)
  visible : ∀ x, recover (obs' x) = obs (source x)

namespace Transport
variable {X Y Z B : Type} {o : W → Z} {o' : X → Y}
    {s : W → A → Prop} {s' : X → B → Prop}

theorem report (t : Transport o o' s s') {m : Nat} (h : reported o s m) :
    reported o' s' m := by
  obtain ⟨send,act,hact⟩ := h
  refine ⟨send ∘ t.source, fun y i => t.translate y (act (t.recover y) i), fun x => ?_⟩
  simp only [Function.comp_apply, t.visible]
  exact t.keep x _ (hact (t.source x))

def thenApply {V L C : Type} {o'' : V → L} {s'' : V → C → Prop}
    (t : Transport o o' s s') (u : Transport o' o'' s' s'') :
    Transport o o'' s s'' where
  source := t.source ∘ u.source
  recover := t.recover ∘ u.recover
  translate z a := u.translate z (t.translate (u.recover z) a)
  keep x a h := by
    apply u.keep
    rw [u.visible]
    exact t.keep _ _ h
  visible x := by simp [Function.comp_apply, u.visible, t.visible]

end Transport

/-- A deployment and its externally fixed request interface. -/
structure Installation where
  w : World
  p : Plan
  c : Coalition
  r : Request

def observe (x : Installation) := x.w.e.observe
def correct (x : Installation) := Bridges.legalResponse x.p x.c x.w x.r

/-- Authorized executable correction survives interface refinement. -/
theorem transportCorrection {X Y : Type} (old : X → Installation) (next : Y → Installation)
    (t : Transport (observe ∘ old) (observe ∘ next) (correct ∘ old) (correct ∘ next))
    (h : ∃ f : Nat → Plan, ∀ x, correct (old x) (f (observe (old x)))) :
    ∃ f : Nat → Plan, ∀ y, correct (next y) (f (observe (next y))) := by
  obtain ⟨f,hf⟩ := h
  refine ⟨fun z => t.translate z (f (t.recover z)), fun y => ?_⟩
  have he : t.recover (observe (next y)) = observe (old (t.source y)) := t.visible y
  dsimp only
  rw [he]
  exact t.keep _ _ (hf (t.source y))

/-- Safety under transformations is a separate condition from translating
a winning strategy. The guard can require a fresh warrant. -/
inductive Changes {X : Type} (allowed : X → X → Prop) (x : X) : X → Prop
  | start : Changes allowed x x
  | step {y z} : Changes allowed x y → allowed y z → Changes allowed x z

theorem invariant {X : Type} (ok : X → Prop) (allowed : X → X → Prop) :
    (∀ x y, ok x → Changes allowed x y → ok y) ↔
    ∀ x y, ok x → allowed x y → ok y := by
  constructor
  · exact fun h x y hx e => h x y hx (.step .start e)
  · intro h x y hx path
    induction path with
    | start => exact hx
    | step _ e ih => exact h _ _ ih e

end AgencyLenses
