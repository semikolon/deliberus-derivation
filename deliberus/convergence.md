<!-- Copied 2026-12-13 from https://deliberus.com/docs/convergence by scripts/sync_deliberus.py. The site is the source. -->

# Convergence: At the Deepest Level, How Much We Share

**The wager: decomposed deeply enough, honestly enough, our views converge. What still divides us there is small enough to name.**

This is the project's boldest claim, and it rests on a prior and more modest one: that the descent is possible at all, because what blocks it is a cost rather than a mystery ([Opacity Is a Cost, Not a Mystery](vision.md#opacity-is-a-cost-not-a-mystery)). Convergence can lose. Whether the descent is traversable at all is what makes the question askable either way.

**Agreement is welcome here, and it is never the target.** Analytic clarity, and keeping track of what a word means in its context, should help people agree more over time, towards a positive hive mind. But a system scored on agreement would produce it the cheap way, and from inside the score, agreement by reasons and agreement by influence look the same. That some things resist being put in one system does not make permanent ambiguity the aim: we keep apart people who mean different things and people who disagree about the same thing. The founder's words and a worked example: [One challenge, one home](https://deliberus.com/docs/research/one-challenge-one-home) § 2.

The Muslim, the Buddhist, the libertarian, the socialist disagree about policy, definitions, empirical facts, cultural framing. The bet is that if you drill past those middle layers, much of what remains is shared: consciousness matters, suffering is real, shared humanity is foundational. Cross-cultural research points the same way. In a study of 60 societies, and in a machine reading of 256, most of seven cooperative moral rules turned up in most societies, and wherever a rule turned up it was held to be good (Curry et al., 2019; Alfano et al., 2024). Derek Parfit argued that consequentialism, Kantianism, and contractualism are "climbing the same mountain on different sides." And when 500 Americans had their values drawn out in structured interviews, they largely agreed on which of two values was the wiser one in a given situation ([the MGE paper](#empirical-support-the-mge-paper)).

This is also why the thesis matters for **AI alignment**. Current approaches — RLHF, Constitutional AI, inverse reinforcement learning — treat values as inputs to extract or approximate. None provides a persistent, structured place where the *reasoning behind* values is decomposed, debated, and refined. Before anyone can be confident that a model is aligned with human values, somebody has to be able to say what those are, in a form that holds disagreement. If values converge at depth, what emerges when reasoning is made transparent is a better answer than "what most people voted for". The graph itself can never tell you whether a model is aligned: a check against it reaches the reasoning a model states and never its policy. See [research/deliberus-as-alignment-infrastructure.md](https://deliberus.com/docs/research/deliberus-as-alignment-infrastructure) for the full case and [research/alignment-infrastructure-red-team.md](https://deliberus.com/docs/research/alignment-infrastructure-red-team) for its limits.

The same thesis has an economic implication: if most disagreement lives in the middle layers rather than at bedrock, then the space of possible non-zero-sum cooperation is larger than surface politics makes it appear. Decomposition does not force agreement; it identifies which conflicts are genuinely irreducible and which are artifacts of compressed language, missing information, or false polarization. The cooperation synthesis treats convergence as an empirical prediction: lower the cost of mutual understanding, and many apparent zero-sum games should reveal positive-sum structure. See [research/non-zero-sum-economics-and-civilizational-cooperation.md §9](https://deliberus.com/docs/research/non-zero-sum-economics-and-civilizational-cooperation).

**Where the hope comes from, in the founder's own Swedish**: *"Det är iallafall hoppet och min intuition att det är möjligt, till och med när det gäller värderingsfrågor, eftersom jag tror att det mänskliga hjärtat och samvetet är i hög grad samstämmigt om man nystar tillräckligt djupt i var våra ställningstaganden kommer från; att det mesta som skiljer våra värderingar åt är våra världsbilder snarare än våra hjärtan. Visst, det finns psykopater/sociopater osv men det är alltid bara några få procent av befolkningen, som bara överlever / går under radarn i den utsträckningen som jag förstår det. Och beror ofta på trauma snarare än DNA tror jag."* In English: the hope and intuition is that this is possible *even on questions of value*, because the human heart and conscience agree to a high degree once you trace where our positions come from; what differs is mostly our *worldviews*, not our hearts. There are exceptions, a few percent, and he thinks they owe more to trauma than to DNA.

**What the belief in good hearts faces.** People weigh different goods. Goodness is often good to one's own. Moralized attitudes resist settlement. Each of those is a choice or a stance the map can hold and argue. What the record shows most clearly is how badly sides read each other: in the United States, Israel and Palestine, about 2,900 people credited their own group's aggression to love and the other's to hate (Waytz, Young and Ginges 2014). So the narrower form is this: most disagreements, decomposed, show shared care held with different beliefs, weights and circles of concern, and a descent that finds no shared care counts against the wager. ([research/good-hearts-and-permissivism.md](https://deliberus.com/docs/research/good-hearts-and-permissivism))

---

## Why We Haven't Seen This Yet

We know of no tool that has decomposed human reasoning at this depth across worldviews. The argumentation platforms stopped near the surface — pro/con trees, binary votes, 500-character claims. The ["acid"](depth.md) (Dennett's Universal Acid — reason dissolving assumptions regardless of topic) has never been applied systematically to the middle layers where the confusion lives.

Deliberus is designed to reach the depth where convergence would become visible, or fail to. The technology didn't exist before. A language model can now carry the work of structuring, which people had to do by hand. Every link can be asked the same few questions (is the premise acceptable, does it bear here, what could defeat it?), and each answer is a claim that can be questioned in turn. And the Socratic ["No Copout Axioms"](depth.md) function keeps inviting one step further. The [March 2026 convergence moment](vision.md) — five papers on AI-augmented deliberation in a single month — shows the field arriving at this space.

**Why decomposition must be self-similar.** Testing the thesis requires drilling through layers, so even what the machine itself writes has to be open to being taken apart — each opening peeling away one more layer of the "middle" where confusion lives. (See [research/self-similar-decomposition-and-claim-ontology.md](https://deliberus.com/docs/research/self-similar-decomposition-and-claim-ontology))

---

## Empirical Support: The MGE Paper

The Moral Graph Elicitation paper (Klingefjord, Lowe & Edelman, Meaning Alignment Institute, 2024; [arXiv:2404.10636](https://arxiv.org/abs/2404.10636)) is the closest anyone has come to trying the wager's own mechanism. Their method: an LLM interviews participants about their values in specific contexts, then maps directional edges — "in this context, value A is wiser than value B." The sample was 500 Americans.

The key finding:

> "Moral graph edges represent broad agreement amongst participants that one value is wiser than another for a particular context, and **participants overwhelmingly converge on the directionality of these transitions.**"

This supports the core hypothesis: convergence was not imposed, it emerged from structured elicitation. No one told the participants what the right directions were. Two limits belong beside it. It is one country. And it shows agreement on an *order*, which of two values is the wiser here, and that may come easier than agreement on a verdict.

---

## What Would Disprove This

The convergence thesis is falsifiable, and stating how is part of stating it honestly. If Deliberus reaches the depth at which decomposition becomes stable, and what we find there is not shared bedrock but irreducible structural parallax, that is a genuine discovery too — and the system will have *made it visible*. "We share more than divides us" and "we share less than we hoped" are both real answers, and the graph has to be able to report either one without collapsing into the other. Deliberus is not an argument for the convergence thesis. It is infrastructure for settling the question one layer at a time, in public.

The Apr 2026 version of the claim is that structured decomposition can *tell the difference* between genuine convergence and semantic confusion — which is the claim worth making now. The bedrock itself is what the system is for.

**The accounting is what makes it a wager.** A falsifiability attack worth stating at full strength: *a wager whose accounting treats every ceiling as unfinished decomposition cannot lose, so it is not a wager.* Fogelin's 1985 thesis ("deep disagreements cannot be resolved through the use of argument, for they undercut the conditions essential to arguing") and Chang's parity are principled *ceilings* on convergence, not pending work. A horizon is where shared mapping currently ends, and it moves as the corpus grows ([research/parity-and-the-zone-interior.md](https://deliberus.com/docs/research/parity-and-the-zone-interior)). If the horizon map scores every ceiling as "decompose further," the convergence claim becomes unfalsifiable by construction. An independent synthesis names the same risk in Lakatosian terms: the wager has survived by reformulation, and that series needs a ledger. The honest response is a correction to the accounting, not a defense: **clashes of hinge beliefs and parity count AGAINST convergence, not toward "work remaining", and so does permissivism where evidence cannot settle the matter.** (Where both sides grant that the evidence permits either answer, they agree on the map and differ only in the pick, and that does not count against it; [research/good-hearts-and-permissivism.md](https://deliberus.com/docs/research/good-hearts-and-permissivism) § 2.) A horizon map that can score the wager as *losing* is a more credible instrument than one that cannot, and this is what lets legibility stay the guaranteed floor while convergence stays a real, failable bet. Full treatment: [research/red-team-synthesis-2026-07.md](https://deliberus.com/docs/research/red-team-synthesis-2026-07), [research/philosophical-foundations-stress-test.md](https://deliberus.com/docs/research/philosophical-foundations-stress-test).

**Convergence can also be manufactured, in two ways.** One is paraphrase that flattens what people said. The other is *what gets ingested*: an absent premise accumulates no attacks, so a lopsided choice of sources produces agreement in the graph that looks like discovered common ground. The honest accounting therefore needs a measure of balance in what was taken in, beside the watch on paraphrase: [research/the-residual-error-taxonomy.md](https://deliberus.com/docs/research/the-residual-error-taxonomy), class 2.

**The wager has a draft signpost.** The sign to watch is classified horizons on the live graph, split into those that count against convergence and those that dissolve into shared or empirical ground, read through the dated horizon endpoint. The reading today: two classified horizons from July, one each way, and none yet readable from the live graph. Its trigger is deliberately left unset until the instrument can read anything, since a number set now is one nothing will meet for months. [research/signposts-for-the-whole-project.md](https://deliberus.com/docs/research/signposts-for-the-whole-project) § 3a, § 4.

**A mirror rule, proposed and not decided.** The *Tractatus* has its own convergence thesis: every picture shares one logical form, guaranteed and empty, since *"Tautology is that which is shared by all propositions, which have nothing in common with one another"* (5.143). So a shared bottom should count towards convergence only when it rules out a position someone actually holds; otherwise the descent has reached the substanceless centre, which is not a finding. [research/the-tractatus-and-deliberus.md](https://deliberus.com/docs/research/the-tractatus-and-deliberus) § 6.

**A horizon is dated.** What kind of ground a branch ends on is read from the claims as they stand, every time somebody asks, and each reading carries its date. Nobody sets it. An arrangement nobody has tested reads *unexamined* and not as a horizon. So an empirical question that looked settled in 2015 can open again in 2030, and the next reading will say so. Two things it cannot see. One is the consideration nobody has brought. The other is a premise that has quietly aged: *nobody is arguing with this; it has aged out of its evidence base.* A claim can be marked as out of date with the reason stated, but somebody has to notice. *Still open, the founder's question:* a reading is only ever a guess about a provisional stop, so how much weight should any page give it? ([research/what-belongs-in-the-ontology.md](https://deliberus.com/docs/research/what-belongs-in-the-ontology) § 6c, [research/fractal-scales-and-temporal-frame.md](https://deliberus.com/docs/research/fractal-scales-and-temporal-frame))

**The same question, asked of forecasting.** Scott Alexander's "Does Forecasting Have Room At The Top?" measures prediction's irreducible remainder — aleatoric versus epistemic uncertainty — by triangulating the ceiling with independent anchors rather than asserting it. That is the convergence wager rotated ninety degrees: the horizon map does for disagreement what his anchors do for prediction, and typed horizons answer a question Brier scores cannot (*what kind* of wall was hit, not merely that one was). Whether to adopt "the horizon map measures the aleatoric fraction of disagreement" as public framing is an open founder fork — the frame is instantly legible to this audience, but risks miscasting determinate normative horizons as chance. Full read: [research/forecasting-room-at-the-top-and-deliberus.md](https://deliberus.com/docs/research/forecasting-room-at-the-top-and-deliberus).

**The kinds of horizon were ought-shaped, and one had to be added.** The first four (fittingness, structural, axiom choice, permissive zone) were induced entirely from value debates (death penalty, minimum wage, assisted dying, white lies). Descending by hand from a deep *is*-claim broke them: "physical pain is bad" wears ought-grammar but is largely a claim about consciousness, and it bottoms out on the hard problem (is felt valence ontologically fundamental or reducible), which is none of the four. So a kind was added for an open question about what there is, one we lack the explanation for, held with its competing readings. The lesson is general: a list of kinds induced from a handful of debates is too coarse for the space of real descents, so it must always be able to say *none of these fits*. The companion descent (the white lie) cut the other way and *shrank* an everyday value clash to a small leaf where two goods are on a par, one point for the wager on everyday material. Full treatment: [research/deep-descent-experiment.md](https://deliberus.com/docs/research/deep-descent-experiment).

**No horizon is a dead end.** Every kind opens onto something the map keeps articulating. A question of *fittingness* opens onto the situation: which factors dominate in which circumstances. A *permissive zone*, where several answers are all reasonable, opens onto how real people actually chose, "which reasons and values weigh more for whom," gathered as a library for the next person who faces a similar choice. Certifying the zone honestly is the floor; that library is the product. Full treatment: [research/parity-and-the-zone-interior.md](https://deliberus.com/docs/research/parity-and-the-zone-interior). And every such reading is doubly provisional, relative to the moves tried AND to the considerations contributed so far, because the mapping never finishes — so the share of disagreement that ends in horizons is honestly read as a **trend over time**, not a final state.

**The wager has a precondition, and it is a disposition rather than a mechanism.** Everything above concerns what the graph finds at depth. A separate question is who descends, and the psychology literature answers it unfavorably: in Kahan's studies, people who scored higher on reasoning were **more** polarized on contested questions, not less, because comprehension capacity can serve motivated reasoning rather than correct it. (Other studies found the same; one large replication, Persson et al. 2021, did not.) Deliberus is comprehension capacity, industrialized. The disposition that went the other way was curiosity, and it showed in what people chose to read: science-curious partisans preferred the article that contradicted them, by 20 to 44 percentage points. (That is a measure of reading, not yet of changed minds.) So convergence is not merely a bet about bedrock; it is a bet about bedrock *conditional on curious readers*, and handed to motivated ones the same machinery produces better weapons. This does not weaken the falsifiability accounting above, it adds a variable the accounting does not currently isolate: a horizon map built from incurious use would report ceilings that are really refusals. The picture is less fatalistic than it first reads, because the disposition is partly manufacturable — the curiosity research reports that trait curiosity largely reduces to appraising one's own ability to understand as high, which is exactly the quantity infrastructure can raise. So the precondition describes a loop rather than an external dependency: lowering the cost of understanding partly generates the willingness to pay it. What it does not do is change anyone's motive, so the honest version keeps both halves. Full treatment: [research/curiosity-as-growth-fuel.md](https://deliberus.com/docs/research/curiosity-as-growth-fuel).

---

## Parfit's Triple Theory

Derek Parfit's *On What Matters* (2011) argues that the major ethical traditions are "climbing the same mountain from different sides": when properly developed, consequentialist, Kantian, and contractualist reasoning converge on a shared "Triple Theory." This is not settled philosophy, but it is the right kind of signal for Deliberus: apparently incompatible ethical frames may share deeper structure once their compressed slogans are decomposed. See [research/trust-economics-and-false-polarization.md §9](https://deliberus.com/docs/research/trust-economics-and-false-polarization).

---

## The Lean Analogy at Its Deepest

In Lean, the axioms (type theory) are trusted, shared, and universal. Every proof in Mathlib verifies against the same foundations. Trust comes from the kernel's simplicity — ~5,000 lines of C++.

Deliberus borrows that shape, with one difference that matters:

| Lean | Deliberus |
|------|-----------|
| Axioms: type theory, shared by everyone | The values people turn out to share at depth. That is the wager, and it has to be found, not assumed |
| Kernel: small, auditable, certifies that a proof is right | Small checks in code that look at the *form* of an inference. Whether it holds is argued |
| Anyone can verify a proof against the axioms | Anyone, person or machine, can look up what a claim rests on, and where it is contested |
| Trust: the kernel's simplicity | Trust: every claim and every inference is open to attack |

So the part that checks form works whichever values people turn out to hold. Only the first row rides on the wager.

For AI alignment this means something definite and limited. The map is not a list of what some group decided. It is a place where people can work out what alignment is *to*, and a record a monitor can consult. It is never a way to know whether a model is aligned: a check against the record reaches a model's stated reasoning and never its policy. ([research/alignment-infrastructure-red-team.md](https://deliberus.com/docs/research/alignment-infrastructure-red-team))

---

## Tao's Verification Thesis

Terence Tao's "Mathematical Methods and Human Thought in the Age of AI" ([arXiv:2603.26524](https://arxiv.org/abs/2603.26524), March 29, 2026) validates this architecture from mathematics:

> "AI tools should not be viewed purely through the technical lens, but through the macroscopic humanitarian lens of how our society, our shared body of knowledge and understanding, and our species benefits as a whole."

His core argument: ideas are cheap (AI generates thousands), verification is the bottleneck, formal infrastructure (Lean) provides structural guarantees, but meaning and value remain irreducibly human. Replace "mathematical theorems" with "claims about the world" and "Lean" with "Deliberus" — the analogy is close, with the difference just named.

Tao also warns about **AI collapse**: AI trained on recursively generated AI outputs degrades over iterations. "Without a sufficient amount of genuine content, AI becomes ungrounded from reality." A map of arguments where every sentence says who it came from is one defence: what a person wrote stays marked as theirs, and what a machine wrote as the machine's.

---

## Constitutional AI as Snapshot, Deliberus as Camera

Constitutional AI aligns models with explicitly stated normative principles. But recent research reveals fundamental limits: constitutions embed cultural assumptions ([Pourdavood, March 2026](https://arxiv.org/html/2603.28123v1)) and compliance is inconsistent ([MATS 9.0, March 2026](https://www.alignmentforum.org/posts/Tk4SF8qFdMrzGJGGw/)).

A constitution is a **snapshot** — a fixed list of principles at a moment in time. Deliberus is the **camera** — the deliberative *process* that generates, tests, decomposes, and evolves those principles through structured argumentation. "Constitutional convention infrastructure" for AI values.

---

## Philosophical Grounding: Peirce and Rorty

The convergence thesis is Peircean at its core: truth as the limit of inquiry, where all inquirers converge given sufficient evidence and decomposition. The Peircean hope is that when two people disagree on a probability, the disagreement is about something specific and decomposable — different evidence, different weighting, different priors, different frameworks. Later work keeps the method and challenges the uniqueness. Rational permissivism, a permissible band of risk attitudes, and an 80-hour expert collaboration whose medians barely moved all say that identical evidence can leave rational people apart. That counts against the wager only where evidence cannot settle the question. Starting beliefs wash out where evidence keeps arriving, and in Deliberus a claim's prior is the same for every reader ([research/good-hearts-and-permissivism.md](https://deliberus.com/docs/research/good-hearts-and-permissivism)). The September 2026 evidence research sharpens where agreement *is* reachable: on **what the evidence says** — how strongly a finding favours one answer over another, which does not depend on anyone's starting beliefs — people can converge exactly; where they part is in starting beliefs, standards of proof and values, and each of those can be named and argued as a claim of its own ([research/what-counts-as-evidence.md § 7](https://deliberus.com/docs/research/what-counts-as-evidence)). Rorty's complementary contribution is irony — the recognition that the analytical framework itself (the kinds of claim, the way strength is computed) is contingent, not a discovery about the fabric of reality. The irony keeps you from dogmatism; the convergence keeps you building. The system is designed so that convergence is testable, not presupposed — if decomposition at depth finds irreducible parallax rather than shared bedrock, that discovery is itself valuable and the graph will have made it visible. (Full treatment: [research/truth-graph-evidence-system.md §Philosophical Grounding](https://deliberus.com/docs/research/truth-graph-evidence-system))

**Where starting beliefs wash out, and where they do not (a proposal).** Mathematics promises that people who start from different beliefs converge as shared evidence grows, but only in the limit. A claim can be recomputed under every reasonable set of starting beliefs: if its conclusion holds under all of them it is robust, and if it flips it is prior-dependent. The share of well-examined claims that stay prior-dependent measures how far starting beliefs have actually washed out, and a region that stays prior-dependent however much evidence arrives is a permissive horizon, counted against the wager rather than hidden: [research/starting-values-and-the-problem-of-the-prior.md](https://deliberus.com/docs/research/starting-values-and-the-problem-of-the-prior) § 6.6.

**The wager's mechanism has theorems.** Starting beliefs wash out, and honest exchange ends in agreement, under two conditions Deliberus builds: from de Finetti and Savage to Blackwell and Dubins (1962), people who read the evidence alike converge as it accumulates whatever their priors; Aumann (1976) and Geanakoplos and Polemarchakis (1982) show that people with a common prior who exchange their conclusions cannot disagree forever. The graph supplies the common prior (a claim's prior from its reference class, the same for every reader) and argues the reading of each piece of evidence in the open, so a lasting disagreement shows where it lives; rational people can still part on the same data when they read its bearing differently (Jern, Chang and Kemp 2014). And permissivism counts against the wager only where evidence cannot settle it: a band both sides grant is agreement on the map and a difference in the pick. [research/good-hearts-and-permissivism.md](https://deliberus.com/docs/research/good-hearts-and-permissivism) § 2, § 9.

---

## The Landing Page Closing

All of this is what the final sentence on deliberus.com gestures at:

> *So we can finally think together about what matters most — and find, at the deepest level, how much we share.*

## What Stops the Descent

The wager says decomposition keeps going until what remains is small and nameable. A separate question is how far it *can* go at all — and the answer turns out to be further than the goods-lists suggest, then stopped by something specific.

Value decomposes continuously: from value words, through the empirically derived goods lists this doc already cites, through affective primitives, down to a **finite set of physically regulated bodily variables**, and then to a single generative principle — self-maintenance, of which the free-energy formulations are the formal version. No level in that descent is where a different kind of stuff enters.

What stops it is not running out of ingredients. It is **two floors of different kinds**. The *phenomenal* floor asks why any of this is felt at all — the deep-descent experiment already stood on it. The *normative* floor is reached with the ingredient list complete: "X is regulated" does not entail "X ought to be." They are independent, and neither dissolves the other.

Which is what makes hedonic monism structurally interesting rather than merely bold: it is exactly the claim that **the two floors are one floor**. That claim is already a live, challengeable node in the graph.

Full treatment, including two vocabulary repairs the corpus owed — *"no common scale"* and *"local and contextual"* both replaced with checkable formulations — and a falsifier sharper than the gallery's: [research/decomposing-value.md](https://deliberus.com/docs/research/decomposing-value).

---

## As Alignment Target

The convergence thesis is closest to Yudkowsky's Coherent Extrapolated Volition (CEV) — "what humanity would want if we knew more, thought faster, were more the people we wished we were" — but with a concrete mechanism rather than a thought experiment. Taking arguments apart and asking critical questions of every link is meant to *approximate* the CEV process in practice. The alignment target doesn't need to be metaphysically objective; it needs to be humanly shared. See [research/deliberus-as-alignment-infrastructure.md §1.3](https://deliberus.com/docs/research/deliberus-as-alignment-infrastructure).

**The convergence thesis as "Hail Mary"**: Simon's scientific-method frame ("The Scientific Method in Two Steps," learningmechanics.pub, Apr 2026) celebrates bold testable hypotheses even when disproven. The convergence thesis is the project's boldest Hail Mary and should be stated with explicit falsification conditions: in topic domain X, decompose claims from worldview groups A and B to depth N; measure whether the deepest shared premises converge or diverge. Without such conditions, the thesis remains "beautiful and useful" philosophy (Simon's Step A) rather than science (Steps A + B). See [research/scientific-method-two-steps-and-deliberus.md](https://deliberus.com/docs/research/scientific-method-two-steps-and-deliberus).

**The wager, transformed: typed horizons**: A six-agent research fan-out testing the thesis found it survives in a sharpened shape — decomposition converts vague weighting-disagreements into *typed, narrow, maximally legible horizons* (fittingness claims, structural questions, axiom choices under proven impossibility, risk-function choices within a permissible band), which remain arguable in a different register and empirically account for a minority of real-world disagreement. Legibility is the guaranteed floor; convergence is the falsifiable wager built on it. Population ethics is the existence proof of the endgame: full decomposition into formally mapped axioms plus an impossibility theorem — bedrock-shaped, but maximally legible. **First data**: the live horizon map's first two classified horizons split 1–1 — one genuine fittingness horizon (retribution), one value-dressed claim that dissolved into a checkable empirical question (assisted-dying consequences) — with the propose-only classifier discriminating correctly in both directions on blind reads. Two points are an existence proof of honest scoring, not a verdict. See [research/dogfood-run-2-orthogonal-experiments.md](https://deliberus.com/docs/research/dogfood-run-2-orthogonal-experiments). Full synthesis: [research/convergence-wager-typed-residues-synthesis.md](https://deliberus.com/docs/research/convergence-wager-typed-residues-synthesis); the weighting analysis: [research/value-weighting-decomposition.md](https://deliberus.com/docs/research/value-weighting-decomposition); the empirical record: [research/empirical-deliberation-convergence-evidence.md](https://deliberus.com/docs/research/empirical-deliberation-convergence-evidence); the metaethics survey: [research/moral-convergence-metaethics-and-psychology.md](https://deliberus.com/docs/research/moral-convergence-metaethics-and-psychology); the standing attacks: [research/convergence-wager-red-team.md](https://deliberus.com/docs/research/convergence-wager-red-team).

**Horizon, crux, double-crux — and the hinge score** (from the first horizon experiment): three things the vocabulary must keep apart. A *horizon* is where one branch bottoms out; a *crux* is a claim whose flip would flip a conclusion; a *double-crux* is a crux both sides acknowledge as their hinge — a social achievement the graph can invite but never decide. Crux-hood turns out to be computable: the hinge score (`/claims/{id}/hinge`) takes each claim beneath a conclusion, holds it fully granted and then fully denied, and measures how far the conclusion's strength swings — so "which pebble does this debate actually stand on?" gets a ranked, empirical answer. A typed horizon with a high hinge is a load-bearing pebble. First experiment and live readings: [research/dogfood-run-1-friction-log.md §I2/§I4](https://deliberus.com/docs/research/dogfood-run-1-friction-log).

**What a horizon is, and what the map is for**: a horizon is a *fallible fixed point*, not proven exhaustion. Proving that no further decomposition exists is impossible in principle (it would mean proving nobody will ever have a creative idea, Deutsch's point), so a horizon marks where a branch stopped splitting *under the moves tried so far, applied seriously*, and any new move can open it again. The map earns its keep even for horizons that never resolve, four ways. (1) The compression is the product: two book-length hostile texts becoming one precisely stated claim transforms the disagreement socially even if the leaf never moves; everything above it becomes common ground or homework. (2) Decomposition is only one resolution operator: the typed leaf is where reframing, analogy transfer to already-settled horizons, scope-narrowing, and the handoff from analysis to attunement get their exact coordinates. (3) The map is the wager's scoreboard: without it, "values are irreconcilable" and "it's all confusion" both remain vibes. (4) A well-stated open problem is one of the most productive artifacts a knowledge community can own (Hilbert's 23 problems organized a century of mathematics); the horizon map is that list for normative disagreement. The population-ethics theorem, read this way, is not a wall the acid hit but *what completed decomposition looks like*: the one debate humanity has decomposed all the way down yielded not an answer but a proven map of the trade-space, a finite menu of exits each with a demonstrated price, and the theorem itself stays criticizable through its premises (transitivity, completeness, person-affecting restrictions are all live exit routes in the literature). Design implication, held lightly: a horizon could carry a record of the moves already tried, so that the next person knows where to push.

**Full technical exploration**: [research/ai-safety-and-tao-augmentation-research.md](https://deliberus.com/docs/research/ai-safety-and-tao-augmentation-research) — MGE, Constitutional AI limits, debate-based alignment, DCI paper, 80,000 Hours gap, Tao's full thesis. [research/deliberus-as-alignment-infrastructure.md](https://deliberus.com/docs/research/deliberus-as-alignment-infrastructure) — the deep case for Deliberus as alignment infrastructure. [research/non-zero-sum-economics-and-civilizational-cooperation.md](https://deliberus.com/docs/research/non-zero-sum-economics-and-civilizational-cooperation) — the economic and game-theoretic case for convergence as cooperation discovery.

**The priors behind the conviction**: a cross-domain sweep found the strands where independent starting points converge — measured value-structure universality, cooperative-morality universals, autopoietic valence, reverse mathematics, universality classes — jointly predicting the *sharpened* wager (shared structure, contested weights) rather than the naive one: [research/fractal-priors-for-convergence.md](https://deliberus.com/docs/research/fractal-priors-for-convergence).

**See also**: [Depth](depth.md) · [Bridging](bridging.md) · [Worldview Lenses](worldview-lenses.md) · [Civilizational Vision](civilizational-vision.md) · [Analysis ↔ Attunement](analysis-and-attunement.md) · [Lean Analogies](https://deliberus.com/docs/research/lean-deliberus-analogies)

## The population is the horizon map

A **horizon** is where shared mapping currently ends, moving as the corpus grows. Another person's
frame is exactly that — which makes the horizon map and the user population **two views of one
object** rather than a metaphor: the first counts horizons in the graph, the second is where the
graph's remaining horizons live.

Three things qualify it. **Co-presence is not engagement**: when two opposed texts were first put in one
graph, the machine weighed 402 pairs of claims and found none close enough to link, and the crux was
unwritten on both sides. So engaging frames is the work rather than a consequence of having them present. **At scale it has
failed once already** — a month of exposure to opposing *conclusions* increased polarization — and
self-selects on one disposition, a thousand users from one reading community are one frame sampled a
thousand times, which makes frame diversity something to **select for rather than await**. Full
reading: [research/what-human-judgment-is-for.md](https://deliberus.com/docs/research/what-human-judgment-is-for) § And the
population is the horizon map.

## A principle agreed in words is tested at its cases

A question about the wager's form, not a settled position. Two patterns are both on
record. A small body that must decide, shares a tradition and can settle for narrow reasons often
agrees on a case without agreeing on a theory (Sunstein's third kind of incompletely theorized
agreement; Toulmin's account of a commission he served on). A large public agrees on a principle
stated in the abstract and splits when it is applied: in a 1960 survey of voters in two American
cities, between 94.7 and 98.0 percent endorsed each abstract democratic principle, and none of ten
applied statements reached 90 (Prothro and Grigg).

Two cautions follow for how the wager is counted, and one opening.

- **Say at which level an agreement was found: on words, on a case, or on reasons.** Agreement on an
  abstraction is agreement on words until it has held at a case. It can still be worth a great deal:
  the drafters of the Universal Declaration could agree on the rights *"provided no one asks us why"*,
  as [research/moral-convergence-metaethics-and-psychology.md](https://deliberus.com/docs/research/moral-convergence-metaethics-and-psychology)
  reports Maritain. The corpus has its
  own instance: mapping two opposed legal texts on Israel and Palestine, the authors agreed on nearly
  every value in play and disagreed on which legal framework governs
  ([research/dogfood-run-6-israel-palestine-cross-domain.md](https://deliberus.com/docs/research/dogfood-run-6-israel-palestine-cross-domain)).
- **Agreement on a case inside one tradition says little across traditions.** Critics of reasoning
  from cases in bioethics make this point (Arras 1991).
- **Orderings may converge where verdicts do not.** In 42 countries, three dilemmas were ranked in
  the same order of acceptability, while the level of acceptance varied by country (Awad et al. 2020,
  abstract). Asking *which of these two is worse* is a different question from asking *is this
  acceptable*, and it is untested here.

Where people part, on this reading, is the sentence that ties a case to a principle: whether the case
is covered, and what else weighs there. Sources, how far each was read, and the reasoning:
[research/what-a-rule-rests-on.md](https://deliberus.com/docs/research/what-a-rule-rests-on) § 13.

**And with whom.** The founder, on a paraphrase of the wager that had people
*dig deep enough* to find shared ground: *"Not just 'dig deep enough' but also engage with each other
deeply, ofc. If I just sit in my room and 'dig deep enough' I might find new insights through
self-reflection but what's really fruitful is engaging with people of vastly different perspectives,
because it's cross-pollinating, cross-referencing, cross-illuminating, you know?"* The descent on
this page is made with people who stand elsewhere. So an agreement the map records has a second
coordinate beside its level: between whom, and how differently placed
([research/what-a-rule-rests-on.md](https://deliberus.com/docs/research/what-a-rule-rests-on) § 14.5).
