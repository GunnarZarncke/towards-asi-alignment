---
title: "Who can change the release rule?"
type: "news"
status: "established"
summary: "Krier separates implementation from oversight. Drexler suggests humans could retain the deployment decision. TSA asks whether the system proposing a release can waive the review."
decision: "Trace every route to release, including changes to the approval rule."
releasedAt: "2026-12-12T00:00:00.000Z"
eventDate: "2026-12-11T00:00:00.000Z"
previewImage: "/field-news/memes/2026-12-krier-intelligence-as-a-resource.jpg"
bookChapters:
  - "ch09"
  - "ch30"
external:
  - label: "Sébastien Krier — Intelligence as a Resource"
    url: "https://arxiv.org/abs/2612.04545"
  - label: "K. Eric Drexler — New paper: “Intelligence as a Resource”"
    url: "https://aiprospects.substack.com/p/new-paper-intelligence-as-a-resource"
---

Krier on automating implementation, Drexler on who decides what ships.

<p class="src-legend" role="note">
  <span class="src-legend-item src-legend-item--math"><span class="src-legend-swatch" aria-hidden="true"></span>Krier (orange)</span>
  <span class="src-legend-item src-legend-item--zvi"><span class="src-legend-swatch" aria-hidden="true"></span>Drexler (green)</span>
  <span class="src-legend-item src-legend-item--tsa"><span class="src-legend-swatch" aria-hidden="true"></span>this project (black)</span>
</p>

**If you remember one thing:** If a release needs a second signature, who can waive that requirement?

<blockquote class="src-quote src-quote--math">
<p class="src-quote-attr"><a href="https://arxiv.org/abs/2612.04545">Sébastien Krier</a> · Intelligence as a Resource, §5</p>
<p>Humans can step out of the implementation loop without surrendering guidance or monitoring.</p>
</blockquote>

<blockquote class="src-quote src-quote--zvi">
<p class="src-quote-attr"><a href="https://aiprospects.substack.com/p/new-paper-intelligence-as-a-resource">K. Eric Drexler</a> · New paper: “Intelligence as a Resource”</p>
<p>A single model can run as many instances, each with its own context, tools, permissions and role; specialization can structure systems even when their components share a foundation model.</p>
<p>…</p>
<p>As implementation is automated, human roles can shift toward setting objectives, defining acceptance criteria and deciding what is deployed.</p>
</blockquote>

## Who can change the release rule?

<figure class="book-figure book-figure--meme">
<img src="/field-news/memes/2026-12-krier-intelligence-as-a-resource.jpg" alt="Distracted boyfriend meme: AI labs look at RSI while deploy control is neglected." />
</figure>

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch09/">this project</a> · Ch. 9, Composite Boundaries and Responsibility</p>
<p>To assess that design, ask which actors can bring about a consequential action, including by delegating authority or changing the rules that govern it.</p>
</blockquote>

Krier has come up with a genuinely new type of alignment that is closest to [robust invariance](/cards/lens/robust-invariance/) that composes with [non-compensatory constraint](/cards/lens/non-compensatory-constraint/).

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/lens/divided-authority/">this project</a> · Divided authority</p>
<p>In the Lean example, both protocols require a reviewer for direct release from the initial state. Only the amendable protocol lets the proposer reach release alone, by granting itself authority first.</p>
</blockquote>

It is incompatible with a large class of [correction](/cards/lens/correction-relation/) requirements, though.

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch26/">this project</a> · Ch. 26, Correction-Channel Integrity</p>
<p>A correction signal changes the system for the right reason, through a pathway whose authority, meaning, and causal effect are preserved.</p>
</blockquote>

And what if the release is the next model?

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch30/">this project</a> · Ch. 30, Successor Creation as the Central Alignment Test</p>
<p>The successor test asks whether those powers still let humans redirect or stop development and deployment after the handoff.</p>
</blockquote>

**Read more in:** [Ch. 9, *The Real Agent May Be Composite*](/cards/chapter/ch09/); and [Ch. 30, *Successor Creation as the Central Alignment Test*](/cards/chapter/ch30/).
