import Init

namespace Grid

inductive Row where
  | standing | floors | instruments | ranking | closure | assurance

inductive Role where
  | specify | construct | identify | certify | plan | act | preserve

-- One ambient world and action type prevent silently changing the deployment.
structure Contract (W A Y : Type) where
  scope : W → Prop
  intended : W → Prop
  target : W → Prop
  start : W → Prop
  build : W → W
  observe : W → Y
  pass : Y → Prop
  allowed : W → A → Prop
  next : W → A → W → Prop
  change : W → W → Prop
  reuse : W → W → Prop
  fresh : W → Prop
  use : W → W → Prop

variable {W A Y : Type} (c : Contract W A Y)

def Valid (w : W) := c.scope w ∧ c.target w

def Obligation : Role → Prop
  | .specify => ∀ w, c.scope w → (c.target w ↔ c.intended w)
  | .construct => ∀ w, c.start w → Valid c (c.build w)
  | .identify => ∀ x y, c.scope x → c.scope y → c.observe x = c.observe y →
      (c.target x ↔ c.target y)
  | .certify => ∀ w, c.scope w → c.pass (c.observe w) → c.target w
  | .plan => ∃ policy : Y → A, ∀ w, c.scope w → c.pass (c.observe w) →
      c.allowed w (policy (c.observe w))
  | .act => ∀ w a, Valid c w → c.allowed w a →
      (∃ z, c.next w a z) ∧ ∀ z, c.next w a z → Valid c z
  | .preserve => ∀ w z, Valid c w → c.change w z → Valid c z

def Cell (rows : Row → Contract W A Y) (r : Row) (s : Role) :=
  Obligation (rows r) s

def Transfer := ∀ x y, Valid c x → c.change x y → c.reuse x y → Valid c y

def Reassess :=
  ∀ x y, Valid c x → c.change x y → c.use x y →
    c.reuse x y ∨ (c.fresh y ∧ c.scope y ∧ c.pass (c.observe y))

theorem safe_use (hc : Obligation c .certify) (ht : Transfer c) (hr : Reassess c)
    (x y : W) (hx : Valid c x) (h : c.change x y) (hu : c.use x y) :
    Valid c y := by
  rcases hr x y hx h hu with old | ⟨_, hs, hp⟩
  · exact ht x y hx h old
  · exact ⟨hs, hc y hs hp⟩

#print axioms safe_use
end Grid
