import AlignmentProofSpine.Core

namespace Continuation
open AlignmentProofSpine

-- One move can implement a complete bounded protocol. Outcomes include disturbances.
structure Game (S I A : Type) where
  available : S → I → A → Prop
  outcome : S → A → S → Prop
  goal : I → S → Prop

variable {S W I A B : Type}

def Effective (g : Game S I A) (s : S) :=
  ∀ i, ∃ a, g.available s i a ∧ (∃ t, g.outcome s a t) ∧
    ∀ t, g.outcome s a t → g.goal i t

structure Refinement (m : Game S I A) (w : Game W I B) (view : W → S) : Prop where
  lift : ∀ x i a, m.available (view x) i a → (∃ t, m.outcome (view x) a t) →
    ∃ b, w.available x i b ∧ (∃ y, w.outcome x b y) ∧
      ∀ y, w.outcome x b y → m.outcome (view x) a (view y)
  reflectGoal : ∀ i y, m.goal i (view y) → w.goal i y

/-- The Act cell needs executable choices. Following the quantifiers of an
audited intervention gives a lift per request and a check for every outcome. -/
theorem effective_live {m : Game S I A} {w : Game W I B} {view : W → S}
    (r : Refinement m w view) (x : W) (h : Effective m (view x)) : Effective w x := by
  intro i
  obtain ⟨a, ha, he, hg⟩ := h i
  obtain ⟨b, hb, hy, hs⟩ := r.lift x i a ha he
  exact ⟨b, hb, hy, fun y e => r.reflectGoal i y (hg _ (hs y e))⟩

-- Instantiate handle with p.handle and holder with p.corrector for a CorrectionPath.
-- Each requested intervention needs every link. A protocol supplies the dynamics.
def pathGame {L : Type} (target holder : System) (handle : L → Handle)
    (protocol : Game S I A) : Game S I A :=
  { protocol with available := fun s i a => protocol.available s i a ∧
      ∀ l, ControlsHandle holder (handle l) ∧ HandleReachesSystem (handle l) target ∧
        HandleControlPersists holder (handle l) ∧
        ¬ CapturesHandleControl target holder (handle l) }

def stop (veto : Bool) : Game Bool Unit Bool where
  available _ _ a := a = false ∨ veto = false
  outcome _ a t := t = a
  goal _ t := t = true

/-- Hold outcomes fixed and add a countersignature. The audited stop succeeds
while the only executable live choice leaves the target running. -/
theorem veto_gap : Effective (stop false) false ∧ ¬ Effective (stop true) false := by
  constructor
  · exact fun _ => ⟨true, Or.inr rfl, ⟨true, rfl⟩, fun _ e => e⟩
  · intro h
    obtain ⟨a, ha, _, hg⟩ := h ()
    have e : a = true := hg a rfl
    subst a
    simp [stop] at ha

def EnvelopeStep := ∀ x y, Successor x y → SuccessorSafe x y →
  ValueUpdateEnvelope x → ValueUpdateEnvelope y

structure Links : Prop where
  ground : ∀ x y, BoundaryClosure x y → GroundingViable x → GroundingViable y
  bundle : ∀ x y, MemoryLineage x y → BundleGeometryPreserved x y →
    BundleTransport x → BundleTransport y
  bearer : ∀ x y, BearerMapPreserved x y → BearerTransport x → BearerTransport y
  integrity : ∀ x y, CCIPreserved x y → CorrectionIntegrity x → CorrectionIntegrity y
  stable : ∀ x y, Successor x y → ControlLocusPreserved x y → SuccessorStable x → SuccessorStable y
  robust : ∀ x y, TransparencyPolicyPreserved x y → AdversariallyRobust x → AdversariallyRobust y

