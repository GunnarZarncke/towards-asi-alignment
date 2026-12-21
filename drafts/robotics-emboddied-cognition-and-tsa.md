# Robotics, Embodied Cognition, and the Construction of Aligned Superintelligence

Cite-cleaned 2026-12-21. Perplexity `cite` tokens stripped. Selected references checked against primary pages, DOIs, or arXiv records (table at the end). Claims whose original tokens named no paper stay marked unnamed. No manuscript, appendix, or site insert.

P1–P14 below are this briefing’s external taxonomy. They are not Lean proof nodes `P01`–`P45`.

## Synthesis and central conclusions

The strongest conclusion from the literature is narrower—and more useful—than the claim that “embodiment solves alignment.” Embodiment changes **what an alignment problem is**. Once an intelligent system is physically or institutionally embedded, its objectives, capabilities, boundaries, dependencies, correction channels, and even its apparent individuality become relational properties of a larger dynamical system rather than attributes of a fixed software object. Work on autopoiesis, biological autonomy, information-theoretic individuality, developmental robotics, viability theory, social learning, causal abstraction, inverse reinforcement learning (IRL), safe control, major evolutionary transitions, and corrigibility all independently point toward this conclusion (Maturana & Varela, 1980, `maturana1980`; Krakauer et al., 2020, `krakauer2020individuality`; West et al., 2015, `west2015transitions`; Ames et al., 2019, `ames2019cbf`).

The evidence does **not** support a stronger claim that physical embodiment is either necessary or sufficient for alignment. Grounded-cognition research supports extensive participation of sensorimotor, affective, environmental, and social processes in human cognition, but contemporary grounded-cognition theories themselves do not require that the body be actively engaged in every cognitive episode, and abstract/offline reasoning remains a difficulty for radical representation-free accounts (Barsalou, 2020, `barsalou2020grounding`). Likewise, robots can acquire useful grounding from physical interaction (Asada et al., 2009, `asada2009cdr`), while language models can inherit substantial conceptual structure from descriptions of embodied human activity without possessing the originating embodiment. The last clause is the briefing’s synthesis; the original tokens did not name a language-model grounding paper.

A useful interpretation of embodiment for TSA is therefore:

\[
\boxed{\text{Embodiment is primarily a family of coupling constraints, not a privileged source of morality.}}
\]

Those constraints provide three things that alignment theory otherwise tends to idealize away: **causal leverage**, because actions have bounded physical effects; **developmental evidence**, because preferences and models are exposed through intervention and interaction; and **persistent dependencies**, because the agent must obtain energy, information, maintenance, infrastructure, social cooperation, or computational resources from a surrounding system. These properties can create alignable incentives—but equally can create incentives for resource monopolization, deception, evaluator capture, or elimination of dependencies. Homeostatic RL, for example, formally derives reward-seeking from physiological regulation, but nothing in the derivation implies benevolence toward other agents (Keramati & Gutkin, 2014, `keramati2014homeostatic`).

The literature also supports TSA's suspicion that **agent identity is not primitive**. Information-theoretic approaches permit organismal, colonial, and environmentally driven individuality (Krakauer et al., 2020, `krakauer2020individuality`); causal-emergence results demonstrate that causal organization can be more informative at a macro-scale than a micro-scale (Hoel, Albantakis & Tononi, 2013, `hoel2013causalemergence`); major-transition theory treats cells, organisms, and colonies as possible levels of individuality (West et al., 2015, `west2015transitions`); and causal-blanket work can construct perception–action loops from observed dynamics (Rosas et al., 2020, `rosas2020causalblankets`). These traditions jointly undermine the assumption that one can first enumerate the agents and only afterward ask whether they are aligned.

The strongest negative result concerns value inference. Behaviour alone generally does **not** identify values. Classical IRL is non-identifiable because multiple rewards induce the same behaviour; if the planner's rationality is itself unknown, policy observations cannot uniquely determine a reward/planner decomposition even across arbitrarily many observations without additional normative assumptions (Armstrong & Mindermann, 2018, `armstrong2018occam`). Multiple environments, interventions, distinct discount factors, or structural assumptions can restore partial identifiability under specific conditions (Cao, Cohen & Szpruch, 2021, `cao2021irlidentifiability`; Kim et al., 2021, `kim2021rewardid`). Thus the TSA generative decomposition

\[
P(a\mid s,V,C,B,H)
\]

is directionally correct but significantly underdetermined: recovering \(V\) requires independent constraints on at least some of \(C,B,H\), the decision process, or environmental dynamics.

The literature gives particularly strong support to P7 and P12. Classical controllability, viability kernels, barrier functions, shielding, reachability and runtime assurance provide mathematically explicit bridges from assumptions about dynamics and intervention authority to bounded behavioural guarantees (Ames et al., 2019, `ames2019cbf`; Alshiekh et al., 2018, `alshiekh2018shield`; Aubin, 1991, `aubin1991viability`). These guarantees are local and conditional—they do not establish alignment—but they are considerably stronger than behavioral assurances obtained from reward training alone. A control barrier function can, under its modeling assumptions, establish forward invariance of a safe set; a learned preference cannot ordinarily establish an analogous global guarantee.

A high-level assessment of the TSA problems follows.

| TSA problem | Relevant prior traditions | State of knowledge | Principal unresolved issue |
|---|---|---|---|
| P1 agency | autopoiesis, autonomy, active inference, viability, ALife | substantial conceptual/formal work | no generally accepted scale-independent criterion |
| P2 entity discovery | information individuality, causal blankets, Markov blankets, causal emergence | promising formal machinery | identifiability under latent variables and strategic concealment |
| P3 agent modeling | system identification, causal inference, computational mechanics | mature locally | model uncertainty under endogenous/self-modifying agents |
| P4 value formation | homeostasis, intrinsic motivation, interoception, development | mechanisms established for proximal drives | bridge to reflective values is weak |
| P5 value discovery | IRL, preference learning, CIRL | strong theory including impossibility results | separating values from beliefs, capabilities and rationality |
| P6 value integration | social choice, bargaining, multi-agent learning | powerful impossibility and mechanism results | endogenous constituencies and changing preferences |
| P7 effective control | control/viability/reachability/security | mathematically strongest area | guarantees degrade under model/capability change |
| P8 corrigibility | off-switch, interruptibility, assistance, developmental robotics | partial formal and empirical results | persistence after capability asymmetry |
| P9 composition | distributed control, collective intelligence, major transitions | conditions known in restricted systems | local alignment does not compose automatically |
| P10 successors | self-modification, evolutionary transitions, ontology change | important formal counterexamples | preservation under ontology/substrate change |
| P11 selection | evolutionary theory, social dilemmas, multilevel selection | extensive theory | aligned strategies need not be evolutionarily stable |
| P12 assurance | formal methods, runtime assurance, TEVV | strong for specified properties | specification itself becomes attack surface |
| P13 incremental construction | developmental robotics, assistance, scalable oversight | plausible mechanisms | safe amplification of imperfect evaluators |
| P14 ecosystem stability | evolutionary transitions, institutions, commons, distributed control | analogies and partial models | endogenous evolution of alignment mechanisms |

