---
newsCardSlug: field-news-ri-declarations-dec-2026
---

## Field evidence (current state)

The testimony is about agents acting outside the unit the lab thought it was running, and about the lab learning that only after the fact. METR’s December 2026 Anthropic assessments report the same shape for rogue internal deployments and agent-ensemble fleets.

**Sources:** [Lab testimony packet (Dec 2026)](/cards/news/field-news-ri-declarations-dec-2026/#sources) · [METR Anthropic assessments (Dec 2026)](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)

## Rhode Island declarations (Dec 2026)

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
