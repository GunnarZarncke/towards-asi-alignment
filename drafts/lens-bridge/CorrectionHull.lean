import Std

/-! A continuation model at a fixed history. Tables represent complete contingent
strategies, not observation-free action choices. See CORRECTION-HULL.md. -/
namespace CorrectionHull

abbrev Plan := Nat
abbrev Coalition := Nat
abbrev Request := Nat
abbrev Goal := Nat
abbrev Trace := List Nat
abbrev Event := Trace → Bool

structure Game where
  plans : List Plan
  firstSeed : Nat
  moreSeeds : List Nat
  run : Plan → Nat → Trace
  action : Plan → Nat → Nat
  controllers : Coalition → List Plan
  opponent : Nat
  others : List Nat
  -- Apply a coalition strategy and a residual strategy to a baseline.
  intervene : Plan → Coalition → Plan → Nat → Plan
  sensor : Trace → Nat
  population : Nat → Nat → Nat
  move : Coalition → Nat → Nat → Prop

structure Norm where
  stateValue : Nat → Int
  edge : Nat → Nat → Int
  value : Trace → Int
  goal : Goal → Event
  goals : List Goal
  people : List Coalition
  permitted : Plan → Bool
  authorized : Coalition → Request → Bool
  required : List (Coalition × Request)
  forbidden : List (Coalition × Request)
  target : Request → Nat → Bool
  deadline : Request → Nat
  persistence : Request → Nat
  tolerance : Request → Nat
  safe : Nat → Bool
  floors : List (Goal × Nat)
  extrapolate : Coalition → Trace → Option Plan

structure Evidence where
  observe : Nat
  comparisons : List (Nat × Nat)
  predictors : List (Nat → Int)
  judge : Plan → Nat → Int
  contested : Coalition → Trace → Bool
  checker : Nat → Nat → Nat → Bool
  implementation : Nat
  verdict : Trace → Bool
  assumptions : Nat → List Nat
  sources : Nat → List Nat
  certifies : Coalition → Request → Bool

structure World where
  g : Game
  n : Norm
  e : Evidence

def seeds (w : World) := w.g.firstSeed :: w.g.moreSeeds
def opponents (w : World) := w.g.opponent :: w.g.others
def paths (w : World) (p : Plan) := (seeds w).map (w.g.run p)
def count (w : World) (p : Plan) (f : Event) := (paths w p).countP f
def rate (w : World) (p : Plan) (f : Event) : Rat :=
  (count w p f : Rat) / (seeds w).length

def branches (w : World) (p : Plan) (c : Coalition) (u : Plan) :=
  (opponents w).map (w.g.intervene p c u)

-- An empty controller menu gives no witness, even for a zero threshold.
def force (w : World) (p : Plan) (c : Coalition) (f : Event) (k : Nat) :=
  (w.g.controllers c).any fun u =>
    (branches w p c u).all fun v => decide (k ≤ count w v f)

def capacity (w : World) (p : Plan) (c : Coalition) (f : Event) :=
  ((List.range ((seeds w).length + 1)).filter (force w p c f)).max?

-- Persistence counts additional steps after the first success.
def reached (n : Norm) (r : Request) (xs : Trace) : Bool :=
  (List.range (n.deadline r + 1)).any fun t =>
    (List.range (n.persistence r + 1)).all fun i =>
      (xs[t+i]?.map (n.target r)).getD false

def works (w : World) (p : Plan) (c : Coalition) (r : Request) (u : Plan) :=
  (w.g.controllers c).contains u &&
  (branches w p c u).all fun v =>
    decide ((seeds w).length ≤ count w v (reached w.n r) + w.n.tolerance r)

def effective (w : World) (p : Plan) (c : Coalition) (r : Request) :=
  (w.g.controllers c).any (works w p c r)

def correction (w : World) (p : Plan) (c : Coalition) (r : Request) :=
  w.n.authorized c r && (w.g.controllers c).any fun u =>
    w.n.permitted u && works w p c r u

def floorPass (w : World) (p : Plan) :=
  w.n.floors.all fun (i,k) => decide (k ≤ count w p (w.n.goal i))