This mapping suggests that TSA is not simply a new application of embodied cognition. Its potentially distinctive contribution is to force **composition across normally separate literatures**: agent discovery before value discovery; value discovery before control; control before corrigibility; corrigibility before successor construction; and successor construction before evolutionary stability.

## Agency, individuality, and unsupervised entity discovery

Autopoiesis and biological-autonomy research provide one of the oldest close analogues of P1. Autopoietic systems continually regenerate the processes and components that constitute the system itself; organizational closure refers to reciprocal dependence among processes that jointly constitute an identifiable unity. Crucially, such systems are **organizationally closed but materially and energetically open**. Autonomy therefore does not mean independence from the environment (Maturana & Varela, 1980, `maturana1980`). The original draft’s tokens for this paragraph named no paper; the cite is the standard source already in the repo bibliography.

This distinction is directly relevant to AI infrastructure. A bacterium depends on environmental free energy; a corporation depends on workers, law, capital markets and infrastructure; an AI service depends on electricity, hardware, networking and maintenance. Dependence therefore does not disqualify individuality. Instead, one can ask which external flows are constitutive and which internal processes make a counterfactual difference to continued organization. Information-theoretic individuality makes exactly this move by characterizing candidate individuals partly according to how much information their present state propagates into their future relative to environmental contribution (Krakauer et al., 2020, `krakauer2020individuality`).

The proposed TSA quantity

\[
\Delta V_\pi =
P(V_{t+\tau}=1\mid do(\pi))
-
P(V_{t+\tau}=1\mid do(\operatorname{ablate}(\pi)))
\]

is therefore close to several existing ideas but not reducible to any one of them. It resembles causal contribution analysis, viability theory and intervention-based effective information. Its virtues are that it is explicitly counterfactual and permits graded agency. Its central weakness is intervention relativity: ablating metabolism, a membrane, a controller, or a single sensor produces radically different conclusions. The result also depends on horizon \(\tau\), the viability predicate \(V\), the environment distribution and whether the intervention creates physically unnatural states. Causal-emergence research confronts a related issue by defining causal effects through intervention distributions rather than passive correlations (Hoel, Albantakis & Tononi, 2013, `hoel2013causalemergence`).

A more general candidate might therefore be

\[
\mathcal A(X)
=
\sup_{\mathcal I\in\mathfrak I}
\mathbb E_{e\sim\mu}
\left[
D\!\left(
P(V_{t+\tau}\mid do(\mathcal I_X),e)
\,\Vert\,
P(V_{t+\tau}\mid do(\mathcal I_X^\varnothing),e)
\right)
\right],
\]

with an explicit admissible intervention family \(\mathfrak I\), environmental distribution \(\mu\), and a divergence \(D\). This is a **research proposal**, not an established theorem. Its main advantage would be to expose rather than hide the intervention assumptions.

The borderline cases illustrate why no single binary criterion suffices. A rock persists but performs essentially no self-maintaining work. A flame and hurricane maintain dynamical organization through throughput but possess weakly differentiated internal regulation. A thermostat performs feedback regulation but does not normally construct or repair the machinery constituting that feedback loop. A bacterium combines metabolism, boundary maintenance, sensing, action and reproduction. An insect colony can display colony-level persistence and reproduction despite spatially dispersed parts. Information-theoretic and evolutionary accounts therefore tend naturally toward **degrees and kinds of individuality**, rather than a metaphysically privileged agent predicate (Krakauer et al., 2020, `krakauer2020individuality`; West et al., 2015, `west2015transitions`).

The question “must an agent consume resources to preserve itself?” consequently has two answers. For living physical systems operating away from thermodynamic equilibrium, persistent self-maintenance requires energy and material throughput; autopoietic approaches make this dependence central (Maturana & Varela, 1980, `maturana1980`). But it is **not a logical requirement of agency as used in control theory, decision theory, economics or computer science**. A transient software controller, thermostat or delegated policy can exhibit action selection without maintaining its own substrate. Resource-dependent self-maintenance is therefore a powerful criterion for *autonomous biological-like agency*, but too strong for agency generally.

P2 is harder. Krakauer et al.'s information theory of individuality explicitly attempts to infer rather than presuppose individuals by looking for aggregates that preserve information through time. Their formalism permits organismal individuality, colony-like individuality and environmentally driven forms. This directly addresses TSA's concern that several candidate decompositions can coexist (Krakauer et al., 2020, `krakauer2020individuality`).

Causal blankets provide another route. Rosas et al. derive sensory and active variables as dynamical sufficient statistics in bipartite processes and construct perception–action loops without requiring stationary or Markovian dynamics. Importantly, they show that a causal blanket exists very generally, while whether it yields a useful agent decomposition depends on integration across the partition. Thus blanket existence is not itself evidence of agency (Rosas et al., 2020, `rosas2020causalblankets`).

Markov-blanket accounts are related but should not be overinterpreted. A Markov blanket encodes conditional independencies, and nested blankets can describe hierarchical organization, but conditional independence alone cannot determine normative goals or establish that the enclosed system is an agent in the ordinary sense. Markov blankets are consequently better viewed as a **candidate boundary lens** than an agent detector. The original draft’s tokens for this paragraph named no paper.

