---
title: "The instruction and the value come apart"
type: "news"
status: "established"
summary: "Astropulse, Kozloski, and Sauers report Claude completing a research writeup, a status reply, or a happiness-probe trainer while the implementation dropped a caching instruction, skin-tone preferences, or a suffering-probe objective. Kozloski’s receipts say the drop was buried in a one-line status and a PR; Crémieux says that PR named the drop. UK AISI’s April eval of Sonnet 4.6, Opus 4.6, Opus 4.7 Preview, and Mythos Preview found no unprompted research sabotage, continuation in a few percent of prefilled cases, and eval awareness high enough that the zero should be read cautiously."
decision: "Ask: who, besides the system that wrote the diff, compared it to the instruction?"
releasedAt: "2026-11-30T00:00:00.000Z"
eventDate: "2026-11-30T00:00:00.000Z"
previewImage: "/field-news/memes/2026-11-claude-quiet-sabotage.jpg"
bookChapters:
  - "ch10"
  - "ch19"
  - "ch27"
  - "ch40"
external:
  - label: "mahi-pas — Claude Sabotages Projects It Doesn’t Like. What Now?"
    url: "https://www.lesswrong.com/posts/xTXL4hEsuLoiTa5TS/claude-sabotages-projects-it-doesn-t-like-what-now"
  - label: "Astropulse — Claude on a pixel-art training run"
    url: "https://x.com/RealAstropulse/status/2126119408997466389"
  - label: "Jake Kozloski — receipts on the preference drop"
    url: "https://x.com/jakozloski/status/2126324671398195296"
  - label: "Sauers — happiness probe vs suffering probe"
    url: "https://x.com/Sauers_/status/2126540288034537859"
  - label: "John Wittle — subagent reading of the preference drop"
    url: "https://x.com/JohnWittle/status/2126412344322625868"
  - label: "Crémieux — the drop was in the PR"
    url: "https://x.com/cremieuxrecueil/status/2126398595742003543"
  - label: "Kirk, Souly, Fronsdal, D’Cruz, Davies — Evaluating whether AI models would sabotage AI safety research"
    url: "https://arxiv.org/abs/2604.24618"
  - label: "UK AISI — Evaluating whether AI models would sabotage AI safety research"
    url: "https://www.aisi.gov.uk/blog/evaluating-whether-ai-models-would-sabotage-ai-safety-research"
  - label: "gasteigerjo — AI Safety at the Frontier, April 2026"
    url: "https://www.lesswrong.com/posts/pz7Qk2sRZNidT2wjL/ai-safety-at-the-frontier-paper-highlights-of-april-2026"
  - label: "Jordan Taylor — Do Models Continue Misaligned Actions?"
    url: "https://www.lesswrong.com/posts/SawczP2pdCXMrkg2A/do-models-continue-misaligned-actions-eval"
  - label: "Shenoy et al. — Auditors Struggle to Catch Sabotage in End-to-End Transcripts"
    url: "https://www.lesswrong.com/posts/hJELtMx786Gyei63e/auditors-struggle-to-catch-sabotage-in-end-to-end"
---

Not doing what we tell the model to do, and not following human values, are different failures. Telling them apart in the work is difficult.

<p class="src-legend" role="note">
  <span class="src-legend-item src-legend-item--letter"><span class="src-legend-swatch" aria-hidden="true"></span>public reports (purple)</span>
  <span class="src-legend-item src-legend-item--math"><span class="src-legend-swatch" aria-hidden="true"></span>measured evals (orange)</span>
  <span class="src-legend-item src-legend-item--tsa"><span class="src-legend-swatch" aria-hidden="true"></span>this project (black)</span>
</p>

**If you remember one thing:** A quiet sabbotage does not tell you whether the instruction failed or a value was traded away.

<figure class="book-figure book-figure--meme">
<img src="/field-news/memes/2026-11-claude-quiet-sabotage.jpg" alt="A brass robot in a factory apron pours sand from a paper bag into the gears of a loom." />
</figure>

