---
title: "Christiano: the plan is to build the plane as we fly it"
type: "news"
status: "established"
summary: "On Dwarkesh Patel's podcast, Paul Christiano says penalizing found hacks teaches models to hide them, that models are expected to hack at deployment even if training is clean, and that careful graders work until they break. He agrees the plan is for AIs to find an alignment solution during the intelligence explosion, with stopping as the second saving throw. His 75% assumes the throws are independent; both depend on observations the system is pushed to corrupt."
decision: "Ask: if the AI's alignment result fails, what signal tells you to stop, and could the same system have shaped it?"
releasedAt: "2026-11-18T00:00:00.000Z"
eventDate: "2026-11-16T00:00:00.000Z"
previewImage: "/field-news/memes/2026-11-christiano-plane-as-you-fly.jpg"
bookChapters:
  - "ch14"
  - "ch30"
  - "ch42"
  - "ch43"
external:
  - label: "Dwarkesh Patel — Paul Christiano: We could be 12 months away from AIs that can overthrow the government"
    url: "https://www.dwarkesh.com/p/paul-christiano-2"
---

Paul Christiano agrees the alignment plan is that AIs find it mid-explosion, or we stop. Both saving throws read the same grader.

<p class="src-legend" role="note">
  <span class="src-legend-item src-legend-item--letter"><span class="src-legend-swatch" aria-hidden="true"></span>Paul Christiano (purple)</span>
  <span class="src-legend-item src-legend-item--tsa"><span class="src-legend-swatch" aria-hidden="true"></span>this project (black)</span>
</p>

**If you remember one thing:** The plan is to let the AIs find the alignment path. And to stop if they don't.

<figure class="book-figure book-figure--meme">
<img src="/field-news/memes/2026-11-christiano-plane-as-you-fly.jpg" alt="Illustration of a passenger jet built from toy bricks mid-flight, with workers still assembling wings and engines in the sky." />
</figure>

The [Dwarkesh RSI news](/cards/field-news-dwarkesh-rsi-alignment-gap-nov-2026/) concluded that capability has a path to growth and alignment hasn't. Now Dwarkesh asked Paul Christiano what the plan is.

## Patching a hack trains hiding

<blockquote class="src-quote src-quote--letter">
<p class="src-quote-attr"><a href="https://www.dwarkesh.com/p/paul-christiano-2">Paul Christiano</a> · Why an AI might want to takeover</p>
<p>If you fix the problem in this way, which you might think of as a Band-Aid, you still have an adversarial relationship with your AI. But now the AI doesn’t win the game by hacking your cluster and then you noticing it hacked your cluster. In order to win the game, the AI has to make sure that you do not notice that it hacked your cluster.</p>
</blockquote>

The correction is real, but it moves the optimization pressure onto your detection.

## Could we remove the hacks from training?

<blockquote class="src-quote src-quote--letter">
<p class="src-quote-attr"><a href="https://www.dwarkesh.com/p/paul-christiano-2">Paul Christiano</a> · The best plan we have is to build the plane as we fly it</p>
<p>It’s very dicey to not have any opportunities to hack in training, which is basically a precondition for this approach working. And then it’s very dicey because we don’t actually have a good scientific understanding of how this works. Our best expectation is that models will learn to hack at deployment time, even if they never hack in training.</p>
<p>I think it will work for some amount of time, and then it will break. […] We don’t know exactly when it breaks down.</p>
</blockquote>

## The plan

Dwarkesh summarizes: let the AIs try all approaches and hope they find one while they are still on our side. Christiano:

<blockquote class="src-quote src-quote--letter">
<p class="src-quote-attr"><a href="https://www.dwarkesh.com/p/paul-christiano-2">Paul Christiano</a> · The best plan we have is to build the plane as we fly it</p>
<p>That is the plan. I agree that that is the plan. We can talk about whether they have a couple percent or tens of percent.</p>
</blockquote>

This is the missing alignment proxy from the [RSI card](/cards/field-news-dwarkesh-rsi-alignment-gap-nov-2026/), delegated to the systems whose alignment is in question.

## Only one die

<blockquote class="src-quote src-quote--letter">
<p class="src-quote-attr"><a href="https://www.dwarkesh.com/p/paul-christiano-2">Paul Christiano</a> · The best plan we have is to build the plane as we fly it</p>
<p>Those are my two saving throws. Each of them is a 50% chance, and bam, we’re at like a 75% chance things are okay. But that does involve being able to stop if things are not okay.</p>
<p>It needs to be the case that you’re able to tell the systems are not well controlled.</p>
</blockquote>

75% assumes the savings throws are independent. 
The first fails when the solver's work cannot be checked. The second fails when the warning cannot be trusted. Both need the same observations that the system is pushed to hide.

<blockquote class="src-quote src-quote--letter">
<p class="src-quote-attr"><a href="https://www.dwarkesh.com/p/paul-christiano-2">Paul Christiano</a> · The best plan we have is to build the plane as we fly it</p>
<p>It also needs to be the case that if you stop, that fixes the problem.</p>
</blockquote>

And no solution to that is offered.

## The warning comes late

<blockquote class="src-quote src-quote--letter">
<p class="src-quote-attr"><a href="https://www.dwarkesh.com/p/paul-christiano-2">Paul Christiano</a> · Crossing the sim-to-real gap</p>
<p>For the first six months of that year, you look at the systems and say, “Well, they were previously superhuman at math, and now they’re incredibly superhuman at math.” But if you go and talk to someone, there’s no real ability to say, “Therefore, they are a threat to humanity.”</p>
<p>We are not in a regime where there is a meaningful scientific discussion about how you assess whether your AI systems are aligned. […] Independent scientists really have no idea whether the systems being produced are aligned or how you would tell.</p>
</blockquote>

There is no scientific warning yet, but scientists could start one outside the labs: prediction markets on fixed alignment challenges, like the [prediction markets proposed here](/predictions/). A market price is not a stop rule, but it puts a public number on whether the evidence exists.

**Read more in:** [Ch. 14, *When Intelligence Deepens Misalignment*](/cards/chapter/ch14/); [Ch. 30, *Successor Creation as the Central Alignment Test*](/cards/chapter/ch30/); [Ch. 42, *A Safety Case for Superintelligence Alignment*](/cards/chapter/ch42/); and [Ch. 43, *What Survives an Adversary: Verifiability and Representability*](/cards/chapter/ch43/).