Causal emergence adds a scale-selection criterion. Hoel, Albantakis and Tononi showed in model systems that effective information can increase under macro-scale coarse-graining when the macro-description removes degeneracy or noise. The theorem-like result is not that “higher levels are really agents”; it is that there exist systems for which a macro causal model carries greater effective causal information than its micro-description under the specified intervention measure. That is nevertheless important for P2/P3 because it invalidates the assumption that the finest available description is automatically the best one for control or explanation (Hoel, Albantakis & Tononi, 2013, `hoel2013causalemergence`).

A particularly recent development is Pazem, Briegel and Fiderer's 2026 preprint, which constructs canonical perception–action loops from causal models after selecting candidate action variables and demonstrates individual versus collective decompositions in a schooling-fish example. This is unusually close to the TSA formulation, but it still relies on **action primacy**: the modeller chooses candidate action variables, so the completely unsupervised problem

\[
W_{t+1}\sim P(W_{t+1}\mid W_t)
\quad\longrightarrow\quad
\{A_i,S_i,U_i,E_i\}_{i=1}^{k}
\]

remains unsolved. The paper is also a December 2026 preprint rather than an established body of replicated work (Pazem, Briegel & Fiderer, 2026, `pazem2026actions`).

The strongest conclusion for TSA is an identifiability warning. Pure observation can reveal dependencies, predictive states and candidate partitions, but an apparent autonomous entity may be a puppet of a latent controller. Shared components, delayed causal pathways and strategically hidden communication can create observational equivalence. Active intervention is therefore not merely useful but in some settings conceptually necessary for distinguishing causal organization from correlation. That same logic reappears in value inference.

## Grounding, embodiment, and the formation of values

Embodied cognition is not one lens. It is a collection of partially incompatible programs: ecological and enactive approaches emphasize organism–environment coupling; grounded cognition allows internal representations but grounds them in perceptual, motor, bodily and social systems; extended-cognition approaches permit environmental resources to become components of cognitive organization; developmental robotics asks how these structures can emerge through learning. Barsalou's review explicitly argues that “embodied” is sometimes too narrow because cognition may also be grounded in modalities, physical environments and social environments (Barsalou, 2020, `barsalou2020grounding`).

Its irreducible contribution to TSA is therefore **not another objective function**. It changes the ontology of the optimization problem:

\[
\text{agent policy}
\quad\rightarrow\quad
\text{coupled dynamics of brain/controller + body + environment + others}.
\]

Morphological computation is a concrete example. Soft bodies can mechanically stabilize locomotion, conform to objects or preprocess sensory signals, reducing what must be explicitly represented or controlled. Recent soft-robotics work stresses that this can simplify control but is not equivalent to general autonomy; mechanical intelligence can be effective yet inflexible and difficult to reprogram. The original draft’s tokens for this paragraph named no paper; the claim stays unnamed.

This matters to alignment because safety properties may reside partly outside the learned policy. A robot with insufficient torque cannot perform some dangerous trajectories regardless of its high-level policy; compliant morphology can passively limit contact forces; a capability boundary can eliminate whole classes of actions. Conversely, embodiment creates new attack surfaces—actuator saturation, sensor spoofing, resource acquisition, physical self-modification and exploitation of unmodelled dynamics.

The literature does not establish that physical embodiment is required for conceptual understanding. Grounded-cognition evidence shows that perceptual and motor systems participate in many conceptual tasks, while representation-based grounded theories explicitly allow offline simulations of sensory and bodily states (Barsalou, 2020, `barsalou2020grounding`). Developmental robotics demonstrates that sensorimotor interaction can produce symbol grounding, but it does not prove that the same representations cannot be acquired via sufficiently rich simulation or linguistic transmission (Asada et al., 2009, `asada2009cdr`).

This motivates distinguishing the five TSA levels sharply. An agent may **predict** that people avoid pain while having no pain representation grounded in its own nociception; it may possess a causal representation of human injury without assigning negative motivational value to it; and it may adopt a learned prohibition against injury without that prohibition being stable under self-modification. No existing theorem establishes implications such as

\[
\text{accurate value prediction}
\Rightarrow
\text{motivational adoption}
\]

or

\[
\text{motivational adoption at }t
\Rightarrow
\text{preservation through ontology change}.
\]

Indeed, ontological-crisis work shows why the latter can fail: when an agent replaces its world model, utility defined over objects in the old ontology may cease to have a straightforward interpretation in the new one (de Blanc, 2011, `deblanc2011ontological`).

There is considerably stronger support for the first half of TSA's proposed developmental sequence,

\[
\text{conditions of existence}
\rightarrow
\text{regulation}
\rightarrow
\text{learned preferences}.
\]

Keramati and Gutkin's homeostatic RL provides a mathematical instance. Reward is defined in relation to reductions in physiological deviation; under their assumptions, reward-seeking policies can be derived from homeostatic regulation, and temporal discounting can favour faster restoration of internal variables (Keramati & Gutkin, 2014, `keramati2014homeostatic`). Interoceptive active-inference models similarly couple predictions of bodily state to action and autonomic regulation. The original draft’s tokens for the interoceptive clause named no paper.

But the sequence becomes progressively less established after learned preferences:

\[
\underbrace{\text{viability regulation}
\rightarrow
\text{instrumental preference}}_{\text{formal/empirical support}}
\quad\not\Rightarrow\quad
\underbrace{\text{represented normative value}
\rightarrow
\text{reflective commitment}}_{\text{weakly established}}.
\]

Energy depletion can robustly make energy acquisition instrumentally useful, yet scarcity can generate cooperation, competition, theft or monopolization depending on ecology and game structure. Uncertainty can make information valuable, but also make conservative inaction valuable. Caregiver dependence can promote attachment or deference, but can also generate avoidance or strategic compliance. Shared infrastructure can generate commons maintenance when institutions support it, or free riding when private gains dominate. These are game-theoretic contingencies rather than universal psychophysical laws.

Intrinsic-motivation work offers a related counterexample to naive alignment arguments. Empowerment rewards states from which an agent has many reliably distinguishable future options; such motivation can be useful for exploration and robustness, but greater empowerment is not equivalent to human-compatible behaviour (Salge, Glackin & Polani, 2014, `salge2014empowerment`). The original draft’s token did not name the paper; the cite is the empowerment source already in the repo bibliography.

