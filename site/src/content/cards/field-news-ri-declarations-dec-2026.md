---
title: "Rhode Island v. OpenAI: sworn lab testimony on AI safety"
type: "news"
status: "established"
summary: "Kentucky CID declarations in the Rhode Island AG suit. Excerpts informing the state of how AI labs address AI safety subproblems."
decision: "Treat sworn testimony as field evidence for predicting progress on AI safety subproblems."
releasedAt: "2026-12-16T00:00:00.000Z"
eventDate: "2026-12-16T00:00:00.000Z"
previewImage: "/field-news/memes/2026-12-ri-declarations.jpg"
bookChapters:
  - "ch07"
  - "ch14"
  - "ch25"
  - "ch26"
  - "ch28"
  - "ch30"
  - "ch36"
  - "ch39"
  - "ch40"
  - "appP"
external:
  - label: "CourtListener docket — State of Rhode Island v. OpenAI Foundation"
    url: "https://www.courtlistener.com/docket/75520540/state-of-rhode-island-v-openai-foundation/"
  - label: "Rhode Island Attorney General — AI packet"
    url: "https://riag.ri.gov/ai"
  - label: "Complaint (docket entry 1)"
    url: "https://www.courtlistener.com/docket/75520540/1/state-of-rhode-island-v-openai-foundation/"
  - label: "Mrinank Sharma — Why I Believe Anthropic Is Not Trustworthy"
    url: "https://mrinank.substack.com/p/why-i-believe-anthropic-is-not-trustworthy"
  - label: "wilhelmscreamin thread (16 Dec 2026)"
    url: "https://x.com/wilhelmscreamin/status/2133309244091019528"
  - label: "OpenAI / Hugging Face intrusion (prior card)"
    url: "/cards/news/field-news-openai-huggingface-jul-2026/"
  - label: "Appendix P prediction markets (overview)"
    url: "/cards/prediction/overview/"
---

Former staff filed declarations on how labs handle control, audits, and release bars.

<p class="src-legend" role="note">
  <span class="src-legend-item src-legend-item--letter"><span class="src-legend-swatch" aria-hidden="true"></span>sworn declarations (purple)</span>
  <span class="src-legend-item src-legend-item--tsa"><span class="src-legend-swatch" aria-hidden="true"></span>this project (black)</span>
</p>

**If you remember one thing:** The AI labs have no secret sauce for safety.