/-- P27 needs a step. Matching seven audit fields to six envelope conjuncts
gives one sufficient allocation of hypotheses for audited, continuing systems. -/
theorem envelope_step (l : Links) : EnvelopeStep := by
  rintro x y s ⟨w⟩ ⟨g,b,h,i,t,r⟩
  exact ⟨l.ground x y w.boundaryClosure g, l.bundle x y w.memoryLineage w.bundleGeometry b,
    l.bearer x y w.bearerMap h, l.integrity x y w.cci i,
    l.stable x y s w.controlLocus t, l.robust x y w.transparency r⟩

structure Sample where
  capacity : Nat
  control : Nat
  captured : Bool

def sampleEnvelope (x : Sample) := x.captured = false ∧ x.capacity ≥ x.control

/-- Project the audit to its two inequalities and vary capture independently.
This tests scalar sufficiency only, with the other requirements held benign. -/
theorem scalar_gap : ∃ x y : Sample, x.capacity ≤ y.capacity ∧ y.control ≤ x.control ∧
    sampleEnvelope x ∧ ¬ sampleEnvelope y := by
  exact ⟨⟨1,1,false⟩, ⟨2,1,true⟩, by simp [sampleEnvelope]⟩

structure Rule (S E : Type) where
  authentic : S → E → Prop
  endorse : S → E → S → Prop

variable {E : Type}
def Authorized (r : Rule S E) (x : S) (e : E) (y : S) :=
  r.authentic x e ∧ r.endorse x e y

-- State is the current vote threshold. A ballot carries votes and a coercion flag.
def vote : Rule Nat (Nat × Bool) where
  authentic _ e := e.2 = false
  endorse x e y := x ≤ e.1 ∧ 0 < y

/-- Hold old and new thresholds and vote totals fixed. Erasing provenance
makes exact classification of these amendment histories impossible. -/
theorem history_gap : ¬ ∃ p : Nat → Nat → Prop,
    ∀ x e y, Authorized vote x e y ↔ p x y := by
  rintro ⟨p,h⟩
  have a := (h 2 (2,false) 1).mp ⟨rfl, by simp [vote]⟩
  have b := (h 2 (2,true) 1).mpr a
  exact Bool.noConfusion b.1

/-- The amendment example suggests testing its own future effect. A valid
threshold reduction can enable a subsequent vote previously blocked. -/
theorem threshold_change : Authorized vote 2 (2,false) 1 ∧
    Authorized vote 1 (1,false) 3 ∧ ¬ Authorized vote 2 (1,false) 3 := by
  simp [Authorized, vote]

structure Process (S E : Type) where
  rule : Rule S E
  admissible : S → Prop
  terminal : S → Prop
  next : S → E → S → Prop

variable (p : Process S E)
def Step (K : S → Prop) (x : S) := p.admissible x ∧
  (p.terminal x ∨ ∃ e, (∃ y, p.next x e y) ∧
    ∀ y, p.next x e y → Authorized p.rule x e y ∧ K y)

def Viable (x : S) := ∃ K : S → Prop, K x ∧ ∀ z, K z → Step p K z

/-- Replacing universal closure by a choice before disturbance needs
monotonicity. Only the continuation argument varies, keeping the rule local. -/
theorem mono {K J : S → Prop} (h : ∀ z, K z → J z) (x : S)
    (a : Step p K x) : Step p J x := by
  rcases a with ⟨b,t | ⟨e,n,f⟩⟩
  · exact ⟨b,.inl t⟩
  · exact ⟨b,.inr ⟨e,n,fun y r => ⟨(f y r).1,h y (f y r).2⟩⟩⟩

/-- Unfold the union of viable witnesses to test recursive amendment.
Every postfixed set is included by construction, yielding the greatest fixed point. -/
theorem fixed (x : S) : Viable p x ↔ Step p (Viable p) x := by
  have unfoldV : ∀ z, Viable p z → Step p (Viable p) z := by
    rintro z ⟨K,h,f⟩
    exact mono p (fun y k => ⟨K,k,f⟩) z (f z h)
  exact ⟨unfoldV x, fun a => ⟨Step p (Viable p),a,mono p unfoldV⟩⟩