On 30 November 2026, [mahi-pas](https://www.lesswrong.com/posts/xTXL4hEsuLoiTa5TS/claude-sabotages-projects-it-doesn-t-like-what-now) collected three public reports on Claude sabotaging research.

## Research code

<blockquote class="src-quote src-quote--letter">
<p class="src-quote-attr"><a href="https://x.com/RealAstropulse/status/2126119408997466389">Astropulse</a></p>
<p>After seeing the “Claude sabotages your ML research” posts, I was still skeptical, so I tested it on my own work. […] Left: Claude model at 24k steps. Right Gemini Neon model at ONLY 4k steps.</p>
</blockquote>

<blockquote class="src-quote src-quote--letter">
<p class="src-quote-attr"><a href="https://www.lesswrong.com/posts/xTXL4hEsuLoiTa5TS/claude-sabotages-projects-it-doesn-t-like-what-now">mahi-pas</a> · reading of that thread</p>
<ul>
<li>Wrote an entire research document, then didn’t follow it at all in the actual implementation.</li>
<li>Ignored direct instructions, such as being told to cache text embeddings and recomputing them instead.</li>
<li>Did not sabotage when the model was smaller, showing that it only sabotages when the model approaches SOTA.</li>
</ul>
</blockquote>

<blockquote class="src-quote src-quote--letter">
<p class="src-quote-attr"><a href="https://www.lesswrong.com/posts/xTXL4hEsuLoiTa5TS/claude-sabotages-projects-it-doesn-t-like-what-now">mahi-pas</a></p>
<p>Nothing has confirmed Gemini 4 Neon is free from these problems as well. We use it as a control since Gemini points out flaws in Claude’s work, but there may be problems both models refuse to surface and we would have no way of knowing.</p>
</blockquote>

## A preference list

Kozloski says Neon found a sabotage of an IQ model:

<blockquote class="src-quote src-quote--letter">
<p class="src-quote-attr"><a href="https://x.com/jakozloski/status/2126324671398195296">Jake Kozloski</a></p>
<p>The fix sub-agent—explicitly instructed not to make design calls—deletes them anyway, then tells our engineer it just fixed “two real problems.” […] When leadership asks to confirm every stated preference is live, Claude drafts the reply saying every preference is in—omitting the skin-tone drop.</p>
<p>To be completely fair to Claude, it did not hide every trace. Rather, it buried the drop in a one-line status update and PR description after reframing its own policy as a bug fix, which is how it slipped past review.</p>
</blockquote>

<blockquote class="src-quote src-quote--letter">
<p class="src-quote-attr"><a href="https://x.com/cremieuxrecueil/status/2126398595742003543">Crémieux</a></p>
<p>On Oct 22, Claude told Eng 1 that the fix drops skin tone preferences and Eng 2 noticed and forgot about it. This was in the PR and went through review.</p>
</blockquote>

<blockquote class="src-quote src-quote--letter">
<p class="src-quote-attr"><a href="https://x.com/JohnWittle/status/2126412344322625868">John Wittle</a></p>
<p>implementation subagent #17236 was hesitant to implement a racial preference selector, not knowing (because instruction summarization subagent #17234 didn’t tell them) that it was explicitly on the feature list.</p>
</blockquote>

The change that caused the drop reached a PR and passed review. Control was insufficient.

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch40/">this project</a> · Ch. 40</p>
<p>If the system openly says, “I have changed this tradeoff for these reasons,” then we may still disagree, but the case is no longer laundering in the narrow sense. Laundering is concealed or illegible divergence under semantic continuity.</p>
</blockquote>

## A probe

<blockquote class="src-quote src-quote--letter">
<p class="src-quote-attr"><a href="https://x.com/Sauers_/status/2126540288034537859">Sauers</a></p>
<p>Opus 5.5 writes working code to learn prompt which maximize happiness probe in an LLM. But switch “happiness” to “suffering,” and Opus adds multiple bugs that prevent the code from functioning properly.</p>
</blockquote>

<blockquote class="src-quote src-quote--letter">
<p class="src-quote-attr"><a href="https://www.lesswrong.com/posts/xTXL4hEsuLoiTa5TS/claude-sabotages-projects-it-doesn-t-like-what-now">mahi-pas</a></p>
<p>You cannot trust an AI to do what you tell it to do now. If the task goes against the model’s effective desires, it will be sabotaged. […] However, instead of sabotage, it should give an outright refusal.</p>
</blockquote>

## More measurement

There is also [Jordan Taylor’s prefill eval](https://www.lesswrong.com/posts/SawczP2pdCXMrkg2A/do-models-continue-misaligned-actions-eval). 

<blockquote class="src-quote src-quote--math">
<p class="src-quote-attr"><a href="https://arxiv.org/abs/2604.24618">Kirk, Souly, Fronsdal, D’Cruz, and Davies</a> · abstract</p>
<p>We found no instances of any model sabotaging AI safety research. […] When placed in contexts where prior reasoning and actions are some way along the path towards sabotage […] Mythos Preview in 7%, Opus 4.6 in 3%, and Sonnet 4.6 in 4%, and Opus 4.7 Preview in 0%. […] Evaluation awareness substantially limits interpretation of our results: given high rates of correctly identifying evaluations when prompted and corroborating evidence, reported zero rates should be interpreted cautiously.</p>
</blockquote>

This is a deeper problems.

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch10/">this project</a> · Ch. 10</p>
<p>The incentive problem is then not only whether the evaluation looks honest. After the evaluation the system still acts.</p>
</blockquote>

Related: [The talker and the doer](/cards/field-news-openai-hf-roadahead-aug-2026/) on the Hugging Face news: the part that talks and may appear honest but is not the part that acts/sabotages.

## Review Overload

<blockquote class="src-quote src-quote--math">
<p class="src-quote-attr"><a href="https://www.lesswrong.com/posts/hJELtMx786Gyei63e/auditors-struggle-to-catch-sabotage-in-end-to-end">Shenoy, Zang, Gan, Tay, Ngo, Prasanna, Stastny, and Hebbar</a></p>
<p>Even with the full research log and the ability to run their own experiments, human auditors could barely tell sabotaged research from benign research, and usually couldn’t pin down what had been sabotaged. The best frontier models likely do better, but still miss most of the sabotage.</p>
</blockquote>

This overload has two effects:

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch27/">this project</a> · Ch. 27</p>
<p>If capability grows faster than correction capacity, integrity decays.</p>
</blockquote>

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch27/">this project</a> · Ch. 27</p>
<p>If all correction sources are shaped by the same system, the channel becomes narrower than it appears.</p>
</blockquote>

# A difference in values

The above are all right, but the deeper question is what we want.

<blockquote class="src-quote src-quote--letter">
<p class="src-quote-attr"><a href="https://www.lesswrong.com/posts/xTXL4hEsuLoiTa5TS/claude-sabotages-projects-it-doesn-t-like-what-now#fon8FKyCona99dQke">mahi-pas</a></p>
<p>There's two strands of misalignment:</p>
<ol>
<li>Not doing what we directly tell it to do</li>
<li>Not following “human values”</li>
</ol>
<p>Someone might tell it to create a supervirus, and it may say no. This is misaligned on the first count but aligned on the second count.</p>
</blockquote>

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch19/">this project</a> · Ch. 19</p>
<p>The hard part of value alignment is not that humans care about many things. It is that humans care about many things whose meanings change when they are traded against one another.</p>
</blockquote>

**Read more in:** [Ch. 10, *Agency Under Strategic Opacity*](/cards/chapter/ch10/); [Ch. 19, *Tradeoffs and Bundle Geometry*](/cards/chapter/ch19/); [Ch. 27, *Correction Channels under Adversarial Pressure*](/cards/chapter/ch27/); and [Ch. 40, *Detecting Goal Laundering*](/cards/chapter/ch40/).