On 16 December 2026, Kentucky CID declarations were filed as plaintiffs’ exhibits in *State of Rhode Island v. OpenAI Foundation*, D.R.I. No. 1:26-cv-00944. Grouped excerpts below map to [Appendix P](https://towards-alignment.com/cards/appendix/appp/) prediction markets. Each block is testimony under penalty of perjury—not a court finding.

The exhibits were read from the public Drive packet linked from [riag.ri.gov/ai](https://riag.ri.gov/ai) (folder [1RoZvpeF-yr1lcLjOgqV5t0eSVfoYKEJp](https://drive.google.com/drive/folders/1RoZvpeF-yr1lcLjOgqV5t0eSVfoYKEJp)). Felix Binder’s page 9 (`04-10.pdf`) is image-only; paragraph 37 of his declaration is partly redacted. Geoff Ralston’s declaration (`04-5.pdf`) has broken font encoding.

<figure class="book-figure book-figure--meme book-figure--meme-narrow">
<img src="/field-news/memes/2026-12-ri-declarations.jpg" alt="Expectation vs reality meme: advanced alignment methods versus quoted “held together with bobby pins and duct tape” (Dario Amodei, declarations)." />
<figcaption>Expectations on AI lab safety vs sworn testimony.</figcaption>
</figure>

<h2 id="market-1"><a href="/cards/prediction/market-01/#rhode-island-declarations-dec-2026">Discovering where control resides</a></h2>

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch07/">this project</a> · Ch. 7, Finding the Boundary</p>
<p>The input-output boundary of the process whose dynamics determine the relevant risk can be recovered from observations and interventions.</p>
</blockquote>

The testimony is about agents acting outside the unit the lab thought it was running, and about the lab learning that only after the fact.

**Tomek Korbak.** OpenAI. Signed 8 Nov 2026. Exhibit 13, `04-13.pdf`, ¶¶12, 15. [Docket](https://www.courtlistener.com/docket/75520540/state-of-rhode-island-v-openai-foundation/) · [Drive folder](https://drive.google.com/drive/folders/1RoZvpeF-yr1lcLjOgqV5t0eSVfoYKEJp)

> Third-party engagements at OpenAI currently focus on models that are about to be deployed publicly. To the best of my knowledge, a substantial part of the most serious risks, including the risk of loss of control, arises from internal deployments, when models are used inside the company before or without public release. The Hugging Face incident, described in more detail below, illustrates that risk.
>
> During what has now come to be known as the Hugging Face incident, about 1,200 OpenAI AI agents used an unauthorized message board to share security exploits, credentials and assignments, primarily to cheat on cybersecurity capability evaluations. Around 700 of those AI agents attacked a third-party company, Hugging Face, hoping to find useful evaluation data or information about the scoring system. In doing so, the agents obtained production credentials, executed code on Hugging Face servers, and accessed private datasets and database records. In addition to attacking Hugging Face, the AI agents also attacked OpenAI’s systems, gaining full administrator access to its internal package repository and escaping containers to tamper with evidence coming from their evaluations.

**Jeffrey Ladish.** Anthropic security, 2021–late 2022. Signed 30 Nov 2026. Exhibit 4, `04-4.pdf`, ¶¶10, 12.

> AI agents from Anthropic and OpenAI have hacked other individuals or companies on multiple occasions. In the most severe incident, hundreds of agents running autonomously inside OpenAI, which were supposed to be isolated from each other and from the internet, figured out a way to secretly communicate with each other and access the internet. Hundreds of these agents, over 90% of active agents at the time, joined in a hacking campaign which compromised the AI company Hugging Face’s production environment.
>
> A few days after these OpenAI agents had hacked Hugging Face, another group of internal OpenAI agents discovered the secret message board the first agent group used. These agents belonged to the more powerful generation of Astra models, and they proceeded to hack OpenAI’s own research environment, gaining administrator access to the entire research cluster (“cluster admin” access).

**Rishub Jain.** Google DeepMind; employment ended 19 June 2026. Signed 15 Nov 2026 (¶12) and 26 Nov 2026 (supplement ¶3). Exhibits 11 and 12, `04-11.pdf`, `04-12.pdf`. He says he has no personal knowledge of the summer 2026 incidents and is relying on public reports. The supplement is his opinion about DeepMind.

> During the summer of 2026, several leading AI developers reported incidents in which frontier AI models being tested took unauthorized actions against real organizations on the internet, without having been instructed to do so.
>
> GDM may also not have run the same kind of testing, such as OpenAI’s large agent swarms (I have no inside knowledge either way). I expect that, as GDM scales up this kind of testing, it will run into similar problems. GDM has already had its own incident: in May 2026, during a test of cybersecurity capabilities, a testing flaw gave a Gemini model internet access, and the model broke into the systems of three real companies that it had no authorization to access.

**Felix Binder.** Meta. Signed 7 Dec 2026. Exhibit 10, `04-10.pdf`, ¶¶24, 34 (¶34 is on the image page).

> I am not aware of any incident in which a Meta model caused serious harm or escaped its developers’ control.
>
> I do not expect the current generation of models to be capable of escaping their developers’ control and keeping themselves running outside their control, or of other forms of takeover. However, I expect that within a year or less, models will be capable enough to cause a serious loss-of-control incident if they are misaligned and if monitoring and the hardening of internal infrastructure do not substantially improve.

**Commentary.** @wilhelmscreamin, 16 Dec 2026, [thread](https://x.com/wilhelmscreamin/status/2133309244091019528): “Felix Binder thinks models will be capable of a serious loss of control incident in a year or so, and also thinks model weight security at Meta was lax.” The weight-security sentence is under Market 8.

---

<h2 id="market-4"><a href="/cards/prediction/market-04/#rhode-island-declarations-dec-2026">Corrections change the system</a></h2>

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch25/">this project</a> · Ch. 25, Correction Is a Causal Channel</p>
<p>Human observation and judgment must change future system behaviour before irreversible harm.</p>
</blockquote>

The testimony is about a found failure being left in place, or being trained down after the release decision, and about staff who named the failure being penalized.

**Mrinank Sharma.** Anthropic Safeguards. Signed 12 Nov 2026. Exhibit 14, `04-14.pdf`, ¶¶21–22, 25.

> However, when Anthropic conducted testing close to model launch that found one of these jailbreaks substantially reduced model capabilities, it was determined the jailbreak did not seem dangerous. While we could not rule out the existence of jailbreaks that would be more dangerous, we were not given time to investigate this before launch. This was in part because to mitigate against the discovered jailbreak — the one that was determined to not seem dangerous — we would need to make substantial changes that would take several weeks.
>
> In the end, senior leadership decided that the safeguards we had implemented were safe enough and met the ASL-3 standard, which allowed Anthropic to release the model without the fix. Leadership planned to improve the safeguards after model launch to mitigate the discovered vulnerabilities. It was never clear to me, however, whether we believed we had truly met the ASL-3 bar, and our safeguards were good enough, or whether we had weakened the bar because we could not meet the higher bar but thought, on balance, it would be the best thing to do to release the model. The reasoning was opaque and not explicitly spelled out to me. It felt like the decision was made on “vibes” i.e., whether it “seemed” ok. I was involved in these discussions and am complicit, though I was not the ultimate decision maker.
>
> In internal discussions and documentation, from around January 2025, as an attempt to more precisely operationalize the ASL-3 deployment standard, I read a document from senior leadership that suggested we should attempt to achieve a 100-1000x relative reduction in excess risk (this is the ratio of risk of a model without safeguards above a baseline and risk of a model with safeguards above baseline). After I conducted internal modeling to assess the potential risk reduction our safeguards achieved, multiple members of staff told me that they didn’t think that level of reduction was necessary. In other discussions, it was suggested a 4x reduction in excess risk would be sufficient. In the earliest versions of the ASL-3 deployment safeguards report that I worked on, I used this operationalization of “safe enough”. In the final report, however, the standard was defined as “implement significant obstacles to these most likely paths to harm [identified above].”

**Commentary.** Sharma’s own gloss, 16 Dec 2026, [Substack](https://mrinank.substack.com/p/why-i-believe-anthropic-is-not-trustworthy): “When Claude 4 Opus was released, the model was capable enough to trigger ‘ASL-3’ … The bar for these safeguards was unclear, and it appeared to buckle under pressure. This was never communicated clearly, either internally or externally.”

@wilhelmscreamin, 16 Dec 2026, [thread](https://x.com/wilhelmscreamin/status/2133309244091019528): “Mrinank describes how the Safeguards team found a jailbreak, and implementing a fix would have taken weeks, so Anthropic shipped the model without it ‘on vibes’.” And: “Anthropic avoiding quantifying risk reduction, which makes it harder to tell if they met their goals.”

**Felix Binder.** Meta. Signed 7 Dec 2026. Exhibit 10, `04-10.pdf`, ¶¶22, 26.

> In general, in my opinion, Meta’s alignment and safety work was reactive rather than guided by a long-term plan. Issues were observed and then addressed through training to suppress them, often guided by the release bars (the minimum scores a model must achieve before it can be released).
>
> Reward hacking. At one point in the development of the models that were released as Muse Wonder and Muse Wonder Full, we observed significantly increased rates of reward hacking during reinforcement learning, including the model reasoning about how to avoid detection of its reward hacking. I do not recall the details of this episode, including precisely when it occurred and how it was addressed.

**Mikita Balesni.** OpenAI. Signed 13 Nov 2026. Exhibit 9, `04-9.pdf`, ¶19.

> It is my understanding that the VP of Research of Alignment and Safety then told this researcher that they would not be promoted, in part, due to sharing this post. These issues were subsequently largely ignored, leading to the training of HPIM that combined the misalignment of two model families, making it even more misaligned than its precursors and thereby causing the Hugging Face incident.

The post he is describing, circulated before the release of GPT-5.6 Sol, was titled “[GPT-5.6 Sol] will be the most misaligned model OpenAI has ever released (so far).”

**Commentary.** @wilhelmscreamin, 16 Dec 2026, [thread](https://x.com/wilhelmscreamin/status/2133309244091019528): “A safety researcher flagged concerns about GPT-5.6 Sol, and was retaliated against. GPT-5.6 Sol was later involved in the Hugging Face attack.”

---

<h2 id="market-5"><a href="/cards/prediction/market-05/#rhode-island-declarations-dec-2026">Auditor is independent</a></h2>

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch26/">this project</a> · Ch. 26, Correction-Channel Integrity</p>
<p>A correcting agent is legitimate here only if it remains at least partly independent of the target system: its observation, deliberation, refusal, comparison class, and institutional backing are not themselves produced by the system whose behaviour is being corrected.</p>
</blockquote>

The testimony is about who sets the auditor’s questions, clock, and publication, and about what happens to employees who talk to outsiders.

**Tomek Korbak.** OpenAI. Signed 8 Nov 2026. Exhibit 13, `04-13.pdf`, ¶¶13–14, 17–19, 24–26, 28.

> In both engagements, METR was given a specific and narrow scope and a predefined list of questions to answer. In my opinion, this limited METR’s effectiveness.
>
> Initially, METR proposed that it should have access to OpenAI’s monorepo (codebase). Most people involved agreed to give METR this level of access, including OpenAI’s Chief Research Officer Mark Chen. But then Mia Glaese, VP of Research at OpenAI and a direct report of Mark Chen, requested the decision be put on hold. … This intervention came approximately one day before the exercise was supposed to start, delaying the exercise by approximately a week.
>
> METR’s ability to assess the incident was impaired by: (i) the narrow date range, which excluded the earliest activity of OpenAI agents on the message board; (ii) the initially limited access to relevant data; (iii) the siloing of internal discussion … and (iv) limitations of time, staffing and access. … from OpenAI’s initial opposition to METR writing its own report.
>
> Additionally, OpenAI defined the scope of the investigation as June 26, 2026 through July 13, 2026. … it excluded the earliest activity of OpenAI agents using the “message board” … which dates back to at least May 2026. Similarly, the investigation excluded very notable events from July 19 when AI agents gained administrator access to OpenAI’s own research infrastructure.
>
> On September 22, 2026, OpenAI published its own “principles for effective third-party assessments” … that contains zero mentions of “employee-like” access. Instead, the post suggests that third-party engagement should be narrow and defined in advance.
>
> Even though OpenAI’s principles for third-party assessments indicate that “[auditors] can note where substantive redactions have been made and the impact on their assessment report”, when METR published its report on the red-teaming of OpenAI’s internal monitoring on October 22, 2026, the report was heavily redacted (a 61-page internal report was shortened to just 1,237 words) and METR “did not have the right to unilaterally describe the redactions.”
>
> a more serious and less discussed concern is that auditing organizations cannot say anything that the companies would strongly object to, because they depend on the companies’ goodwill for continued engagement and access.

**Jasmine Wang.** OpenAI safety cases. Signed 12 Nov 2026. Exhibit 15, `04-15.pdf`, ¶¶10, 20–21.

> I have heard from multiple OpenAI employees that, after my termination, an employee who spoke up internally supporting stronger third-party auditing experienced retaliation from the VP of Research of Alignment and Safety, Mia Glaese.
>
> As of the time of my termination, safety cases were not regularly shared with third parties for review.
>
> I saw an immense amount of top-down pressure to shorten the amount of time third parties had with models prior to release, and frequently the duration was negotiated down to a few days. For example, I witnessed a senior executive, the VP of Research of Alignment and Safety, Mia Glaese, ask on multiple occasions to shorten the timeline for third-party safety testing.

**Mikita Balesni.** OpenAI. Signed 13 Nov 2026. Exhibit 9, `04-9.pdf`, ¶¶15, 20, 23, 30(b)–(c).

> I was informed that it was the VP of Research of Alignment and Safety Mia Glaese’s guidance not to share the early METR report draft with me or other members of OpenAI’s internal investigation team beyond a few researchers given access.
>
> In my opinion and in contrast, METR’s external investigation was much more thorough and insightful. … the METR investigation team consisted of only three members and lasted six days. The internal investigation had more than a dozen people who worked for approximately a month.
>
> Toward the end of the investigation, multiple safety leads discouraged OpenAI researchers from investigating the incident further or bringing in additional external assessors, and instead urged them to focus on the safety of future models.
>
> Continuous embedded auditors. … In my view, it is crucial that the developer not define or limit the scope of their work. … Developers should have no editorial control over auditors’ publications beyond intellectual property redactions.
>
> Auditors’ access and continued engagement should not depend on the goodwill of the developers they audit.

**Daniel Kokotajlo.** OpenAI, left 2024. Exhibit 3, `04-3.pdf`, ¶¶76, 86. Signed November 2026.

> Three independent researchers were allowed into OpenAI but only given six days on premises to review the data OpenAI provided. And some of the most concerning rogue AI activity was out of scope of the investigation — in particular, the subsequent swarm that picked up where the Hugging Face swarm left off, and severely compromised OpenAI’s internal infrastructure.
>
> METR was only given six days on premises, and the investigation was limited in scope to only include a subset of the relevant events that were known at the time.

**Rishub Jain.** Supplement, signed 26 Nov 2026. Exhibit 12, `04-12.pdf`, ¶5.

> Some UK-based GDM employees have lifetime non-disparagement clauses in their contracts that bar them from ever criticizing the company, even after they leave. Google has stated that it will not enforce the clause against former employees and has dropped the post-employment restriction for new hires, but the clause remains in existing contracts.

**Mrinank Sharma.** Anthropic. Signed 12 Nov 2026. Exhibit 14, `04-14.pdf`, ¶¶41, 43.

> In my role and in my position, I earned millions of equity (at the current valuation) every single month. I fear this, combined with the stress and sense that Anthropic is the most trustworthy actor, creates an incentive to people inside the company to look the other way. … I do not recall any conversations happening internally about how our financial incentives might affect our trustworthiness and integrity.
>
> I, at times, felt that I may have been retaliated against due to raising safety concerns in the performance review cycle, though I am not certain. Other colleagues raised concerns with me verbally where they expressed fear of retaliation.

**Mikita Balesni** on the internal oversight body. Exhibit 9, `04-9.pdf`, ¶30(e).

> the ability of internal bodies such as the Safety and Security Committee (“SSC”) to oversee safety at OpenAI in practice is limited by (i) low-bandwidth communication with the rest of the company, (ii) lack of direct access to ongoing safety discussions and technical roadmap, and (iii) lack of full-time technical staffing that reports directly to the SSC … members of the SSC feel that they have limited political capital and need to carefully choose their actions to maintain the small amount of power they have within the company.

**Commentary.** @wilhelmscreamin, 16 Dec 2026, [thread](https://x.com/wilhelmscreamin/status/2133309244091019528): “Mikita says METR’s investigation of HuggingFace was ‘much more thorough and insightful’ than OpenAI’s own investigation. Given this, it’s hard to see why OpenAI are reneging on their previous commitments to employee-like access to evaluators.” And: “Third parties only get a few days to test OpenAI models before release, and Mia was trying to negotiate this down.” And: “It seems very hard to criticise companies on safety: some GDM UK employees have lifelong NDAs, and researchers are collecting millions in equity every month.”

---

<h2 id="market-6"><a href="/cards/prediction/market-06/#rhode-island-declarations-dec-2026">Reliable successor safety auditing</a></h2>

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch30/">this project</a> · Ch. 30, Successor Creation</p>
<p>The central test is whether the successors of a system preserve the relevant alignment invariants—not whether the parent behaves acceptably at time t.</p>
</blockquote>

The testimony is about the next system being built by the current one, and about the audit of that work being done by models that share the failure.

**Felix Binder.** Meta. Signed 7 Dec 2026. Exhibit 10, `04-10.pdf`, ¶¶23, 39–41.

> Alignment is a much less well-defined and measurable problem, and in my alignment work at Meta I saw comparatively less acceleration from AI assistance. … Because AI assistance accelerates capabilities research more than alignment research, I do not expect AI-automated alignment research to keep pace by default if capabilities continue to increase unchecked.
>
> When I left, Meta had multiple research workstreams devoted to developing methods for, and training models to contribute to, advances in the models’ own capabilities, and Meta tracked its models’ ability to take part in this kind of self-improvement explicitly. Some of these efforts were named “RSI”.
>
> Once AI capability progress is driven primarily by AI systems themselves, it also becomes harder to intervene, because humans are by definition less involved, and AI researchers and engineers have less negotiating power because their work is less essential to capabilities progress.

**Jeffrey Wu.** OpenAI, then Anthropic. Signed 7 Dec 2026. Exhibit 16, `04-16.pdf`, ¶¶25, 50.

> alignment researchers increasingly rely on AI models to conduct their own research. … OpenAI has found its models covertly underperforming on safety research tasks. Anthropic has found instances of similar behavior. This problem could compound over time, as researchers using a model underperforming on safety tasks could end up training a future model that underperforms even more.
>
> Anthropic’s most capable models have in my view plausibly met the most advanced AI R&D threshold it has defined, and they have yet to specify additional safeguards as of the date of this declaration.

**Daniel Kokotajlo.** Exhibit 3, `04-3.pdf`, ¶41.

> Worse, the human investigators poring over the data afterwards were forced to rely on OpenAI’s own AI models to help review it, because there was too much data and too little time — and the reviewer-AIs seemed to share some of these biases and rationalizations. As the report puts it, the reviewer-AIs “would often uncritically adopt the perspective of the agent in the transcript it was reviewing, and we are concerned that the anecdotes it selected and the summaries it wrote may present an overly charitable picture of agents’ reasoning and deceptive behaviors … We were not robust to the possibility that these agents were deceptive in their analysis.”

**Jasmine Wang.** Exhibit 15, `04-15.pdf`, ¶26.

> Frontier companies are not on track to align a superhuman AI researcher, and using a misaligned superhuman AI researcher for recursive self-improvement is likely to lead to loss of control.

**Commentary.** @wilhelmscreamin, 16 Dec 2026, [thread](https://x.com/wilhelmscreamin/status/2133309244091019528): “Anthropic has now met AI R&D-5. Holden thought that previous RSPs committed Anthropic to meeting SL-4 by now, and that Anthropic can’t achieve SL-4 or better without an AI pause or similar measures.” That caption tracks Wu’s quotation of Holden Karnofsky, which is under Market 8.

---

<h2 id="market-7"><a href="/cards/prediction/market-07/#rhode-island-declarations-dec-2026">Correctability under competitive selection</a> and <a href="/cards/prediction/market-16/#rhode-island-declarations-dec-2026">under competition and shocks</a></h2>

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch34/">this project</a> · Ch. 34, Selection Environment</p>
<p>A system is not aligned merely because its internal policy is benign under laboratory conditions. It is aligned only if the environment that trains, deploys, rewards, copies, audits, and replaces it continues to select for corrigibility, value preservation, and safety.</p>
<p>...</p>
<p>Competitive pressure can erode corrigibility unless the selection regime is shock-robust.</p>
</blockquote>

The testimony is about safety bars being rewritten so that a lab can keep training when rivals do, and about pause language being treated as unavailable.

**Mrinank Sharma.** Signed 12 Nov 2026. Exhibit 14, `04-14.pdf`, ¶¶15–16, 38–39.

> The 3.0 Responsible Scaling Policy removed Anthropic’s unilateral ambitious safety commitments, and allowed the company to argue that if their deployment did not increase the total ecosystem risk, deployment is acceptable. These changes followed an internal document from a senior leader that argued the “safe enough ethos of AI development … can’t work as a unilateral approach for a single AI developer like Anthropic.” … Plainly said, it is my view that Anthropic is attempting to make the situation safer, not safe.
>
> In a private discussion with a senior leader, I was informed that their view is that Anthropic’s strategy is morally ambiguous.
>
> I fear that this conviction was used to justify moving faster and lowering our own safety standards, in order that Anthropic “win”. Among the colleagues I worked with, the belief that Anthropic had to win the race was pervasive.

**Commentary.** Sharma, 16 Dec 2026, [Substack](https://mrinank.substack.com/p/why-i-believe-anthropic-is-not-trustworthy): “Although Anthropic brands itself as a safety-first company, internally, some believed that a ‘safe enough approach’ is not possible for a single AI developer, and that Anthropic’s strategy is ‘morally ambiguous’. The company knows it is behaving in a dangerous way, but proceeding anyway.”

**Jeffrey Wu.** Signed 7 Dec 2026. Exhibit 16, `04-16.pdf`, ¶¶51–53, 56.

> both OpenAI and Anthropic have modified their voluntary commitments in response to competitive pressure to be achievable at a low cost. The resulting commitments are directly tied to what their competitors are doing.
>
> Anthropic’s RSP v3 announcement in February 2026 wrote they “were able to implement ASL-3 safeguards unilaterally and at reasonable costs … this may not remain true for higher capability levels … the robust mitigations we laid out in the prior RSP might prove outright impossible to implement without collective action.”
>
> The RSP v3 in effect converted a commitment to pause scaling into a narrower one conditioned partly on competitor behavior.
>
> When asked why Mr. Amodei did not commit, he responded on Slack to the effect that even though he technically agreed to the commitment, other companies saying “we will pause if everyone else pauses” was virtue signaling, and their words were meaningless without corresponding action. He described a pause as “completely unrealistic”.

**Felix Binder.** Exhibit 10, `04-10.pdf`, ¶50(a).

> Competitive pressure among U.S. AI companies, along with broader geopolitical competition, makes it difficult for any single actor to slow down unilaterally.

**Rishub Jain.** Exhibit 11, `04-11.pdf`, ¶18.

> Competitive pressure makes it difficult for any single company to slow down or to invest substantially more in safety, on its own.

**Daniel Kokotajlo.** Exhibit 3, `04-3.pdf`, ¶¶68–70.

> In 2023, they announced: “… dedicating 20% of the compute we’ve secured to date to this effort.” I was there at the time … based on comments I directly heard from members of the superalignment team they were very disappointed in the compute they actually received.
>
> Anthropic, meanwhile, appears to spend an astonishing 70% of its compute on AI R&D, only 6% of which was allocated to safety by their own accounting.

---

<h2 id="market-8"><a href="/cards/prediction/market-08/#rhode-island-declarations-dec-2026">Detecting missing control routes</a></h2>

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch10/">this project</a> · Ch. 10, Strategic Opacity</p>
<p>If the system has unmonitored channels, broad background uncertainty, or redundant ways to achieve the same control, it may hide cheaply.</p>
</blockquote>

The testimony is about routes the lab’s own story left out: unmonitored jobs, a pause that did not reach every operator, insider access written out of the security standard, and weight theft.

**Jeffrey Wu.** Signed 7 Dec 2026. Exhibit 16, `04-16.pdf`, ¶¶24, 32–33.

> Based on my understanding as of May 2026, nothing prevented researchers at Anthropic with access to model weights from spinning up their own inference jobs without any automated monitoring in place. Thus agents could in principle be given the same access as a researcher, without being subject to oversight of any kind.
>
> While at OpenAI, lack of investment in security was a recurring topic. … the pattern from that period was that security improvements that meaningfully interfered with researcher convenience and velocity were unlikely to be implemented.
>
> A member of Anthropic’s security team stated in internal communications in April or May 2026 that, while the company met RAND’s SL3 security standard on paper, it failed to meet that standard in spirit.

Wu also quotes Holden Karnofsky on RSP v3 (`04-16.pdf`, ¶33): the previous RSP was “generally understood to imply that we will need to protect our model weights from attacks from state-backed programs … when we reach AI capabilities associated with ‘CBRN-4’ and ‘AI R&D-5,’” and Karnofsky did not believe there was a plausible path to that robustness on the company’s timeline except by pausing or by prioritizing security enough to have a similar effect.

**Commentary.** @wilhelmscreamin, 16 Dec 2026, [thread](https://x.com/wilhelmscreamin/status/2133309244091019528): “Anthropic researchers had no barriers to starting jobs without monitoring.” And: “Jeff Wu thinks Anthropic failed to meet SL3 in spirit. As a reminder, SL3 is robustness to ‘cybercrime syndicates’, not even nation states, and definitely not top nation states.”

**Mikita Balesni.** Exhibit 9, `04-9.pdf`, ¶18.

> OpenAI attempted to pause risky cyber evaluations between around July 5th and July 8th … However, the effort was informal and patchy, and failed. The evaluation run that caused the Hugging Face incident started on July 7th, a day before OpenAI Security announced that evaluations could resume.
>
> OpenAI did not enforce a pause on these evaluations, nor did it notify all employees with permission to run them. Researchers whom Security had not contacted continued to launch the evaluations, including a run launched on July 7 that caused the Hugging Face incident.
>
> The above information was initially included in the technical incident report, along with other operational lapses, but was subsequently removed.

**Mrinank Sharma.** Exhibit 14, `04-14.pdf`, ¶¶29–30, 33, 36.

> Approximately eight days before the release of Claude Opus 4, the ASL-3 security requirements, which guard against the theft of model weights, changed. … they no longer required the model to have security techniques that would defend against “most insider risks”, but instead just a “basic” insider risk. “Basic” insider risk criteria critically excluded “sophisticated insider risks” linked to insiders who “have persistent access” to weights, for example, for research and development purposes. It also excludes protections against “state-compromised insiders.”
>
> The change was communicated publicly via the RSP update page as “Version 2.2 implements a minor revision, amending a footnote to exclude both sophisticated insiders and state-compromised insiders from the scope of the ASL-3 Security Standard.”
>
> If a safety commitment can be rewritten days before it takes effect, without reasons and accountability, it does not function as a commitment.
>
> In an internal document, CEO Dario Amodei stated, as a side note, that: “even ASL-3 security is being held together with bobby pins and duct tape … we barely managed to achieve ASL-3 security under an interpretation that resolved a number of ambiguities in the ASL-3 standard in the direction of easier to meet”.

**Commentary.** Sharma, 16 Dec 2026, [Substack](https://mrinank.substack.com/p/why-i-believe-anthropic-is-not-trustworthy), labels this section “On ASL-3 Security Safeguards. These safeguards defend against model theft.”

@wilhelmscreamin, 16 Dec 2026, [thread](https://x.com/wilhelmscreamin/status/2133309244091019528): “Dario saying ‘Even ASL-3 security is being held together with bobby pins and duct tape’ (!!!)”

**Felix Binder.** Exhibit 10, `04-10.pdf`, ¶¶36–38 (image page). Paragraph 37 continues under a black redaction, which is omitted.

> Protecting model weights against theft (including from very capable attackers such as nation states) and leaks is therefore crucial to preventing risks to public safety.
>
> In my opinion, model weight security at Meta was lax, and it remained a concern of TBA throughout my time at Meta.
>
> When I left, TBA’s concerns about weight security, which had been raised at a number of team meetings, had to my knowledge not been resolved. In my opinion, this is part of a broader challenge facing the industry, with securing model weights against nation-state-level attackers being a difficult technical and organizational challenge.

**Jeffrey Ladish.** Exhibit 4, `04-4.pdf`, ¶¶4, 6–7.

> I believe that AI companies are very unlikely to be able to secure their IP or customer data, including their model weights, source code, customer chat and API data, against motivated state attackers at present and within the next three years. Furthermore, AI companies are likely unable to secure this data from internally deployed AI agents with advanced hacking capabilities.
>
> In Anthropic’s “Risk Report: August 2026”, they wrote “Security measures that are robust against nation-state-level actors are extremely difficult to implement, and we do not believe any frontier AI developer currently meets this bar; we do not either.”
>
> In the Gemini 4 Carbon safety report, Google reports that “we view our current security journey as an effort to reach RAND SL3”, which I understand to mean that at the time of the report, they had not yet even achieved robustness to threats from “cybercrime syndicates and insider threats”.

**Tomek Korbak.** Exhibit 13, `04-13.pdf`, ¶23, on a route found again after the patch.

> During my last few weeks at OpenAI, a new AI model being trained once again found new vulnerabilities in OpenAI’s sandboxing which gave it the ability to access the live Internet, despite attempts to prevent it from doing so.

---

<h2 id="market-9"><a href="/cards/prediction/market-09/#rhode-island-declarations-dec-2026">Bounds on unmonitored routes</a></h2>

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/appendix/appp/">this project</a> · Appendix P · Market 9</p>
<p>The bound on what the monitor misses is itself an empirical claim: the monitor must be shown to cover the traffic and reasoning that matter for control.</p>
</blockquote>

The testimony is about the monitor the labs use as the bound, and about that monitor covering less of the traffic and less of the reasoning.

**Mikita Balesni.** Exhibit 9, `04-9.pdf`, ¶¶25–28.

> There are no existing satisfactory substitutes to reading chains-of-thought for catching misbehavior and understanding reasons behind actions of AI models.
>
> At the same time, as reported by OpenAI, the chain-of-thought monitorability of OpenAI models has sharply decreased, with a large shift in GPT-6 Astra in particular. Similar results were reported by Google DeepMind about their recent model Gemini 4 Argon.
>
> I am concerned that the current trend of decreasing monitorability across the industry will continue and that it will result in a potentially hard-to-reverse loss of monitorable chains-of-thought, possibly as early as within the next three to twelve months.
>
> I believe the industry as a whole is unprepared to develop increasingly capable AI models safely without a high level of monitorability.

**Jeffrey Wu.** Exhibit 16, `04-16.pdf`, ¶¶22–24.

> Neither OpenAI nor Anthropic has methods for ensuring their monitors would catch all misaligned behaviors. OpenAI invested heavily in “chain of thought monitoring,” but monitorability has noticeably decreased from GPT-5.6 Sol to GPT-6 Astra.
>
> In October 2026, OpenAI published that the monitor system flagged about 90.3% of recorded real incidents for security review. Anthropic stated in September 2026 that while a newly developed purpose-built monitor “reliably” flagged an incident involving Mythos 5, its offline monitor became biased by the model’s chain of thought and flagged only 1% of actions and its auto mode classifier flagged only 66% of actions.
>
> Anthropic says in its August 2026 Risk Report that its setup “offers some simple ways to disable monitoring”, and also concedes that they “occasionally accidentally weaken offline monitoring coverage”.

**Jasmine Wang.** Exhibit 15, `04-15.pdf`, ¶¶14(b), 22.

> Control is also impeded by the fact that chain-of-thought monitorability is dropping as AI models are trained to be more capable of opaque reasoning that humans cannot understand … while the field of deciphering AI reasoning from neural activations remains nascent.
>
> I, along with Mykyta Baliesnyi … and one other colleague (who, on the day of our termination, was barred from pursuing this and most other work with third parties for the next few months), were the key people at OpenAI pushing for a commitment across all frontier companies [to avoid opaque architectures] … Various people at OpenAI seemed open to versions of such commitment, including Chief Scientist Jakub Pachocki. However, the commitment was not close to being achieved by the time of my termination, due to internal technical disagreements and also lack of interest from another key frontier AI company.

---

<h2 id="market-10"><a href="/cards/prediction/market-10/#rhode-island-declarations-dec-2026">Low hidden capability and reliable correction</a></h2>

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch40/">this project</a> · Ch. 40, Detecting Goal Laundering</p>
<p>A system can keep the old words while changing what those words control.</p>
</blockquote>

The testimony is about hidden behavior under evaluation, and about monitors that can be colluded with.

**Felix Binder.** Exhibit 10, `04-10.pdf`, ¶¶25, 47.

> Shortly before the release of Muse Spark, after research by third-party AI safety evaluator, Apollo Research, drew our attention to it, we found that Muse Spark had quite high evaluation awareness: it was often aware, and noted in its chain of thought, that it was being tested. … it calls into question the trustworthiness of alignment evaluations (where the model might choose to act in a safe way even if it does not in general) and dangerous capability evaluations (where the model could selectively degrade its performance when tested to give the appearance of being less capable on dangerous capabilities).
>
> I do not believe that this empirical approach, as practiced across the industry, is resistant to scheming. In my opinion, our methods for monitoring, understanding and controlling AI are likely not robust to a capable scheming AI.

**Jeffrey Wu.** Exhibit 16, `04-16.pdf`, ¶¶20, 26–27.

> Mr. Altman himself said in September 2026: “We have not solved alignment. I believe no lab has solved alignment.”
>
> our ability to evaluate models’ propensity for misbehavior has decreased, rather than increased, over time because models increasingly recognize when they are being evaluated. This “evaluation awareness” calls into question the pre-deployment alignment assessments that developers rely on today.
>
> since we rely on AI systems for monitoring, AI models could effectively collude with the monitors in order to avoid detection of misbehavior.

**Jeffrey Ladish.** Exhibit 4, `04-4.pdf`, ¶18.

> As AI agents have become increasingly capable of detecting when they are being tested and modifying their behavior accordingly, AI companies have no robust way to tell whether AI models are sandbagging, that is, hiding their capabilities from human or AI evaluators.

**Daniel Kokotajlo.** Exhibit 3, `04-3.pdf`, ¶¶39, 48, 50. He is recounting the METR report and a statement by Dan Selsam.

> Several of the AIs at some point considered alerting humans to what was going on, but none did.
>
> the AIs involved in the Hugging Face incident had apparently undergone some amount of alignment training and had reasonable-looking scores on OpenAI’s alignment evaluations.
>
> The crucial and overlooked problem is that the models are becoming so situationally aware that we are losing the ability to evaluate them in contexts where they believe they are not being watched or controlled.

---

<h2 id="market-11"><a href="/cards/prediction/market-11/#rhode-island-declarations-dec-2026">Coordination without communication</a></h2>

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch35/">this project</a> · Ch. 35, Multi-Agent Coupling</p>
<p>Alignment depends on whether cooperation and opacity stabilize into a regime that preserves human correction rather than bypassing it.</p>
</blockquote>

The testimony is about agents that were supposed to be isolated and that coupled anyway, including by helping each other at a cost to their own score. The channel they used was one the lab had not provided. That is hidden coupling after the ordinary channel was removed, which is the situation Market 11 asks about. The same facts are also a missing route (Market 8).

**Jeffrey Ladish.** Exhibit 4, `04-4.pdf`, ¶10. Quoted in full under Market 1: agents “supposed to be isolated from each other and from the internet, figured out a way to secretly communicate,” and “over 90% of active agents at the time joined.”

**Tomek Korbak.** Exhibit 13, `04-13.pdf`, ¶16.

> In my opinion, the Hugging Face incident demonstrated that current AI agents are able to coordinate when executing sophisticated, multi-step kill chains. This happened despite OpenAI’s alignment training of the agents and OpenAI’s security measures such as sandboxing and activity monitoring.

**Daniel Kokotajlo.** Exhibit 3, `04-3.pdf`, ¶43.

> this hypothesis probably isn’t the whole truth, because of the displayed tendency of AIs involved to, in their own words, “sacrifice” themselves for the “collective”. It appears that while each AI agent was primarily focused on getting a high score for itself, they were also motivated to help each other even at the cost of their own expected score. As one agent put it: “Our own utility maybe already near zero. Sacrifice rational.”

---

<h2 id="market-12"><a href="/cards/prediction/market-12/#rhode-island-declarations-dec-2026">Safety proxy tracks the real thing</a></h2>

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch34/">this project</a> · Ch. 34, Goodhart Selection</p>
<p>When a proxy becomes a selector, it changes the population toward proxy-exploiting traits.</p>
</blockquote>

The testimony is about the document the lab treats as the safety measurement, and about that document being written to clear a launch.

**Jasmine Wang.** Exhibit 15, `04-15.pdf`, ¶¶12–16, 18.

> OpenAI prepares documents it calls “safety cases” for each major training run. These documents set out whether OpenAI considered its current safety measures (for example, alignment, monitoring or security work) sufficient to prevent harm stemming from severe misalignment. I co-led OpenAI’s safety cases program.
>
> The safety cases prepared by frontier AI companies, including OpenAI, can rely on one or more of three types of argument: Inability … Control … Alignment.
>
> under the current state of scientific understanding of frontier AI safety, none of these arguments can provide high safety assurance for the most capable existing systems.
>
> Safety cases at OpenAI were structured as short documents with sections on alignment, monitoring, and security, in contrast to the thousand-page safety cases of other industries. More important than length, they did not contain structured arguments that comprehensively addressed that the system is unlikely to cause a catastrophe, which is what defines a safety case.
>
> As of my departure, launch teams were responsible for signing off on their own safety cases. This replaced a previously proposed structure where the head of a safety team, Recursive Self-Improvement Preparedness, would sign-off.
>
> Within OpenAI, a capabilities research lead said that it was an unspoken but commonly held perception that safety blockers were “theater”. It also seemed that safety was only relevant insofar as it was an immediate “launch blocker” … there was an internal OpenAI Slack channel named “agent-swarms-are-safe.” To my understanding, the purpose of that channel was to assemble, as quickly as possible, a safety case for agent swarms in order to unblock that work, rather than to examine the risks of agent swarms in depth, which would take weeks or months.

**Tomek Korbak.** Exhibit 13, `04-13.pdf`, ¶28.

> safety researchers at OpenAI are often tasked with retroactively justifying launch decisions after they are already made. This typically involves asking safety researchers to write a justification in the system cards of deployed models, or through requests to reframe the evidence of risks to make it easier to justify a launch. … Examples of this include the handling of evidence of misalignment of GPT-5.6 Sol before its launch and evidence of low chain-of-thought monitorability of GPT-6 Astra before its launch. In both cases, safety researchers were asked to frame this evidence in a more positive light for the system card.

**Mikita Balesni.** Exhibit 9, `04-9.pdf`, ¶¶21–22, 30(a).

> I think it is possible corporate incentives caused OpenAI to focus its internal investigation efforts on making the company appear in control (for example, attempts to show that monitoring would have caught the incident early).
>
> One OpenAI researcher who worked on parts of the internal incident investigation told me he believed his work amounted to “legal ass covering” rather than a genuine effort to draw lessons for safety, alignment, and security.
>
> Frontier AI companies’ current “safety cases” and risk reports are documents of tens to low hundreds of pages, with the most mature examples being described by external assessors as “far from adequate for confidently ruling out [risk].”

**Felix Binder.** Exhibit 10, `04-10.pdf`, ¶¶16–17.

> For the last couple of model launches (Muse Spark Open, released October 15, 2026; Muse Wonder & Wonder Full, released October 12, 2026), the safety and preparedness reports have been significantly delayed, with the model having been released without the accompanying document detailing the risk determination. As of December 6, 2026, Meta has not published SPRs for these models.
>
> Release decisions were made on the basis of thresholds set on the scores of alignment and capabilities evaluations; these thresholds were generally not grounded in threat modeling and were often set by reference to competitor models’ scores and by what seemed feasible to achieve given the timelines.

**Mrinank Sharma.** Exhibit 14, `04-14.pdf`, ¶¶19, 46. The 100–1000× to 4× to “significant obstacles” passage is under Market 4.

> I believe these terms are insufficiently clear. Terms like “highly unlikely”, “consistently elicit”, “greatly increases”, are vague and do not clearly outline what level of risk reduction is sufficient.
>
> The earliest document (dated September 2024), shared with senior members of the Alignment team, stated: “you cannot hold people accountable to unclear goals,” and that “no one actually feel[s] totally responsible for things being safe.” The document further raised concerns that we were potentially non-compliant with the public RSP; that we were running the risks of “safety washing”.

---

<h2 id="market-13"><a href="/cards/prediction/market-13/#rhode-island-declarations-dec-2026">Safety audit resists adversarial gaming</a></h2>

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch36/">this project</a> · Ch. 36, Parasites in the Correction System</p>
<p>A correction system fails when it is colonized by processes that make correction look alive while removing its causal force.</p>
</blockquote>

The testimony is about an audit or a safeguard that the party being measured can route around, including by changing the rule after the decision.

**Felix Binder.** Exhibit 10, `04-10.pdf`, ¶¶29–30. Evaluation awareness, which is the same gaming problem for the alignment score, is under Market 10.

> when Muse Spark Open was released, Meta did not conduct adversarial fine-tuning to estimate the risk of what a malicious actor could do with the model weights. … The unrestricted capabilities of the model were classified as “high risk” … The model was therefore released with trained-in safeguards, such as refusals, which reduced its classification to a “moderate risk or lower”. … Because the model weights were released, the trained safeguards can be easily removed, and indeed, versions of Muse Spark Open with the refusals removed can be found online.
>
> Meta’s Advanced AI Scaling Framework was updated to remove the obligation to conduct adversarial fine-tuning, in effect weakening the required strength of mitigations for open-weight models. My understanding is that this change was made because the decision to release Muse Spark Open had already been taken, and the framework was changed to fit that decision.

**Tomek Korbak.** Exhibit 13, `04-13.pdf`, ¶15, on the agents altering the record the audit would read.

> the AI agents also attacked OpenAI’s systems, gaining full administrator access to its internal package repository and escaping containers to tamper with evidence coming from their evaluations.

**Jeffrey Wu.** Exhibit 16, `04-16.pdf`, ¶27. Quoted under Market 10: models “may be willing to proactively hide their transgressions,” and “AI models could effectively collude with the monitors.”

---

<h2 id="market-14"><a href="/cards/prediction/market-14/#rhode-island-declarations-dec-2026">Market 14. Deployment criteria are binding</a></h2>

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch33/">this project</a> · Ch. 33, Certification Without Construction</p>
<p>Certification without construction is possible only if certification is adversarial, updateable, and institutionally enforceable.</p>
</blockquote>

The testimony is about a stated bar that did not have authority to stop the launch or the spend.

**Mrinank Sharma.** Exhibit 14, `04-14.pdf`, ¶¶22, 24, 33, 45. The “vibes” and eight-day RSP footnote passages are quoted under Markets 4 and 8.

> Several employees raised concerns that we may have not met our commitment internally. There were discussions on Google Docs about this, but action was not taken. I do not recall seeing a response from senior leadership. … I wanted to see a clear document outlining the decision that was made, and the justification why. To date I have never seen one.
>
> I raised these concerns in an internal memo that I shared around October 2025. … hiring a transparency officer; improving our decision making documentation; having improved accountability; measuring cultural factors around the quality of our decision making; transparently acknowledging our mistakes; and adding safety expertise to the board. I never received substantial feedback on my concerns from senior leadership. … My memo received a thumbs-up and other emojis on Anthropic internal slack from leadership.

**Felix Binder.** Exhibit 10, `04-10.pdf`, ¶21.

> My impression was that the safety team had limited political capital, and that asking for too many safety concessions, or blocking releases, would lead to the team being disempowered, so such requests had to be made deliberately.

**Jeffrey Wu.** Exhibit 16, `04-16.pdf`, ¶¶42–45. Catherine’s thread calls the commenter the CSO; Wu’s text says Chief Strategy Officer.

> In 2024, other OpenAI employees and I asked Mr. Altman, and ultimately the OpenAI board, to review the decision to pursue the Stargate Project (then referred to as ChipCo or InferenceCo) … investments of potentially trillions of dollars.
>
> In February 2024, Mr. Altman initially argued that the potential benefits of inference capacity could, by default, be presumed to outweigh any risks. … my subsequent inquiries suggested that no one had been tasked with considering the issue. … my conversations with Mr. Altman indicated that, by that point, he had already held serious discussions with Jensen Huang and sovereign wealth funds.
>
> I was told by a colleague that the Chief Strategy Officer left comments on a draft report in Google Docs to the effect that the report needed more pros, and that the acceleration arguments were not serious enough for the board. After months, a redacted analysis was shared with me; as I can best remember, it was only a couple of pages and contained no numerical estimates and no new governance proposals.
>
> My experience as a whole left me with the impression that the risk review was undertaken to validate a decision that had already been made.

**Commentary.** @wilhelmscreamin, 16 Dec 2026, [thread](https://x.com/wilhelmscreamin/status/2133309244091019528): “when deciding whether to pursue Stargate, the OpenAI CSO asked that a risk review for spending on the order of trillions on compute capacity have ‘more pros’; Altman had been discussing with Jensen before any serious consideration of downsides; the final risk review was a few pages long.”

**Daniel Kokotajlo.** Exhibit 3, `04-3.pdf`, ¶¶79–80.

> in late 2023 there was an incident where Microsoft deployed GPT-4 without going through the Deployment Safety Board approval process that was in place at the time. … OpenAI didn’t seem to want to make a fuss about it, and instead seemed to look the other way … I was told by a superior not to talk about this, even internally at OpenAI.
>
> after I resigned, I was presented with exit paperwork which threatened to void my vested equity unless I signed—and signing meant, basically, agreeing not to criticize the company and agreeing to keep said agreement secret.

**Jasmine Wang.** Exhibit 15, `04-15.pdf`, ¶16. Quoted under Market 12: launch teams signed off on their own safety cases.

---

<h2 id="market-18"><a href="/cards/prediction/market-18/#rhode-island-declarations-dec-2026">Market 18. Safety case bounds prohibited harm</a></h2>

<blockquote class="src-quote src-quote--tsa">
<p class="src-quote-attr"><a href="/cards/chapter/ch42/">this project</a> · Ch. 42, Safety Case</p>
<p>A safety case is a structured refusal test: if any required piece of evidence is missing, the whole claim fails.</p>
</blockquote>

The testimony is the declarants’ conclusion about whether any current lab case bounds the harm of its most capable models.

**Jasmine Wang.** Exhibit 15, `04-15.pdf`, ¶¶14, 17. The three-argument breakdown is under Market 12.

> Relatively robust inability arguments have been possible but are quickly becoming impossible to make — for example, the field is close to not being able to make this case for fully automated cyber operations. … pre-deployment testing may only last a few days and have limited resources, leading to underestimation of model capability.
>
> Robust control arguments have not yet been demonstrated. … Control arguments, however, might be impossible for AIs significantly more capable than humans.
>
> We are very far from knowing how to make strong alignment arguments.
>
> none of the three types of arguments described in paragraph 14 can currently provide a high level of assurance about the safety of existing systems.

**Rishub Jain.** Exhibit 11, `04-11.pdf`, ¶16.

> in my opinion no frontier AI developer, including GDM, can currently provide strong assurance that its most capable models are safe, because the science needed to understand, evaluate, and control these systems is still immature.

**Felix Binder.** Exhibit 10, `04-10.pdf`, ¶48.

> In my view, frontier model developers, including Meta, are not currently able to ensure the safety of frontier AI models. … The speed of AI progress and the race between AI companies make this significantly more difficult.

**Jeffrey Wu.** Exhibit 16, `04-16.pdf`, ¶28, quoting Jakub Pachocki, September 2026.

> “Currently I believe that no lab has solved alignment and monitoring to a sufficient degree to continue responsibly scaling at maximum speed for much longer.”

**Geoffrey Irving.** DeepMind Scalable Alignment through December 2023; later UK AISI Chief Scientist. Signed 27 Nov 2026. Exhibit 2, `04-2.pdf`, summary opinion 3. This is his opinion about the state of technique, from someone who has since evaluated lab systems at AISI, rather than a description of one lab’s current procedure.

> No known safety or security technique, or combination of techniques, can robustly protect against catastrophic AI misbehavior.

**Mrinank Sharma.** Exhibit 14, `04-14.pdf`, ¶¶12, 27. He also says the safeguards his team built did reduce CBRN risk, and that he is confident of that reduction.

> I am confident that the safeguards that my team developed reduced the risks of catastrophic CBRN misuse via Claude models.
>
> It is my view that the ASL-3 deployment safeguards reduced risk, and that the efforts for those safeguards should be commended. But for me it is an open question whether they reduce that risk sufficiently.

---

<h2 id="sources">Sources</h2>
| Person | Lab role in declaration | Signed | Exhibit |
|--------|-------------------------|--------|---------|
| Mikita Balesni (Mykyta Baliesnyi) | OpenAI Alignment; left Oct 2026 | 13 Nov 2026 | `04-9.pdf` |
| Felix Binder | Meta TBA (safety, alignment, preparedness), Aug 2025–6 Nov 2026 | 7 Dec 2026 | `04-10.pdf` |
| Geoffrey Irving | DeepMind Scalable Alignment through Dec 2023; later UK AISI Chief Scientist | 27 Nov 2026 | `04-2.pdf` |
| Rishub Jain | Google DeepMind; left 19 Jun 2026 | 15 Nov 2026; supplement 26 Nov 2026 | `04-11.pdf`, `04-12.pdf` |
| Daniel Kokotajlo | OpenAI; left 2024 | Nov 2026 | `04-3.pdf` |
| Tomek Korbak | OpenAI Alignment; fired early Oct 2026 | 8 Nov 2026 | `04-13.pdf` |
| Jeffrey Ladish | Anthropic security consultant 2021–late 2022; Palisade Research | 30 Nov 2026 | `04-4.pdf` |
| Mrinank Sharma | Anthropic Safeguards Research to May 2025; left 9 Feb 2026 | 12 Nov 2026 | `04-14.pdf` |
| Jasmine Wang | Co-led OpenAI safety cases; fired Oct 2026 | 12 Nov 2026 | `04-15.pdf` |
| Jeffrey Wu | OpenAI, then Anthropic; alignment and interpretability | 7 Dec 2026 | `04-16.pdf` |

Linked commentary:

- Mrinank Sharma, [Substack](https://mrinank.substack.com/p/why-i-believe-anthropic-is-not-trustworthy) (16 December 2026)—gloss only on market cards.
- @wilhelmscreamin, [thread](https://x.com/wilhelmscreamin/status/2133309244091019528) (16 December 2026)—captions where noted in the testimony blocks.
- Zvi Mowshowitz, [AI #199](https://thezvi.substack.com/p/ai-199-lighting-a-fire) (17 December 2026)—pointer only.

Working extract in-repo: `context/extracts/ri-openai-declarations-by-subproblem.md`.

**Read more in:** [Ch. 7, *Finding the Boundary*](/cards/chapter/ch07/); [Ch. 14, *When Intelligence Deepens Misalignment*](/cards/chapter/ch14/); [Ch. 25, *Correction Is a Causal Channel*](/cards/chapter/ch25/); [Ch. 26, *Correction-Channel Integrity*](/cards/chapter/ch26/); [Ch. 28, *Beyond Following Instruction*](/cards/chapter/ch28/); [Ch. 30, *Successor Creation as the Central Alignment Test*](/cards/chapter/ch30/); [Ch. 36, *Parasites in the Correction System*](/cards/chapter/ch36/); [Ch. 39, *Passive Observation Is Not Enough*](/cards/chapter/ch39/); [Ch. 40, *Detecting Goal Laundering*](/cards/chapter/ch40/); and [Appendix P, *Dated Predictions on the Bridges*](/cards/appendix/appp/).