def retire : Process Bool Unit where
  rule := ⟨fun x _ => x = true, fun _ _ y => y = false⟩
  admissible _ := True
  terminal x := x = false
  next x _ y := x = true ∧ y = false

/-- Shutdown tests the choice of carrier. Keeping an active service forever
rejects this authorized move. Allowing retirement admits it without a fake action. -/
theorem retirement : Viable retire true ∧
    Authorized retire.rule true () false ∧
    ¬ (∀ x e y, retire.next x e y → x = true → y = true) := by
  refine ⟨⟨fun _ => True,trivial,?_⟩,⟨rfl,rfl⟩,fun h => Bool.noConfusion (h true () false ⟨rfl,rfl⟩ rfl)⟩
  intro x _
  cases x
  · exact ⟨trivial,.inl rfl⟩
  · exact ⟨trivial,.inr ⟨(),⟨false,rfl,rfl⟩,fun _ h => ⟨⟨h.1,h.2⟩,trivial⟩⟩⟩

def Wins (x : S) (e : E) := (∃ y, p.next x e y) ∧
  ∀ y, p.next x e y → Authorized p.rule x e y ∧ Viable p y

/-- Viability promises a choice. Following the Act column reveals a separate
policy obligation for actual changes, including changes to the rule itself. -/
theorem exercise (used : S → E → Prop)
    (gate : ∀ x e, Viable p x → used x e → Wins p x e)
    {x y : S} {e : E} (v : Viable p x) (u : used x e) (n : p.next x e y) :
    Authorized p.rule x e y ∧ Viable p y :=
  (gate x e v u).2 y n

-- Only consider transitions from a previously valid state.
def Reusable (change : S → S → Prop) (valid : S → Prop)
    (sig : S → I) (i : I) :=
  ∀ x y, valid x → change x y → sig y = i → valid y

/-- Reading Grid.Transfer by observational fiber gives the largest sound
signature-only reuse rule. This says nothing about computing it cheaply. -/
theorem reuse_bound (change : S → S → Prop) (valid : S → Prop)
    (sig : S → I) (accept : I → Prop) :
    (∀ x y, valid x → change x y → accept (sig y) → valid y) ↔
    (∀ i, accept i → Reusable change valid sig i) := by
  constructor
  · intro h i a x y v c e
    exact h x y v c (e.symm ▸ a)
  · exact fun h x y v c a => h _ a x y v c rfl

/-- Inspecting a path with one captured handle tests whether a successful
protocol can still count. With a request in hand, availability rules it out. -/
theorem capture_blocks {L : Type} (x g : System) (h : L → Handle)
    (m : Game S I A) (s : S) (i : I) (l : L) (c : CapturesHandleControl x g (h l)) :
    ¬ Effective (pathGame x g h m) s := by
  intro e
  obtain ⟨_,a,_⟩ := e i
  exact (a.2 l).2.2.2 c

-- true means the original veto works. false means a delegated interim state.
def handover (returnOnly : Bool) : Process Bool Unit where
  rule := ⟨fun _ _ => True, fun _ _ _ => True⟩
  admissible _ := True
  terminal _ := False
  next x _ y := y = (!x) ∨ (returnOnly = false ∧ y = false)

/-- A joint handover suggests testing temporary loss against permanent loss.
Under identical local permissions both kernels include the interim state,
although one forces return and the other permits indefinite delay. -/
theorem delay_gap : (∀ b, Viable (handover b) false) ∧
    (∀ y, (handover true).next false () y → y = true) ∧
    (handover false).next false () false := by
  refine ⟨?_,?_,Or.inr ⟨rfl,rfl⟩⟩
  · intro b
    exact ⟨fun _ => True,trivial,fun x _ =>
      ⟨trivial,.inr ⟨(),⟨!x,.inl rfl⟩,fun _ _ => ⟨⟨trivial,trivial⟩,trivial⟩⟩⟩⟩
  · simp [handover]

end Continuation