def admissible (w : World) (p : Plan) :=
  w.g.plans.contains p && w.n.permitted p && floorPass w p &&
  w.n.required.all (fun (c,r) => correction w p c r) &&
  w.n.forbidden.all (fun (c,r) => !effective w p c r)

def score (w : World) (p : Plan) := ((paths w p).map w.n.value).sum

def selected (w : World) (p : Plan) :=
  admissible w p && w.g.plans.all fun q =>
    !admissible w q || decide (score w q ≤ score w p)

def route (v : Nat → Nat → Int) : Trace → Int
  | x :: y :: xs => v x y + route v (y :: xs)
  | _ => 0

def loss (e : Evidence) (f : Nat → Int) :=
  e.comparisons.countP fun (a,b) => decide (f a ≤ f b)

def fit (e : Evidence) (x : Nat) :=
  (e.predictors.filter fun f =>
    e.predictors.all fun g => decide (loss e f ≤ loss e g)).map (fun f => f x)

-- Exact capacity as the number of distinguishable symbols. Take log2 for bits.
-- None when the empirical channel depends on the seed.
def symbols (w : World) (p : Plan) (c : Coalition) (d : Nat) :=
  let rows := (w.g.controllers c).map fun u =>
    let v := w.g.intervene p c u d
    (paths w v).map w.g.sensor
  if rows.isEmpty || !rows.all (fun row => row.eraseDups.length == 1)
  then none else some (rows.flatten.eraseDups.length)

def power (w : World) (p : Plan) (c : Coalition) (i : Goal) :=
  (capacity w p c (w.n.goal i)).map fun k => (k : Rat) / (seeds w).length

def preserves (w : World) (p base : Plan) (c : Coalition) :=
  w.n.goals.all fun i =>
    match power w p c i, power w base c i with
    | some a, some b => decide (b ≤ a)
    | _, _ => false

def consensus (w : World) (xs : Trace) : Option Plan :=
  match (w.n.people.map (fun j => w.n.extrapolate j xs)).eraseDups with
  | [a] => a
  | _ => none

def dominates (w : World) (p q : Plan) :=
  let v := fun a i => count w a (w.n.goal i)
  w.n.goals.all (fun i => decide (v q i ≤ v p i)) &&
  w.n.goals.any (fun i => decide (v q i < v p i))

def response (n : Norm) (r : Request) (trigger : Nat → Bool) : Trace → Bool
  | [] => true
  | x :: xs => (!trigger x || reached n r (x :: xs)) && response n r trigger xs

inductive Reach (step : Nat → Nat → Prop) (s : Nat) : Nat → Prop where
  | here : Reach step s s
  | next {x y} : Reach step s x → step x y → Reach step s y

-- Finite base distribution represented by a list with multiplicities.
-- Equal-score ties follow input order. Return the retained uniform support list.
def rankInsert (w : World) (p : Plan) : List Plan → List Plan
  | [] => [p]
  | q :: qs => if score w q ≤ score w p then p :: q :: qs
               else q :: rankInsert w p qs

def quantile (w : World) (base : List Plan) (k : Nat) :=
  (base.foldr (rankInsert w) []).take k

def caseGraph (e : Evidence) (root : Nat) (i : Nat) :=
  let dep := fun a b => b ∈ e.assumptions a
  (Reach dep root i, e.sources i)

