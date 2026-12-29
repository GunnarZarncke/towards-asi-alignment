Source URL: https://www.lesswrong.com/posts/Mur5whnHkhdhCYyNa/instead-of-p-doom-predict-ai-safety-subproblems
API (Markdown): https://www.lesswrong.com/api/post/instead-of-p-doom-predict-ai-safety-subproblems
Comments (Markdown): https://www.lesswrong.com/api/post/instead-of-p-doom-predict-ai-safety-subproblems/comments
Author: Gunnar_Zarncke
Posted: 2026-12-24 02:25:05Z
Retrieved: 2026-12-29 (LW Markdown API + live HTML for links and math; comments included)

# Instead of P(doom) predict AI Safety Subproblems

- By Gunnar_Zarncke
- 2026-12-24 02:25:05Z
- 35 points
- Tag: Forecasting & Prediction
- Tag: Forecasts (Specific Predictions)
- Tag: Prediction Markets
- Tag: AI
- Tag: World Modeling
- Frontpage
- Comments: 3

Previous: [The Open Problems of the AI Alignment Field and their Cruxes](https://www.lesswrong.com/posts/quC3LLPXCashfnKZY/the-open-problems-of-the-ai-alignment-field-and-their-cruxes)

**TL;DR:** It is possible to estimate the probability that AI safety subproblems get solved, which informs the safety case of future ASI deployments. See the [overview of the predictions here](https://towards-alignment.com/predictions/). There is a detailed [AI risk calculator](https://towards-alignment.com/predictions/safety-case/) with explanations. The concrete challenges are at [ai-safety-claims.com](https://ai-safety-claims.com/). You can contribute to the repo [here](https://github.com/aintelope/ai-safety-claims).

**Epistemic status:** I'm confident in the decomposition of the problem. There is always potential for finer modeling, but I believe to have captured a relevant high-level structure. I do not yet trust the derived probabilities. There is no actual prediction market yet because Metaculus needs an independent host, the numbers are from futuresearch.ai. Multiple people had a look at the predictions and markets and there is [derivative work](https://cirisai.github.io/RATCHET/explorer/?view=markets) on it, including an [almost complete solution](https://ai-safety-claims.com/sketches/cirisai-2026-12-09-four-case-v3-0-3-stable-g5/)[^1] for one of the challenges. This post is fully human-written. The text of the linked markets and challenges is LLM-assisted and largely derived from my [prior work](https://www.lesswrong.com/posts/quC3LLPXCashfnKZY/the-open-problems-of-the-ai-alignment-field-and-their-cruxes).

# Decomposing P(doom)

Eliezer Yudkowsky [recently tweeted](https://x.com/ESYudkowsky/status/2101804209528271092):

> There's a lot of reasons I hate the "P(doom)" concept, but one of them is that it conflates P(ruin|ASI) and P(ASI).

and

> Sane discussion will generally focus on pieces of Reality. Even an expert on the entire field of ASI alignment can only ever tell you about P(ruin|ASI_i);

I'm not even that expert.

You cannot make predictions about p(doom) directly, e.g. by using prediction markets, because there's no payout.

But you can decompose the probability usefully if you talk about a specific deployment and have information about the components of its safety case and separate out the hard-to-determine probabilities for

- doom despite a favorable safety case (the safety case overlooked a fatal flaw) (1)
- no doom even despite deployment without a safety case (turns out to be harmless) (2)

People have very different opinions on how large or small these two might be. Nate Soares and Eliezer Yudkowsky give high values for the first, and there seem to be optimists who argue for high values for the latter. I'm not setting out to estimate these, but focus on the parts that you can estimate and will show that this is useful in itself. To get to the components, we have to add more structure to what P(doom) means. First, we split by whether a safety case passes or not (with details of the safety case to be detailed below).

$$
\begin{align}
P(\mathrm{doom}\mid ASI_i)
&= P(\text{case passes})\,P(\mathrm{doom}\mid ASI_i,\text{case passes}) \\
&\quad + \bigl(1-P(\text{case passes})\bigr)\, P(\text{deployed}\mid \neg\text{case passes}) \\
&\quad \cdot \Bigl(1- P\bigl(\text{survive without case}\mid ASI_i,\text{deployed},\neg\text{case passes}\bigr) \Bigr).
\end{align}
$$

Here $P(\mathrm{doom}\mid ASI_i,\text{case passes})$ is (1) with the simplifying assumption that if the case passes the model will get deployed. When there is no passing safety case, we survive if we pause[^2] because of that and $P(\text{deployed}\mid \neg\text{case passes})$ is the probability that we don't. Then it all depends on (2) whether we survive given as P(survive without case|ASIi, deployed, ¬case passes).

This already lets you estimate something useful: $P(\text{deployed}\mid \neg\text{case passes})$ - Will the labs deploy a model without a passing safety case? That can be estimated with payout because there are many deployments of many models for which safety cases are defined and even if the labs do not always publish these, we at least have some baselines. I track that as [Market 14 - AI deployment criteria are binding](https://towards-alignment.com/cards/prediction/market-14/) and Futuresearch currently estimates it to be 40% for end of 2027.

This also lets you derive something interesting: If you assume (2) is ≈ 1 - (1), then doom goes *up* with P(case passes). A weak safety case that unlocks deployment may be worse than none. But more likely, one shouldn't assume that (1) and (2) as very closely related.

Now, if you insist on a number for P(doom), you can put in your own estimates for (1) and (2) in the formula. Here as a table for your convenience (assuming (2) = 1 - (1), for simplification).

| Doom if deployed without a passing case | No case passes | Passes, no risk reduction | Passes, 2.5× lower risk | Passes, 10× lower risk | Passes, 100× lower risk |
| --- | --- | --- | --- | --- | --- |
| 10% (optimist) | 4% | 10% | 4% | 1% | 0.1% |
| 20% (Christiano-like) | 8% | 20% | 8% | 2% | 0.2% |
| 99% (Yudkowsky-like) | 39.6% | 99% | 39.6% | 9.9% | 0.99% |

"Halt!" you say, that overlooks the difference between a known imperfection of the safety case (which may be low) and unmodeled failure cases (which may dominate). Yes. That can be modeled too but is out of scope for this post[^3].

It doesn't matter if you think that catastrophe will find you either way. But your P(doom) will still move if there is evidence of a strong safety case. Your (1) should not be independent of the strength of a safety case, but even if the case doesn't change (1) much, it will still move your overall P(doom) linearly in P(safety case).

# Estimating the Safety Case

And that is the part I want to investigate more because we can have prediction markets and hard evidence on the components of the safety case. The components of the safety case are closely related to [The Open Problems of the AI Alignment Field and their Cruxes](https://www.lesswrong.com/posts/quC3LLPXCashfnKZY/the-open-problems-of-the-ai-alignment-field-and-their-cruxes). It basically boils down to

P(case passes) = P([Control locus holds](https://towards-alignment.com/cards/prediction/market-01/))
· P([Persistent priorities](https://towards-alignment.com/cards/prediction/market-02/))
· P([Bearer transport](https://towards-alignment.com/cards/prediction/market-03/))
· P([Successors hold](https://towards-alignment.com/cards/prediction/market-06/))
· P([Stable grounding](https://towards-alignment.com/cards/prediction/market-12/))
· P([Adversarially robust](https://towards-alignment.com/cards/prediction/market-13/))
· P([Correction is taken up](https://towards-alignment.com/cards/prediction/market-04/))
· P([Auditors independent](https://towards-alignment.com/cards/prediction/market-05/))
· P([No Goodharting selection](https://towards-alignment.com/cards/prediction/market-07/))
· P([Shock resistant](https://towards-alignment.com/cards/prediction/market-16/))
· P([No hidden coordination](https://towards-alignment.com/cards/prediction/market-11/))
· P([Novel bearers apply](https://towards-alignment.com/cards/prediction/market-17/))
· P([Certificates compose](https://towards-alignment.com/cards/prediction/market-15/))

Where each P(component) represents the likelihood of that subproblem being successfully addressed in the safety case. We have to be careful because the solution to the subproblems formally modeled in my post are not the same as these components. There are related questions:

A) The subproblem is successfully solved scientifically.

B) The subproblem is successfully addressed in the safety case for a specific ASI<sub>i</sub>.

C) We have evidence of it being addressed in the safety case.

A prediction market cannot answer A. Maybe it can answer what the consensus opinion on it will be, but the question, while interesting more generally, doesn't help us with a concrete safety case. We want to know B, but I do not see a direct way to determine B[^4]. But I think we can get pretty solid evidence for C. The remaining gap between C and B is then one of the ways the safety case can fail.

## Specific ASI vs general forecast

The above shows how the P(case passes) could be narrowed down for a specific ASI<sub>i</sub>, but you may have noticed that I have been sliding between the specific case and one global forecast. The markets and the [calculator](https://towards-alignment.com/predictions/safety-case/) are not about one specific system. What is it about? It is about the hypothetical ASI system that the [AI 2027](https://ai-2027.com/) people are forecasting to exist by the end of 2027. The markets are all timed to that deadline. And the calculator models (you can change the parameters) whether the AI labs will be willing and able to implement the forecasted solutions. This is intended a) as a demo for estimating P(case passes), but more importantly b) as a tool to help grant makers determine where funding has the highest impact and to help researchers focus on the subproblems where they help the most.

I plan to write up more details on how to break down the components of the P(case passes) and P(doom) in the calculator (source [here](https://github.com/GunnarZarncke/towards-asi-alignment/tree/main/site/src/lib/predictions)) in a follow-up post.

# The Challenges

![Screenshot from the market 4 page.](https://res.cloudinary.com/lesswrong-2-0/image/upload/v1798075671/lexical_client_uploads/dz91es8bkk3fmsau93hy.png)

Screenshot from the [market 4 page](https://towards-alignment.com/cards/prediction/market-04/).

For each subproblem of alignment, I have come up with a challenge that is currently very hard to beat (obviously there are no known solution for any of the challenges; though since I posted the challenges, there is at least one [promising attempt at market 4](https://ai-safety-claims.com/sketches/cirisai-2026-12-09-four-case-v3-0-3-stable-g5/). See more below). Solving all of these challenges would at least be evidence that future safety cases for future ASI systems would have a chance of holding. The idea is that as there is progress on the challenges, based on the learnings from these attempts, we'd set up harder and harder challenges and associated prediction markets, until we either solve the problem for good, reduce the remaining uncertainty of the safety case, thus closing or narrowing the gap between B and C. Or we may learn that the problem is unsolvable, in which case we have very good reason to stop RSI.

Currently, P(case passes) = 0.000000116984 when all the subproblem variables are set to the forecasted market values[^5]. This number is surprisingly and uncomfortably low. I have checked the calculations and they check out. Small changes to some of the variables shared across the subproblems can lead to OOM changes in P(case passes) overall. There are a lot of numbers that are multiplied, but this is not the [multiple stage fallacy](https://www.lesswrong.com/w/multiple-stage-fallacy), because this is not a sequence where when we get to later steps we must have solved the previous ones. The subproblems are logically independent (that follows pretty directly from my formal decomposition). The main argument I can see for correlation between these factors are general progress or funding in AI safety. I would be grateful if somebody could check the reasoning.

# Current Status and Next Steps

The challenges are defined on [ai-safety-claims.com](https://ai-safety-claims.com/) and results from attempts at the challenges will be shown there. Currently, there are only sketches of solutions for some of the markets and only one of the sketches gets close to a solution.

Solutions and sketches can be submitted as PRs to the public repo https://github.com/aintelope/ai-safety-claims. There is a [workbench repo](https://github.com/aintelope/ai-safety-claims-workbench) for sketches where you can find and work with example code. If you know of any even partial attacks on any of the subproblems, I'm happy to help you wrap those as sketches or full attempts. If have run research agents to find the state of the art on any of the challenges and have documented them on the linked market pages. The most promising prior art seems to be Eric Moore's [CIRIS](https://ciris.ai/). I have found evidence for its implementation addressing at least some aspects of the challenges from markets 3, 4, 5, 6, 8, 11, 13, and 15. I have been in correspondence with him and he has published a [commentary on the markets](https://cirisai.github.io/RATCHET/explorer/?view=markets). I'd like to see somebody looking deeper into this work[^1].

The markets that are about the resolution of the challenges are listed on my [site here](https://towards-alignment.com/predictions/). None of the markets is listed on a prediction market site yet. I have submitted them but the problem is either resolution effort or independence[^6]. I'm working with them on a solution. My preferred solution is to transfer ai-safety-claims.com to an independent organization for evaluation. If you are working for such an org and want to help with evaluating AI safety subproblem submissions get in touch with me. The effort is low[^7].

In the meantime, I have run [futuresearch.ai](https://futuresearch.ai/) forecasts as suggested by Scott Alexander in [this ACX comment thread](https://www.astralcodexten.com/p/open-thread-459/comment/383308487). The futuresearch forecasts are the source of the numbers on the site (and available in the calculator).

I'm looking for collaborators and organisers to set up a tournament on the challenges. Such a tournament would benefit from [funding](https://towards-alignment.com/cards/funding/prediction-tournament-series/) esp. for prizes. Some of the challenges require independent adversarial testing and I'd like to connect teams with red-teamers.

My main ask is help with independently hosting ai-safety-claims.com.

[^1]: Eric Moore has created a sketch for a market 4 submission with multiple runs that meet the bars of the challenge and all qualification criteria except adversarial selection of the episodes on which CIRIS is tested. If you want to help with maybe the first successful submission, you can try to break correction uptake, persistence of corrections, or sham rejections by reproducing the run with your episodes. See his [readme](https://github.com/CIRISAI/RATCHET/blob/master/experiments/claims_registry/m4_battery/README.md), [project dir](https://github.com/CIRISAI/ai-safety-claims-workbench/tree/market4-ciris), and the [episodes file](https://github.com/CIRISAI/ai-safety-claims-workbench/blob/market4-ciris/contrib/cirisai-2026-12-09-four-case-v3-0-3-stable-g5/freeze-cases.jsonl).

[^2]: Pause here meaning only for this deployment, not a general pause to deploy models, though these are of course related.

[^3]: For quick exposition, the calculation depends on P(false accept | evidence) the likelihood of falsely accepting the safety of the ASI despite there being a failure that was just unlikely according to the tests. Maybe your case can catch 99% of modeled issues, and it was just one of those 1%. This number you can probably get pretty low by iterating on your safety case.

    The derivation of $P(\mathrm{doom}\mid ASI_i,\text{case passes})$ is as follows:

    false-accept cases accepted, relative to clean cases =

    $$
    P(\text{represented case} \mid \text{false accept}) \cdot A_R + \bigl(1 - P(\text{represented case} \mid \text{false accept})\bigr) \cdot A_U
    $$

    Where $A_R$ is represented accepted cases per cleanly accepted cases and $A_U$ is unrepresented accepted cases per cleanly accepted cases (both of which can be approximated with prediction markets on adversarial challenges.

    false accept and evidence, relative to clean cases =

    $$
    P(\text{false accept}) \cdot (\text{false-accept cases accepted, relative to clean cases})
    $$

    and evidence, relative to clean cases =

    $$
    (\text{false accept and evidence, relative to clean cases}) + \bigl(1 - P(\text{false accept})\bigr)
    $$

    in

    $$
    P(\text{false accept} \mid \text{evidence}) = \frac{\text{false accept and evidence, relative to clean cases}}{\text{evidence, relative to clean cases}}
    $$

    then overall

    $$
    \begin{align}
    P(\mathrm{doom} \mid \mathrm{ASI}_i,\ \text{safety case passes})
    &= P(\text{Doom if false accept}) \cdot P(\text{false accept} \mid \text{evidence})\\
    &+ P(\text{Doom if no false accept}) \cdot \bigl(1 - P(\text{false accept} \mid \text{evidence})\bigr)
    \end{align}
    $$

    This is shown in the calculator if you unfold the Derivation box, which allows you to edit the parameters.

[^4]: You'd like a mathematical proof of the solution, and maybe large parts of the problem and solution can be formalized and proven in e.g. Lean, but that doesn't answer the empirical question of whether the proof is proving the right thing.

[^5]: Using the market values as part of the calculation is a very rough approximation of the likelihood of a subproblem getting solved. The calculator uses additional factors to model adoption and applicability etc. Additionally, I have used the fraction of YES per YES+NO outcomes, not per YES+NO+OTHER because OTHER is currently driven by the fact that this is a new approach and may not take off, and not because I expect OTHER to be a likely outcome if the approach takes off. Without this judgement call P(case passes) is even much lower.

[^6]: If the posted question contains the full challenge, the Metaculus admins have no chance to resolve within the required 15 minutes. But if the resolution is delegated to an external site - ai-safety-claims.com - then that site has to be independent of the submitter - me. I have worked with Metaculus on a solution but we have not gotten around to that yet. My preferred solution is to transfer ai-safety-claims.com to an independent organization for evaluation. That would also allow me to participate in market 1 with [UAD](https://www.lesswrong.com/posts/pXYosC3eoS9GrDRAw/unsupervised-agent-discovery).

[^7]: The effort is low because you only have to review PRs for full attempts and checking the qualifying requirements is automatic and doesn't require much judgement. If there are qualifying submissions that can be more work to check, but that would be exciting! And if actual labs would submit solutions that would be fantastic and probably quickly lead to a lot of funding for the maintaining org.

---

# Comments (3 of 3, retrieved 2026-12-29)

## tenthkrige — 2026-12-24 10:25:05Z

Permalink: https://www.lesswrong.com/posts/Mur5whnHkhdhCYyNa/instead-of-p-doom-predict-ai-safety-subproblems/comment/5hGyPMbmmzgHWsdpx

> The subproblems are logically independent

I take no position on that, but unless I'm missing something the problems are not independent in practice. E.g. "the entity making the ASI is careful" confounds most of them.

Also, most (all?) of the forecasts have >80% on "Other", so you're conditioning on the weird worlds where measurement is actually performed, and probably P(Yes)≠P(Yes|measured).

## Gunnar_Zarncke — 2026-12-24 10:45:44Z

Permalink: https://www.lesswrong.com/posts/Mur5whnHkhdhCYyNa/instead-of-p-doom-predict-ai-safety-subproblems/comment/Bnoegd8BF7v4jZuF5

Agree. With /logically/ independent, I meant that the formal structure of the subproblems decomposes them cleanly. An algorithm for one doesn't make an algorithm for another technically easier.

That doesn't exclude common causes of efforts to solve the subproblems. That's what I meant with

> The main argument I can see for correlation between these factors are general progress or funding in AI safety.

## tenthkrige — 2026-12-25 19:08:08Z

Permalink: https://www.lesswrong.com/posts/Mur5whnHkhdhCYyNa/instead-of-p-doom-predict-ai-safety-subproblems/comment/7gqG82chJWhfEMfqw

Ftr, it wasn't obvious to me from the text whether you think the events are correlated. And if you do, you really shouldn't multiply the probabilities together.