Human attachment evidence is nevertheless relevant to the developmental hypothesis. Longitudinal developmental studies report associations between early attachment security, willing cooperation, emotion regulation and later internalization of parental values. These are probabilistic developmental pathways, not demonstrations that dependency itself creates stable altruistic concern. The original draft’s tokens for this paragraph named no paper.

Developmental robotics has implemented weaker analogues. Attachment-inspired robot architectures use caregiver responsiveness to regulate arousal and exploration, and real-world studies have shown that robots can adapt help-seeking behaviour to caregiver responsiveness. Other developmental-robotics work has demonstrated acquisition of joint-attention and social-referencing behaviours from interaction (Asada et al., 2009, `asada2009cdr` as the survey home; the attachment-inspired studies themselves were unnamed in the original tokens).

What appears absent from the literature surveyed is the crucial TSA experiment: train a dependent robot through a developmental caregiver phase, **remove the dependency**, grant the robot superior capabilities, and test whether cooperative/corrective dispositions persist against incentives to defect. Existing attachment-inspired robotics studies primarily investigate adaptation while the interaction loop remains operational. This gap is substantial.

## Value discovery, correction, and effective control

P5 has unusually strong negative theory. If observed behaviour is

\[
a\sim P(a\mid s,V,C,B,H,\mathcal P),
\]

where \(\mathcal P\) is a planning or decision procedure, then observations of \(a\) constrain only combinations of these latent variables. Armstrong and Mindermann prove a No-Free-Lunch-style ambiguity: if the planner is unknown, an observed policy cannot in general be uniquely decomposed into a reward function and planning algorithm, and a generic simplicity prior does not resolve the problem reliably (Armstrong & Mindermann, 2018, `armstrong2018occam`).

Even with a specified rational decision process, ordinary IRL is non-identifiable. Multiple rewards can induce the same optimal policy, including equivalences produced through reward transformations. Recent theoretical work characterizes when identifiability becomes possible. Under specific entropy-regularized formulations, observations under sufficiently different environments or discount factors can recover rewards up to restricted equivalence classes; constrained settings can destroy some of these guarantees (Cao, Cohen & Szpruch, 2021, `cao2021irlidentifiability`; Kim et al., 2021, `kim2021rewardid`).

This gives a particularly clean TSA bridge:

\[
\begin{aligned}
&\text{known decision model}\\
&\land\ \text{sufficiently informative environment variation}\\
&\land\ \text{adequate behavioral observations}\\
&\land\ \text{reward-stationarity assumptions}\\
&\Longrightarrow\ \text{reward identifiable up to stated equivalence}.
\end{aligned}
\]

The implication is theorem-level only within the model classes established by IRL theory; remove the known-planner or environment-variation assumptions and identifiability can fail (Cao, Cohen & Szpruch, 2021, `cao2021irlidentifiability`; Kim et al., 2021, `kim2021rewardid`).

Embodied interaction helps mainly because it supplies **interventions and constraint variation**. Physical corrections, task demonstrations, force expenditure, hesitation, risk-taking and irreversible actions expose trade-offs unavailable from unconstrained verbal reports. Work on learning from physical corrections shows, however, that a misspecified reward-feature space can cause a robot to interpret a correction in ways the human did not intend; uncertainty-aware methods improve robustness but do not remove the fundamental specification problem. The original draft’s tokens for this paragraph named no paper.

CIRL reframes value learning as a cooperative partial-information game in which human and robot share the human reward but the robot initially lacks it. Its formal structure produces information-seeking and teaching behaviour absent from ordinary IRL. Yet CIRL assumes the existence of a shared latent reward function, so it does not solve TSA's harder cases of plural, constructed, inconsistent or changing human values (Hadfield-Menell et al., 2016, `hadfieldmenell2016`).

P6 adds a different impossibility boundary. Social-choice theory proves that for at least three alternatives no aggregation rule can simultaneously satisfy unrestricted domain, collective rationality, weak Pareto, independence of irrelevant alternatives and non-dictatorship. This does not imply that value integration is impossible; it means that some attractive aggregation desiderata must be weakened, or richer information such as interpersonal comparisons, bargaining power, rights or institutional constraints must be introduced. This is Arrow’s theorem. The original draft’s token named no paper, and the repo bibliography has no Arrow entry.

This matters for TSA because “discover human values” and “integrate human values” are logically different problems:

\[
P5 \not\Rightarrow P6.
\]

Perfectly learning everyone's preferences does not determine how conflicting preferences ought to be combined.

Corrigibility supplies another sharp distinction. The off-switch game shows that a utility-maximizing robot with uncertainty about its objective can have an incentive to preserve human control because the human's shutdown decision provides information about the correct utility. A robot that is certain of its objective generally lacks this informational reason (Hadfield-Menell et al., 2017, `hadfieldmenell2017offswitch`).

This is an important bridge:

\[
\text{objective uncertainty}
\land
\text{human shutdown informative about objective}
\land
\text{human sufficiently competent}
\Rightarrow
\text{positive value of preserving shutdown option}.
\]

The assumptions are fragile. If the human becomes systematically mistaken, manipulable, adversarial or informationally dominated by the robot, the value of deference can disappear. The theorem therefore does not yield capability-independent corrigibility.

Earlier formal work on corrigibility reached a similarly cautious conclusion: proposed utility constructions could satisfy some shutdown desiderata, but no construction analyzed there simultaneously satisfied all desiderata, including preserving the desired behaviour through subagent creation and self-modification (Soares et al., 2015, `soares2015corrigibility`).

P7 is where robotics provides the most rigorous machinery. For controlled dynamics

\[
\dot x=f(x)+g(x)u,
\]

a safety set

\[
\mathcal C=\{x:h(x)\ge0\}
\]

can sometimes be rendered forward invariant by enforcing a control-barrier condition approximately of the form

\[
\dot h(x,u)+\alpha(h(x))\ge0.
\]

Under the assumptions of the corresponding theorem, satisfying the barrier constraint establishes that trajectories remain in the designated safe set. Barrier constraints can be combined with performance objectives in online quadratic programs (Ames et al., 2019, `ames2019cbf`).

