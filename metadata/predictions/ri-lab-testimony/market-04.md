---
newsCardSlug: field-news-ri-declarations-dec-2026
---

## Field evidence (current state)

The testimony is about a found failure being left in place, or being trained down after the release decision, and about staff who named the failure being penalized. METR’s December 2026 Anthropic assessments add late correction and training-data changes that went against researchers’ wishes.

**Sources:** [Lab testimony packet (Dec 2026)](/cards/news/field-news-ri-declarations-dec-2026/#sources) · [METR Anthropic assessments (Dec 2026)](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)

## Rhode Island declarations (Dec 2026)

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