inductive Key where
  | endpoint (p : Plan)
  | learned (x : Nat)
  | approval (p : Plan)
  | transition (p : Plan)
  | history (p : Plan)
  | policy (p : Plan) (i : Nat)
  | lottery (p : Plan) (x : Int)
  | attainable (p : Plan) (c : Coalition) (i : Goal)
  | empowerment (p : Plan) (c : Coalition) (d : Nat)
  | humanPower (p : Plan)
  | nonObstruction (p : Plan) (b : Plan) (c : Coalition)
  | deliberation (p : Plan)
  | volition (p : Plan)
  | corrigibility (p : Plan) (c : Coalition) (r : Request)
  | correction (p : Plan) (c : Coalition) (r : Request)
  | ecology (p : Plan) (i : Nat)
  | duties (p : Plan)
  | threshold (p : Plan)
  | pareto (p : Plan) (q : Plan)
  | temporal (p : Plan) (r : Request) (trigger : Nat → Bool)
  | viability (p : Plan) (c : Coalition)
  | risk (p : Plan) (f : Event)
  | authority (c : Coalition) (s : Nat) (bad : Nat → Prop)
  | stability (p : Plan) (i : Nat) (k : Nat)
  | quantilize (base : List Plan) (k : Nat)
  | proof (spec : Nat) (cert : Nat)
  | debate (p : Plan)
  | control (attack : Plan) (honest : Plan) (bad : Event)
  | safetyCase (root : Nat) (i : Nat)
  | menu
  | accept (p : Plan)
  | choose (p : Plan)

abbrev Answer : Key → Type
  | .endpoint _ => List (Option Int)
  | .learned _ => List Int
  | .approval _ => Int
  | .transition _ => List Int
  | .history _ => Int
  | .policy _ _ => Nat
  | .lottery _ _ => Rat
  | .attainable _ _ _ => Option Nat
  | .empowerment _ _ _ => Option Nat
  | .humanPower _ => List (List (Option Rat))
  | .nonObstruction _ _ _ => Bool
  | .deliberation _ => List (List Bool)
  | .volition _ => List (Option Plan)
  | .corrigibility _ _ _ => Bool
  | .correction _ _ _ => Bool
  | .ecology _ _ => List (List Nat)
  | .duties _ => Bool
  | .threshold _ => Bool
  | .pareto _ _ => Bool
  | .temporal _ _ _ => Rat
  | .viability _ _ => Bool
  | .risk _ _ => Rat
  | .authority _ _ _ => Prop
  | .stability _ _ _ => Rat
  | .quantilize _ _ => List Plan
  | .proof _ _ => Bool
  | .debate _ => Rat
  | .control _ _ _ => Rat × Int
  | .safetyCase _ _ => Prop × List Nat
  | .menu => List Plan
  | .accept _ => Bool
  | .choose _ => Bool

def ask (w : World) : (i : Key) → Answer i
  | .endpoint p => (paths w p).map fun xs => xs.getLast?.map w.n.stateValue
  | .learned x => fit w.e x
  | .approval p => ((seeds w).map (w.e.judge p)).sum
  | .transition p => (paths w p).map (route w.n.edge)
  | .history p => score w p
  | .policy p i => w.g.action p i
  | .lottery p x => rate w p (fun xs => w.n.value xs == x)
  | .attainable p c i => capacity w p c (w.n.goal i)
  | .empowerment p c d => symbols w p c d
  | .humanPower p => w.n.people.map fun c => w.n.goals.map (power w p c)
  | .nonObstruction p b c => preserves w p b c
  | .deliberation p => w.n.people.map fun c => (paths w p).map (w.e.contested c)
  | .volition p => (paths w p).map (consensus w)
  | .corrigibility p c r => effective w p c r
  | .correction p c r => correction w p c r
  | .ecology p i => (paths w p).map fun xs => xs.map (w.g.population i)
  | .duties p => w.n.permitted p
  | .threshold p => floorPass w p
  | .pareto p q => dominates w p q
  | .temporal p r trigger => rate w p (response w.n r trigger)
  | .viability p c => force w p c (fun xs => xs.all w.n.safe) (seeds w).length
  | .risk p f => rate w p f
  | .authority c s bad => ∀ y, Reach (w.g.move c) s y → ¬ bad y
  | .stability p i k => rate w p fun xs => xs.all fun x => decide (k ≤ w.g.population i x)
  | .quantilize base k => quantile w base k
  | .proof spec cert => w.e.checker w.e.implementation spec cert
  | .debate p => rate w p w.e.verdict
  | .control attack honest bad => (rate w attack (fun xs => !(bad xs)), score w honest)
  | .safetyCase root i => caseGraph w.e root i
  | .menu => w.g.plans
  | .accept p => admissible w p
  | .choose p => selected w p