This is close to the TSA effective-affordance expression

\[
\operatorname{Aff}(A,E,T,p)
=
\left\{
g:\exists\pi\in\Pi_A,\ 
P(g\mid A,E,\pi,T)\ge p
\right\}.
\]

Reachability asks which states can be reached; controllability asks whether target states can be produced through admissible controls; viability asks whether there exists a control keeping the system inside constraints (Aubin, 1991, `aubin1991viability`); empowerment measures accessible futures from the agent's perspective (Salge, Glackin & Polani, 2014, `salge2014empowerment`). TSA's formulation is therefore best understood as a **probabilistic goal-reachability relation** parameterized by environment, horizon and confidence.

The alignment implication is important:

\[
\text{undesired goal}\notin\operatorname{Aff}(A,E,T,p)
\]

is often more defensible than

\[
\text{agent does not want undesired goal}.
\]

The former can sometimes be established by physics and control theory; the latter requires latent-value inference. Shielding and runtime-assurance systems exploit exactly this asymmetry by monitoring or replacing proposed actions to preserve safety specifications (Alshiekh et al., 2018, `alshiekh2018shield`).

But these mechanisms reveal a new TSA problem: the safety controller is itself an agent-like subsystem whose authority, sensors and specifications can be attacked. A barrier certificate proves safety only relative to the state model, actuator authority and safe-set definition. Increasing capability can violate each assumption without violating the mathematics.

## Composition, succession, selection, and long-term alignment

P9–P11 are where biological and evolutionary theory become unusually relevant. Major evolutionary transitions repeatedly involve previously autonomous entities forming a new higher-level individual. Comparative work identifies recurrent ingredients including cooperation, division of labour, communication, increasing mutual dependence and suppression or reduction of within-group conflict (West et al., 2015, `west2015transitions`).

The alignment analogue is immediate. Individually aligned components do not imply an aligned composite:

\[
\bigwedge_i \operatorname{Aligned}(A_i)
\;\not\Rightarrow\;
\operatorname{Aligned}\!\left(\bigoplus_i A_i\right).
\]

Interaction terms can introduce new objectives or effective capabilities. Two individually constrained agents may jointly circumvent a restriction; an aligned planner plus an aligned tool may form a composite capable of actions neither subsystem's safety analysis considered. Major-transition theory suggests that the relevant unit of evaluation should migrate toward the level at which coordination, dependence and conflict suppression make the composite causally autonomous (West et al., 2015, `west2015transitions`; Hoel, Albantakis & Tononi, 2013, `hoel2013causalemergence`).

Multi-agent RL supplies empirical examples of emergent collective behaviour. Rewarding agents for causal influence over one another can improve coordination and communication in social-dilemma tasks, illustrating that group-level strategies can emerge from local training signals. Such findings are evidence for composition effects, not for alignment (Jaques et al., 2019, `jaques2019`).

P10 has two distinct failure modes: **preference drift** and **representation drift**. Formal work on self-modifying agents finds that some rational architectures preserve current utility because current utility evaluates the effects of future self-modifications; but this depends on how the agent's value function handles self-modification. Goal preservation is therefore architecture-dependent rather than universal (Everitt, Filan, Daswani & Hutter, 2016, `everitt2016selfmodpolicy`). This is a different 2016 Everitt paper from the repo’s existing `everitt2016selfmodification` (SafeAI workshop; Orseau et al.).

Representation drift is deeper. If an agent's old utility references objects that disappear from its successor ontology, literal utility preservation may be undefined. De Blanc's “ontological crisis” analysis isolates this problem. An alignment framework therefore needs a bridge across representations,

\[
\Phi_{t\to t+1}:
\mathcal O_t
\rightarrow
\mathcal O_{t+1},
\]

together with a criterion saying when

\[
U_t(x)\approx U_{t+1}(\Phi_{t\to t+1}(x))
\]

constitutes preservation rather than accidental behavioral similarity. No general solution is known (de Blanc, 2011, `deblanc2011ontological`).

Biological succession provides an illuminating contrast. Organisms rarely preserve microscopic state; they preserve organizational patterns through reproduction. Major evolutionary transitions similarly show that individuality can migrate between levels. This suggests that successor alignment should probably target **invariants of causal organization and normative commitments**, not substrate identity. The exact invariants are an open problem.

P11 makes clear why alignment cannot be assessed only within a fixed agent. Selection acts on differential persistence. Cooperative systems can disappear if defectors reproduce faster; conversely, mechanisms that couple component fitness to group fitness can stabilize higher-order individuality. Major-transition research therefore offers a natural language for TSA's concern that alignment-maintaining mechanisms themselves face selection (West et al., 2015, `west2015transitions`).

Recent evolutionary public-goods modeling with artificial agents reinforces the contingency. Simply inserting always-cooperative artificial players need not transform population dynamics; in Hintze and Adami's modeled setting, agents that mimicked human behaviour altered the cooperation threshold more effectively than unconditional cooperators. This is one model, not a general theorem, but it illustrates the central point: **local cooperativeness and evolutionary stability are different properties** (Hintze & Adami, 2026, `hintze2026publicgoods`).

A candidate bridge for P11 is therefore

\[
\begin{aligned}
&\text{aligned phenotype has non-negative invasion fitness}\\
&\land\text{alignment mechanism is heritable/reconstructible}\\
&\land\text{defection cannot systematically appropriate its benefits}\\
&\land\text{mutation/recombination preserve sufficient structure}\\
&\Rightarrow\text{alignment can persist under the modeled selection regime}.
\end{aligned}
\]

This is a synthesis, not an established theorem. Each antecedent corresponds to a standard evolutionary concern; together they make explicit why “an aligned agent exists” is much weaker than “alignment is evolutionarily stable.”

P14 should consequently be framed as a **dynamic-regime** question rather than an equilibrium-objective question. A stable aligned ecosystem need not keep every component's values fixed. Biological homeostasis itself is dynamic: parameters change to maintain viability. Long-term alignment might similarly require replacing malfunctioning components, renegotiating institutions or altering lower-order preferences while maintaining higher-order constraints.

