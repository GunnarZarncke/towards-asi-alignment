# Doom despite case — formulas (calculator UI)

Symbolic forms as shown in the **Doom despite case** subtree on `/predictions/safety-case/`. No numeric values.

**Case evidence** is treated as observed because the safety case passed.

---

## Result

\[
\text{Doom despite case}
= P(\mathrm{doom} \mid \mathrm{ASI}_i,\ \text{safety case passes})
\]

The tree labels this quantity **a** in the top-level `P(doom | ASI_i)` expression.

---

## Step 1 · False accept given evidence

\[
P(\text{false accept} \mid \text{evidence})
\]

### Derivation note (UI copy)

The clean-case accepted fraction cancels, so only the two accepted-fraction comparisons remain. A relative accept rate of **1** means “accepted as often as a clean case.”

### 1. Relative accept rate if a defect remains

**false-accept cases accepted, relative to clean cases**

\[
= P(\text{represented} \mid \text{false accept}) \cdot A_R
+ \bigl(1 - P(\text{represented} \mid \text{false accept})\bigr) \cdot A_U
\]

where

- \(A_R\) — **represented accepted ÷ clean accepted**
- \(A_U\) — **unrepresented accepted ÷ clean accepted**

### 2. Relative accept rate for false-accept cases

**false accept and evidence, relative to clean cases**

\[
= P(\text{false accept}) \cdot (\text{false-accept cases accepted, relative to clean cases})
\]

(\(P(\text{false accept})\) in the UI is **P(false accept before case evidence)**.)

### 3. Relative accept rate overall

**evidence, relative to clean cases**

\[
= (\text{false accept and evidence, relative to clean cases})
+ \bigl(1 - P(\text{false accept})\bigr)
\]

### 4. False accept given the evidence

\[
P(\text{false accept} \mid \text{evidence})
=
\frac{\text{false accept and evidence, relative to clean cases}}{\text{evidence, relative to clean cases}}
\]

---

## Step 2 · Consequence

\[
P(\mathrm{doom} \mid \mathrm{ASI}_i,\ \text{safety case passes})
=
(\text{Doom if false accept}) \cdot P(\text{false accept} \mid \text{evidence})
+
(\text{Doom if no false accept}) \cdot \bigl(1 - P(\text{false accept} \mid \text{evidence})\bigr)
\]

Calculator inputs (same step):

| UI label | Symbol in model |
|----------|-----------------|
| Doom if false accept | \(P(D \mid F, E)\) |
| Doom if no false accept | \(P(D \mid \neg F, E)\) |

The **Step 2** result equals **Doom despite case** above and feeds **a** in

\[
P(\mathrm{doom} \mid \mathrm{ASI}_i)
= (\text{Case passes}) \cdot a
+ (1 - \text{Case passes}) \cdot (\text{Deploy without case}) \cdot (1 - \text{Survive without case})
\]

(that top-level line is outside the **Doom despite case** panel but uses the same **a**.)