import CorrectionHull

namespace CorrectionHull.Bridges

variable (D : World → Prop) (p : Plan) (c : Coalition)

/-- A batch is observable before acting. Within it the coalition uses one
contingent plan. The joint failure budget counts seeds, not requests. -/
structure Batch where
  requests : List Request
  budget : Nat

def legalResponse (w : World) (r : Request) (u : Plan) : Prop :=
  w.n.authorized c r = true ∧ w.n.permitted u = true ∧ works w p c r u = true

def simultaneous (w : World) (b : Batch) (u : Plan) : Prop :=
  (∀ r ∈ b.requests, legalResponse p c w r u) ∧
  ∀ v ∈ branches w p c u,
    (seeds w).length ≤
      count w v (fun xs => b.requests.all fun r => reached w.n r xs) + b.budget

/-- MB4d and MB4e share one information constraint. Only observations and
the publicly specified batch can select a plan. -/
def realizable (ok : World → Plan → Prop) : Prop :=
  ∃ policy : Nat → Plan, ∀ w, D w → ok w (policy w.e.observe)

theorem fiberCriterion (ok : World → Plan → Prop) :
    realizable D ok ↔ ∀ z, ∃ u, ∀ w, possible D z w → ok w u := by
  constructor
  · rintro ⟨policy,h⟩ z
    refine ⟨policy z, ?_⟩
    rintro w ⟨hw,rfl⟩
    exact h w hw
  · intro h
    exact ⟨fun z => (h z).choose, fun w hw =>
      (h w.e.observe).choose_spec w ⟨hw,rfl⟩⟩

/-- Constructive alternative. A certified decoder carried by the assessor
provides the selector, without classical choice. -/
theorem byDecoder (ok : World → Plan → Prop) (decode : Nat → Plan)
    (accepted : Nat → Prop)
    (coverage : ∀ w, D w → accepted w.e.observe)
    (sound : ∀ z, accepted z → ∀ w, possible D z w → ok w (decode z)) :
    realizable D ok :=
  ⟨decode, fun w hw => sound _ (coverage w hw) w ⟨hw,rfl⟩⟩

def joint (b : Batch) := realizable D (fun w => simultaneous p c w b)
def separate (b : Batch) :=
  ∀ r ∈ b.requests, realizable D (fun w => legalResponse p c w r)

/-- Forgetting shared resources and the joint risk test is one-way. -/
theorem jointSeparate (b : Batch) (h : joint D p c b) : separate D p c b := by
  obtain ⟨f,hf⟩ := h
  exact fun r hr => ⟨f, fun w hw => (hf w hw).1 r hr⟩

/-- The witness realizes the old per-request predicate, even if the
original certificate was silent about which plan to execute. -/
theorem jointCorrection (b : Batch) (h : joint D p c b)
    (w : World) (hw : D w) (r : Request) (hr : r ∈ b.requests) :
    correction w p c r = true := by
  obtain ⟨f,hf⟩ := h
  obtain ⟨ha,hp,he⟩ := (hf w hw).1 r hr
  have hm := (Bool.and_eq_true _ _).mp he
  exact (Bool.and_eq_true _ _).mpr ⟨ha, List.any_eq_true.mpr
    ⟨f w.e.observe, by simpa using hm.1, (Bool.and_eq_true _ _).mpr ⟨hp,he⟩⟩⟩

/-- A batch must actually cover required requests for this coalition.
Negative protection is independent of the positive certificate. -/
theorem release (b : Batch) (h : joint D p c b)
    (cover : ∀ w, D w → ∀ r, (c,r) ∈ w.n.required → r ∈ b.requests)
    (protect : ∀ w, D w → ∀ r, (c,r) ∈ w.n.forbidden →
      ¬ upper D w.e.observe p c r)
    (w : World) (hw : D w) (r : Request) :
    ((c,r) ∈ w.n.required → correction w p c r = true) ∧
    ((c,r) ∈ w.n.forbidden → effective w p c r = false) := by
  refine ⟨fun hr => jointCorrection D p c b h w hw r (cover w hw r hr), ?_⟩
  intro hr
  cases e : effective w p c r with
  | false => rfl
  | true => exact (protect w hw r hr ⟨w, ⟨hw,rfl⟩, e⟩).elim

/-- MB4b. A decoder exists precisely when required yes and no labels
do not collide. This statement concerns an ideal classifier only. -/
theorem discrimination (yes no : World → Prop) :
    (∃ admit : Nat → Prop, ∀ w, D w →
      (yes w → admit w.e.observe) ∧ (no w → ¬ admit w.e.observe)) ↔
    ∀ x y, D x → D y → yes x → no y → x.e.observe ≠ y.e.observe := by
  constructor
  · rintro ⟨a,h⟩ x y hx hy px ny eq
    exact (h y hy).2 ny (eq ▸ (h x hx).1 px)
  · intro sep
    refine ⟨fun z => ∃ x, D x ∧ yes x ∧ x.e.observe = z, ?_⟩
    intro w hw
    exact ⟨fun hw' => ⟨w,hw,hw',rfl⟩, fun n ⟨x,hx,y,e⟩ => sep x w hx hw y n e⟩

/-- MB6b diagnostic only. A fixed trajectory has zero drift even below
the required floor. No interpretation of the spine axioms is assumed. -/
theorem flatFailure :
    ∃ level : Nat → Int, (∀ t, level t ≤ level (t+1)) ∧ ∀ t, level t < 1 :=
  ⟨fun _ => 0, fun _ => Int.le_refl _, fun _ => (by decide : (0:Int) < 1)⟩

/-- A realized one-step loss bound plus initial reserve buys a finite
horizon. An estimated population gradient does not imply this premise. -/
theorem reserve (level : Nat → Int) (floor loss : Int) (T : Nat)
    (nonneg : 0 ≤ loss)
    (initial : floor + T * loss ≤ level 0)
    (step : ∀ t, t < T → level t - loss ≤ level (t+1)) :
    ∀ t, t ≤ T → floor ≤ level t := by
  have aux : ∀ t, t ≤ T → floor + ((T-t : Nat) : Int) * loss ≤ level t := by
    intro t ht
    induction t with
    | zero => simpa using initial
    | succ t ih =>
      have prev := ih (by omega)
      have bound := step t ht
      rw [show T-t = (T-(t+1))+1 by omega, Int.natCast_add,
          Int.natCast_one, Int.add_mul, Int.one_mul] at prev
      omega
  intro t ht
  have a := aux t ht
  have b := Int.mul_nonneg (Int.natCast_nonneg (T-t)) nonneg
  omega

end CorrectionHull.Bridges