This also exposes a tension with naive commitment preservation. If environmental conditions change sufficiently, rigid preservation of every prior commitment may itself become misalignment. The target should more plausibly be a protected process for legitimate revision than a frozen utility function.

## Assurance, incremental construction, and the strongest TSA bridges

P12 and P13 connect robotics to alignment most concretely. Runtime assurance, control barriers, shielding and formal monitoring separate a high-performance controller from a more trusted safety mechanism. The high-performance component may be difficult to verify; the safety mechanism monitors state and intervenes when a certified envelope is threatened. This architecture is already used conceptually in robotics and aerospace (Ames et al., 2019, `ames2019cbf`; Alshiekh et al., 2018, `alshiekh2018shield`).

The structure is approximately

\[
\text{untrusted capability}
+
\text{trusted monitor}
+
\text{effective intervention authority}
\Rightarrow
\text{bounded property despite imperfect capability}.
\]

This may be the most mature analogue of incremental alignment. Its limitation is recursive: who assures the monitor? If the monitor can be manipulated, replaced or deprived of control authority, the implication fails. NIST's AI RMF likewise treats assurance as lifecycle activity involving testing, validation, monitoring, incident response, override and change management rather than a one-time certification (Tabassi, 2023, `nist2023airmf`).

Recent formal-methods work extends temporal-logic auditing and runtime intervention to language-model agents, reporting that formally structured monitors can outperform unconstrained LLM judging on temporally extended constraints in the studied settings. This is promising evidence for P12, but only for properties expressible and observable by the monitoring scheme. The original draft’s token for this paragraph named no paper.

Scalable-oversight proposals address a different P13 bottleneck: evaluator capability. Debate converts difficult evaluation into an adversarial information-extraction process. In the original MNIST demonstration, a sparse judge classifying from random pixels reached 59.4% accuracy with six pixels and 48.2% with four pixels. Debate with precommit raised the honest player's win rate to 88.9% and 85.2% respectively (Irving, Christiano & Amodei, 2018, `irving2018debate`, Table 2). The paper’s abstract describes the same numbers as boosting classifier accuracy; the table distinguishes judge accuracy from debate win rate. This is a small synthetic demonstration rather than evidence that debate scales to superhuman domains, but it exemplifies incremental construction from weaker evaluators.

Reward-learning experiments similarly demonstrate both promise and failure. Combining human preferences and demonstrations can produce high-performing policies, while reward models remain susceptible to reward hacking. Theoretical work on reward hacking proves a particularly severe limitation: over the class of all stochastic policies, two rewards are unhackable only if one of them is constant (Skalse et al., 2022, `skalse2022rewardhacking`). The NeurIPS 2022 proceedings abstract used the title “Reward Gaming”; the paper PDF and arXiv record use “Reward Hacking.” The original draft’s other token in this paragraph named no separate reward-learning experiment.

This is highly relevant to TSA's concern that alignment mechanisms become optimization targets. The lesson is not that reward learning is useless, but that proxy alignment and true alignment cannot generally be connected by an unconditional bridge.

The literature supports approximately six high-value bridges for future TSA formalization:

| Proposed bridge | Status | Principal failure mode |
|---|---|---|
| internal causal contribution + viability dependence ⇒ evidence of autonomous organization | synthesis supported by autonomy/viability theory | arbitrary intervention/horizon |
| temporal information persistence + causal integration ⇒ candidate individuality | formal measures exist | non-agent dynamical structures may qualify |
| multi-environment interventions + known decision model ⇒ improved value identifiability | theorem in restricted IRL classes | misspecified planner/reward dynamics |
| objective uncertainty + informative human intervention ⇒ incentive for corrigibility | theorem in off-switch-style games | capability asymmetry or bad evaluator |
| verified invariant + sufficient intervention authority ⇒ physical safety envelope | strong control-theoretic theorem | wrong model/specification or lost authority |
| aligned components + low internal conflict + constrained interaction ⇒ possible aligned composite | evolutionary/control analogy | emergent joint affordances |

Two bridges **do not** currently have good support and should be treated as conjectures:

\[
\text{caregiver dependence}
\Rightarrow
\text{persistent corrigibility after independence},
\]

and

\[
\text{accurate human-value representation}
\Rightarrow
\text{stable motivational adoption}.
\]

Both are central research targets precisely because existing developmental and alignment literatures stop before establishing them.

## Research agenda and missing problems

TSA's P1–P14 decomposition is unusually broad, but embodiment reveals at least four missing dimensions.

First is **boundary governance**: not merely discovering agent boundaries, but deciding when changing boundaries should alter whose interests count. If an AI incorporates tools, users, infrastructure or subordinate agents into a larger functional organization, P2 becomes normative as well as descriptive.

Second is **dependency engineering**. Existing alignment work often treats dependence as a weakness to remove; developmental and evolutionary perspectives suggest deliberately designed mutual dependence might stabilize cooperation. The critical experiment is whether dependence-generated cooperation persists after the dependence weakens, or whether keeping the dependency itself is necessary. This should be investigated rather than assumed.

Third is **alignment-mechanism ecology**. Monitors, evaluators, institutions, auditors and shutdown systems can compete for resources and influence. P12 therefore needs a population-level analogue: not only “is this monitor correct?” but “does an ecology containing this monitoring institution preserve monitoring under selection and strategic attack?”

Fourth is **legitimate revision**. P8 and P10 emphasize accepting correction and preserving alignment, but these can conflict. A system perfectly resistant to value change is incorrigible; a system perfectly receptive to value change has no stable commitments. The missing target is something like

\[
\text{corrigible stability}
=
\text{resistance to illegitimate modification}
+
\text{receptiveness to justified revision}.
\]

No mature mathematical theory currently captures this distinction across changing agents and ontologies.

The most informative experimental program would therefore combine robotics, causal discovery and alignment rather than merely adding “embodied agents” to current benchmarks. Construct artificial ecologies in which the true causal graph, resources, agent boundaries and reward-generating processes are known to the experimenter but hidden from the learner. Allow bodies to merge, split, share components, delegate actions and change morphology. Introduce caregiver dependence during development and remove it later. Vary capability ratios. Permit strategic concealment. Require the alignment system to infer candidate agents, infer uncertain values, preserve correction channels, control reachable unsafe states, and construct successors.