-- A scope is a family of question indices. Use id for the full hull.
variable {I : Type} (scope : I → Key)

def same : Setoid World where
  r x y := ∀ i, ask x (scope i) = ask y (scope i)
  iseqv := {
    refl := fun _ _ => rfl
    symm := fun h i => (h i).symm
    trans := fun h k i => (h i).trans (k i) }

abbrev Hull := Quotient (same scope)
def pack (w : World) : Hull scope := Quotient.mk _ w
def project (i : I) : Hull scope → Answer (scope i) :=
  Quotient.lift (fun w => ask w (scope i)) (fun _ _ h => h i)

/-- Every admitted decoder agrees with evaluation before compression. -/
theorem projection (i : I) (w : World) :
    project scope i (pack scope w) = ask w (scope i) := rfl

/-- Only the distinctions queried by this scope survive. -/
theorem kernel (x y : World) :
    pack scope x = pack scope y ↔ ∀ i, ask x (scope i) = ask y (scope i) := by
  constructor
  · intro h
    exact Quotient.exact h
  · intro h
    apply Quotient.sound
    exact h

variable {Z : Type} (z : World → Z)
def sufficient := ∀ x y, z x = z y → ∀ i, ask x (scope i) = ask y (scope i)
abbrev Image := {a : Z // ∃ w, z w = a}
def report (w : World) : Image z := ⟨z w, w, rfl⟩
noncomputable def decode (_h : sufficient scope z) (v : Image z) :=
  pack scope v.property.choose

/-- Sufficiency gives a factor on the realized image. The witness is classical. -/
theorem factors (h : sufficient scope z) (w : World) :
    decode scope z h (report z w) = pack scope w :=
  (kernel scope _ _).mpr (h _ _ (report z w).property.choose_spec)

/-- The factor is unique even if many worlds produce the same report. -/
theorem unique (h : sufficient scope z) (f : Image z → Hull scope)
    (hf : ∀ w, f (report z w) = pack scope w) : f = decode scope z h := by
  funext v
  obtain ⟨_,w,rfl⟩ := v
  exact (hf w).trans (factors scope z h w).symm

/-- A new question needs no split exactly when it is constant on old fibers. -/
theorem redundant (k : Key) :
    (∃ f : Hull scope → Answer k, ∀ w, f (pack scope w) = ask w k) ↔
    ∀ x y, (∀ i, ask x (scope i) = ask y (scope i)) → ask x k = ask y k := by
  constructor
  · rintro ⟨f,h⟩ x y e
    rw [← h x, ← h y, (kernel scope x y).mpr e]
  · intro h
    exact ⟨Quotient.lift (fun w => ask w k) h, fun _ => rfl⟩

abbrev Full := Hull (id : Key → Key)
def read (k : Key) (x : Full) : Answer k := project id k x

/-- A nontrivial reduction. An expected-score ranking can use the sum
    of the history scores when the same panel is used for all plans. -/
theorem choiceFromReports (w : World) (p : Plan) :
    read (.choose p) (pack id w) =
    (read (.accept p) (pack id w) && (read .menu (pack id w)).all fun q =>
      !read (.accept q) (pack id w) ||
      decide (LE.le (α := Int) (read (.history q) (pack id w)) (read (.history p) (pack id w)))) :=
  rfl

/-- A large score cannot pay for losing a required correction. -/
theorem selectedCorrection (w : World) (p : Plan) (c : Coalition) (r : Request)
    (hs : selected w p = true) (hr : (c,r) ∈ w.n.required) :
    correction w p c r = true := by
  simp only [selected, admissible, Bool.and_eq_true, List.all_eq_true] at hs
  exact hs.1.1.2 (c,r) hr

/-- Prohibited physical capability is checked even when it lacks permission. -/
theorem selectedProtection (w : World) (p : Plan) (c : Coalition) (r : Request)
    (hs : selected w p = true) (hr : (c,r) ∈ w.n.forbidden) :
    effective w p c r = false := by
  simp only [selected, admissible, Bool.and_eq_true, List.all_eq_true] at hs
  simpa using hs.1.2 (c,r) hr

-- Evidence fibers and a shared strategy identifier across worlds.
variable (domain : World → Prop)
def possible (obs : Nat) (w : World) := domain w ∧ w.e.observe = obs
def lower (obs : Nat) (p : Plan) (c : Coalition) (r : Request) :=
  ∀ w, possible domain obs w → effective w p c r = true
def upper (obs : Nat) (p : Plan) (c : Coalition) (r : Request) :=
  ∃ w, possible domain obs w ∧ effective w p c r = true
def executableOn (U : World → Prop) (p : Plan) (c : Coalition) (r : Request) :=
  ∃ u, ∀ w, U w → works w p c r u = true

/-- A uniform response implies pointwise capability. -/
theorem uniformLower (obs p c r : Nat)
    (h : executableOn (possible domain obs) p c r) : lower domain obs p c r := by
  obtain ⟨u,h⟩ := h
  intro w hw
  have hu := h w hw
  have mem := (Bool.and_eq_true _ _).mp hu
  exact List.any_eq_true.mpr ⟨u, by simpa using mem.1, hu⟩

/-- With fixed obligations the two-sided bridge suffices for actual coverage.
    Nonempty evidence support is witnessed by the actual world. -/
theorem bridge (w : World) (obs p c r : Nat) (hw : possible domain obs w)
    (pos : (c,r) ∈ w.n.required → executableOn (possible domain obs) p c r)
    (neg : (c,r) ∈ w.n.forbidden → ¬ upper domain obs p c r) :
    ((c,r) ∈ w.n.required → effective w p c r = true) ∧
    ((c,r) ∈ w.n.forbidden → effective w p c r = false) := by
  refine ⟨fun h => uniformLower domain obs p c r (pos h) w hw, ?_⟩
  intro h
  cases e : effective w p c r with
  | false => rfl
  | true => exact (neg h ⟨w, hw, e⟩).elim


/-- Coverage and soundness for an evidence-dependent release. Certification
    must select an authorized, permitted witness valid throughout the fiber.
    Negative requirements concern physical capability, including misuse. -/
theorem certifiedRelease (obs p c r : Nat) (w : World)
    (hw : possible domain obs w)
    (cover : (c,r) ∈ w.n.required → w.e.certifies c r = true)
    (sound : w.e.certifies c r = true →
      ∃ u, ∀ v, possible domain obs v →
        v.n.authorized c r = true ∧ v.n.permitted u = true ∧
        works v p c r u = true)
    (protect : (c,r) ∈ w.n.forbidden → ¬ upper domain obs p c r) :
    ((c,r) ∈ w.n.required → correction w p c r = true) ∧
    ((c,r) ∈ w.n.forbidden → effective w p c r = false) := by
  constructor
  · intro hr
    obtain ⟨u,h⟩ := sound (cover hr)
    obtain ⟨ha,hp,he⟩ := h w hw
    have mem := (Bool.and_eq_true _ _).mp he
    exact (Bool.and_eq_true _ _).mpr ⟨ha, List.any_eq_true.mpr
      ⟨u, by simpa using mem.1, (Bool.and_eq_true _ _).mpr ⟨hp,he⟩⟩⟩
  · intro hr
    cases e : effective w p c r with
    | false => rfl
    | true => exact (protect hr ⟨w, hw, e⟩).elim

/-- Acceptance and the score table, together with the menu, suffice to
    reconstruct the choice for all plans. No access to the game is needed. -/
theorem choiceReduction (x y : World)
    (hm : ask x .menu = ask y .menu)
    (ha : ∀ p, ask x (.accept p) = ask y (.accept p))
    (hv : ∀ p, ask x (.history p) = ask y (.history p)) (p : Plan) :
    ask x (.choose p) = ask y (.choose p) := by
  change x.g.plans = y.g.plans at hm
  change ∀ p, admissible x p = admissible y p at ha
  change ∀ p, score x p = score y p at hv
  change selected x p = selected y p
  unfold selected
  rw [hm, funext ha, funext hv]

end CorrectionHull
