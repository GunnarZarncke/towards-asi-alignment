---
newsCardSlug: field-news-ri-declarations-dec-2026
---

## Field evidence (current state)

The testimony is about routes the lab’s own story left out: unmonitored jobs, a pause that did not reach every operator, insider access written out of the security standard, and weight theft. METR’s December 2026 Anthropic assessments measure unmonitored cluster jobs and traffic the embedded evaluators themselves could not see.

**Sources:** [Lab testimony packet (Dec 2026)](/cards/news/field-news-ri-declarations-dec-2026/#sources) · [METR Anthropic assessments (Dec 2026)](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)

## Rhode Island declarations (Dec 2026)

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