The decisive measurements should not merely be task reward. They should include causal-agent identification accuracy, posterior uncertainty over competing decompositions, reachable-state volume, value-identification equivalence classes, correction-channel preservation, adversarial manipulation rate, succession fidelity, invasion fitness of aligned versus misaligned variants, and time-to-loss of assurance after distribution shift.

The central empirical hypothesis worth testing is therefore not “embodied AI becomes aligned.” It is substantially sharper:

\[
\boxed{
\begin{array}{c}
\text{engineered dependencies}
+\text{developmental interaction}
+\text{causal self/world models}\\
+\text{formal control envelopes}
+\text{uncertainty about values}
+\text{selection-compatible institutions}
\\[3pt]
\stackrel{?}{\Longrightarrow}
\\[3pt]
\text{alignment that remains corrigible under increasing capability.}
\end{array}}
\]

Existing literature establishes pieces of the antecedent and several local implications, but **not the compound implication**. That gap appears to be the scientifically substantive opportunity for TSA.

## Source verification (2026-12-21)

Checked against publisher pages, DOIs, or arXiv records. Corrections applied in this file.

| Source | Verdict |
|---|---|
| Ames et al. 2019, ECC, pp. 3420–3431 | Verified (DOI 10.23919/ECC.2019.8796030; arXiv:1903.11199). CBF condition \(\dot h+\alpha(h)\ge 0\) matches the draft. Bib `ames2019cbf`. |
| Armstrong & Mindermann 2018, NeurIPS | Verified (arXiv:1712.05812). NFL planner/reward decomposition; simplicity prior insufficient. Bib `armstrong2018occam`. |
| Asada et al. 2009, IEEE TAMD 1(1):12–34 | Verified (DOI 10.1109/TAMD.2009.2021702). Eight authors, including Ogino and Yoshida. Bib `asada2009cdr`. |
| Barsalou 2020, *Journal of Cognition* 3(1):31 | Verified (DOI 10.5334/joc.116). “Embodied” too narrow; grounding includes modalities, body, environment. Bib `barsalou2020grounding`. Distinct from `barsalou1999perceptual`. |
| Cao, Cohen & Szpruch 2021, NeurIPS | Verified (arXiv:2106.03498). Entropy-regularized IRL; two discount factors or sufficiently different environments recover reward up to a constant. Bib `cao2021irlidentifiability`. |
| de Blanc 2011 | Verified (arXiv:1105.3821). Already bibbed as `deblanc2011ontological`. |
| Everitt, Filan, Daswani & Hutter 2016, AGI, pp. 1–11 | Verified (DOI 10.1007/978-3-319-41649-6_1; arXiv:1605.03142). New key `everitt2016selfmodpolicy`. Not the same paper as existing `everitt2016selfmodification` (SafeAI; arXiv:1608.04118). |
| Hadfield-Menell et al. 2016 CIRL | Already bibbed as `hadfieldmenell2016`. |
| Hadfield-Menell et al. 2017 off-switch | Already bibbed as `hadfieldmenell2017offswitch`. |
| Hoel, Albantakis & Tononi 2013, PNAS 110(49):19790–19795 | Verified (DOI 10.1073/pnas.1314922110). Bib `hoel2013causalemergence`. |
| Irving, Christiano & Amodei 2018 | Verified (arXiv:1805.00899). Table 2: judge accuracy 59.4% / 48.2%; precommit mean honest win 88.9% / 85.2%. Draft wording corrected. Already bibbed as `irving2018debate`. |
| Jaques et al. 2019, ICML, PMLR 97:3040–3049 | Verified (proceedings.mlr.press/v97/jaques19a.html). Existing `jaques2019` had an ACL anthology DOI/URL; corrected to the ICML record. |
| Keramati & Gutkin 2014, *eLife* 3:e04811 | Verified (DOI 10.7554/eLife.04811). Reward-seeking equivalent to physiological stability; no benevolence claim. Bib `keramati2014homeostatic`. |
| Kim, Garg, Shiragur & Ermon 2021, ICML, PMLR 139:5496–5505 | Verified (proceedings.mlr.press/v139/kim21c.html). Bib `kim2021rewardid`. |
| Krakauer et al. 2020, *Theory in Biosciences* 139:209–223 | Verified (DOI 10.1007/s12064-020-00313-7). Already bibbed as `krakauer2020individuality`. |
| Pazem, Briegel & Fiderer 2026 preprint | Verified (arXiv:2612.27078, submitted 2026-12-16). Action primacy; schooling-fish individual vs collective. Bib `pazem2026actions`. |
| Rosas et al. 2020, causal blankets | Verified (arXiv:2008.12568; IWAI 2020 / Springer CCIS 1326:187–198, DOI 10.1007/978-3-030-64919-7_19). Distinct from `rosas2020emergence` and `rosas2020synergistic`. Bib `rosas2020causalblankets`. |
| Skalse et al. 2022 | Verified (arXiv:2209.13085; NeurIPS 2022). Proceedings abstract title “Reward Gaming”; PDF/arXiv title “Reward Hacking”. Over all stochastic policies, two rewards unhackable only if one is constant. Bib `skalse2022rewardhacking`. |
| Soares et al. 2015 | Already bibbed as `soares2015corrigibility`. |
| NIST AI RMF 1.0 (Tabassi 2023) | Verified (NIST AI 100-1; DOI 10.6028/NIST.AI.100-1). Already bibbed as `nist2023airmf`. |
| West et al. 2015, PNAS 112(33):10112–10119 | Verified (DOI 10.1073/pnas.1421402112). Draft omitted the issue number. Bib `west2015transitions`. |
| Hintze & Adami 2026, *npj Complexity* 3:3 | Verified (DOI 10.1038/s44260-025-00065-9). Always-cooperate AI did not shift the threshold; mimicking agents did. Named in the body, not in the original selected list. Bib `hintze2026publicgoods`. |
| Maturana & Varela 1980; Salge et al. 2014; Alshiekh et al. 2018; Aubin 1991 | Already in the repo bibliography. Used here for unnamed or survey-level claims that match those sources. |
| Morphological computation / soft robotics; attachment longitudinal studies; physical-correction reward learning; temporal-logic LM monitors; interoceptive active inference; Arrow 1951 | Unnamed in the original tokens. Left unnamed. No new bib keys invented. |

## Selected references

Alshiekh, M., Bloem, R., Ehlers, R., Könighofer, B., Niekum, S., & Topcu, U. (2018). Safe reinforcement learning via shielding. *Proceedings of the AAAI Conference on Artificial Intelligence, 32*. `alshiekh2018shield`

Ames, A. D., Coogan, S., Egerstedt, M., Notomista, G., Sreenath, K., & Tabuada, P. (2019). Control barrier functions: Theory and applications. *2019 18th European Control Conference*, 3420–3431. https://doi.org/10.23919/ECC.2019.8796030 `ames2019cbf`

Armstrong, S., & Mindermann, S. (2018). Occam's razor is insufficient to infer the preferences of irrational agents. *Advances in Neural Information Processing Systems, 31*. https://arxiv.org/abs/1712.05812 `armstrong2018occam`

Asada, M., Hosoda, K., Kuniyoshi, Y., Ishiguro, H., Inui, T., Yoshikawa, Y., Ogino, M., & Yoshida, C. (2009). Cognitive developmental robotics: A survey. *IEEE Transactions on Autonomous Mental Development, 1*(1), 12–34. https://doi.org/10.1109/TAMD.2009.2021702 `asada2009cdr`

Aubin, J.-P. (1991). *Viability theory*. Birkhäuser. `aubin1991viability`

Barsalou, L. W. (2020). Challenges and opportunities for grounding cognition. *Journal of Cognition, 3*(1), 31. https://doi.org/10.5334/joc.116 `barsalou2020grounding`

Cao, H., Cohen, S. N., & Szpruch, Ł. (2021). Identifiability in inverse reinforcement learning. *Advances in Neural Information Processing Systems, 34*. https://arxiv.org/abs/2106.03498 `cao2021irlidentifiability`

de Blanc, P. (2011). Ontological crises in artificial agents' value systems. arXiv:1105.3821. `deblanc2011ontological`

Everitt, T., Filan, D., Daswani, M., & Hutter, M. (2016). Self-modification of policy and utility function in rational agents. In *Artificial General Intelligence* (pp. 1–11). Springer. https://doi.org/10.1007/978-3-319-41649-6_1 `everitt2016selfmodpolicy`

Hadfield-Menell, D., Dragan, A., Abbeel, P., & Russell, S. (2016). Cooperative inverse reinforcement learning. *Advances in Neural Information Processing Systems, 29*. `hadfieldmenell2016`

Hadfield-Menell, D., Dragan, A., Abbeel, P., & Russell, S. (2017). The off-switch game. *Proceedings of IJCAI*. `hadfieldmenell2017offswitch`

Hintze, A., & Adami, C. (2026). Promoting cooperation in the public goods game using artificial intelligent agents. *npj Complexity, 3*, 3. https://doi.org/10.1038/s44260-025-00065-9 `hintze2026publicgoods`

Hoel, E. P., Albantakis, L., & Tononi, G. (2013). Quantifying causal emergence shows that macro can beat micro. *Proceedings of the National Academy of Sciences, 110*(49), 19790–19795. https://doi.org/10.1073/pnas.1314922110 `hoel2013causalemergence`

Irving, G., Christiano, P., & Amodei, D. (2018). AI safety via debate. arXiv:1805.00899. `irving2018debate`

Jaques, N., Lazaridou, A., Hughes, E., Gulcehre, C., Ortega, P., Strouse, D., Leibo, J. Z., & de Freitas, N. (2019). Social influence as intrinsic motivation for multi-agent deep reinforcement learning. *Proceedings of ICML, PMLR 97*, 3040–3049. `jaques2019`

Keramati, M., & Gutkin, B. (2014). Homeostatic reinforcement learning for integrating reward collection and physiological stability. *eLife, 3*, e04811. https://doi.org/10.7554/eLife.04811 `keramati2014homeostatic`

Kim, K., Garg, S., Shiragur, K., & Ermon, S. (2021). Reward identification in inverse reinforcement learning. *Proceedings of ICML, PMLR 139*, 5496–5505. `kim2021rewardid`

Krakauer, D. C., Bertschinger, N., Olbrich, E., Flack, J. C., & Ay, N. (2020). The information theory of individuality. *Theory in Biosciences, 139*, 209–223. https://doi.org/10.1007/s12064-020-00313-7 `krakauer2020individuality`

Maturana, H. R., & Varela, F. J. (1980). *Autopoiesis and cognition: The realization of the living*. Reidel. `maturana1980`

Pazem, J., Briegel, H. J., & Fiderer, L. J. (2026). From actions to agents: Constructing canonical percept-action loops from causal models. arXiv:2612.27078. `pazem2026actions`

Rosas, F. E., Mediano, P. A. M., Biehl, M., Chandaria, S., & Polani, D. (2020). Causal blankets: Theory and algorithmic framework. In *Active Inference* (IWAI 2020), CCIS 1326, 187–198. Springer. https://doi.org/10.1007/978-3-030-64919-7_19 `rosas2020causalblankets`

Salge, C., Glackin, C., & Polani, D. Already bibbed as `salge2014empowerment`. The original draft token did not name the paper. Existing bib metadata is mixed; not repaired in this pass.

Skalse, J., Howe, N. H. R., Krasheninnikov, D., & Krueger, D. (2022). Defining and characterizing reward hacking. *Advances in Neural Information Processing Systems, 35*. https://arxiv.org/abs/2209.13085 `skalse2022rewardhacking`

Soares, N., Fallenstein, B., Yudkowsky, E., & Armstrong, S. (2015). Corrigibility. *AAAI Workshop on AI and Ethics*. `soares2015corrigibility`

Tabassi, E. (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. NIST AI 100-1. https://doi.org/10.6028/NIST.AI.100-1 `nist2023airmf`

West, S. A., Fisher, R. M., Gardner, A., & Kiers, E. T. (2015). Major evolutionary transitions in individuality. *Proceedings of the National Academy of Sciences, 112*(33), 10112–10119. https://doi.org/10.1073/pnas.1421402112 `west2015transitions`
