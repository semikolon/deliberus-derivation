<!-- Copied 2026-12-12 from https://deliberus.com/docs/worldview-lenses by scripts/sync_deliberus.py. The site is the source. -->

# The Worldview Filter: Seeing Through Different Lenses

A libertarian and a Scandinavian social democrat argue about freedom. They both say they value it. They both mean it. Two hours later they still disagree.

In the libertarian's lens, "freedom" is freedom *from state coercion*. Every premise weighted accordingly. In the social democrat's lens, "freedom" is freedom *from material deprivation*. Every premise weighted accordingly. Say they agree on 80% of the structure underneath, and part on one definition.

Two hours is the price they paid to not find that out. A lens is a way of lowering that price: standing inside a frame that is not yours is the cheapest route to the premise where the disagreement actually lives ([Opacity Is a Cost, Not a Mystery](vision.md#opacity-is-a-cost-not-a-mystery)).

That moment of recognition — "oh, we were using the same word differently — THAT'S why we disagree" — is among the most powerful experiences the platform has to offer. Once it is located, the disagreement is often smaller than it felt. Not always. *Freedom* is a word both of them want, and when two people want the same word, showing them two meanings does not settle who gets it. But then at least both can see what they are still arguing about.

Wear different worldview lenses and the ENTIRE deliberation graph reshapes. The same claims, the same evidence, the same logical structure — but different things become salient, different conclusions follow, different premises feel foundational. This is meant as a way of using the whole map, not as a feature on the side, and it has been part of the vision since before 2011. *It is not built yet.* What follows is the design, and what has been decided about it.

Twenty argumentation platforms have lived and died since 2007. Their heaviest cost was that people had to do the decomposing themselves, and a language model can now carry that cost. But none of them let you *inhabit* either, and a tool that only takes things apart gives few people a reason to come back. The worldview filter is the emotional and motivational hook, the [attunement pole](analysis-and-attunement.md) made concrete.

---

## What a Lens Is

**A worldview lens is one person's declared setting of the choices that evidence cannot settle.** Which kind of case does this belong to? In what sense is the word meant? What weighs more? What needs explaining, and what just happens? Which mistake would cost more?

**The map, and the strength of every claim on it, is the same for every reader.** A lens is a supposition over it, never a second map. The view recomputes what follows under your setting, or under somebody else's. Put two lenses side by side and you see the few choices on which two people part, and each of those choices is a claim that can be argued.

*What is not decided:* whether a lens may also be worked out from what somebody has agreed with, or only from what they have stated. ([research/good-hearts-and-permissivism.md](https://deliberus.com/docs/research/good-hearts-and-permissivism) § 6, [research/what-if-and-lenses.md](https://deliberus.com/docs/research/what-if-and-lenses))

---

## What Changes When You Put On Different Lenses

*The metaphor in its sharpened form: a tint and a refraction you have never looked through, with the software as the lens that bends the light ([civilizational-vision.md § Love Through Understanding](civilizational-vision.md)).*

When you "put on Republican glasses" or "red-pilled glasses" or "Buddhist glasses," the FACTS in the graph don't change. What changes:

- **Which claims feel important** — a libertarian's eye goes to individual liberty premises; a socialist's eye goes to collective welfare premises. The same graph, different salience.
- **Which evidence feels decisive** — an empiricist trusts the meta-analysis; a traditionalist trusts lived experience and historical precedent. Same evidence nodes, different weights.
- **Which definitions operate** — "freedom" means absence of state coercion through one lens, absence of material deprivation through another. The graph's [contested concepts](https://deliberus.com/docs/research/semantic-disambiguation-and-concept-tracking) become visible as the exact points where lenses diverge.
- **Which conclusions follow** — the same premises, weighed differently, produce different conclusions. The worldview filter makes this visible: "given what YOU take for granted, THIS follows. Given what THEY take for granted, THAT follows." And a weight is seldom the last word. Taken apart, "liberty outweighs safety" turns out to hold beliefs about facts, a stance to risk, and a choice of whom to count ([research/value-weighting-decomposition.md](https://deliberus.com/docs/research/value-weighting-decomposition)).

**A missing dimension: time.** All four of those shifts are equally true of *temporal* frames, which the filter does not yet have. Read an energy-policy claim in fossil time (1750→, complicity) and different premises become salient than in ideological time (1980→, exhausted neoliberalism) or in the compressed decision cycle of the AI race. The claim does not move; its significance does. Rowson's taxonomy of converging timescales is a ready-made candidate vocabulary, and MacIntyre's prior question — *"of what story do I find myself a part?"* — is why it matters: a graph that cannot represent the story a claim belongs to will under-serve the "what should I do" question it most wants to serve. Full analysis, including premises that go stale and horizons that go out of date: [research/fractal-scales-and-temporal-frame.md](https://deliberus.com/docs/research/fractal-scales-and-temporal-frame).

The moment a user sees this — "oh, we agree on 80% of the structure and diverge on one definitional premise" — is among the most powerful the platform offers. The disagreement becomes *precise*. And precise disagreement is the beginning of genuine understanding.

---

## Three Things the Worldview Filter Enables

### 1. Attunement at Scale

Experiencing how the world looks from inside a different worldview. Not reading ABOUT a worldview — *seeing through it*. The same graph, the same topic, but the emphasis, the salience, the flow of reasoning shifts. This is cognitive perspective-taking as a UX primitive.

### 2. Self-Assessment

Discovering what you've missed in your own worldview. When you see the graph through someone else's lens and notice an entire branch of reasoning you never considered — that's the system working. The discomfort of "how did I miss this?" is productive discomfort.

### 3. The "Rose-Tinted Glasses" UX

Lets you love people who think differently by understanding WHY they think differently. From inside their worldview, their conclusions make sense. The recognition — "your reasoning has integrity, even though I arrive at a different conclusion" — is the foundation of genuine tolerance. Not "I tolerate your ignorance" but "I see the coherence of your worldview and I must engage with it honestly." (See [civilizational-vision.md §Love Through Understanding](civilizational-vision.md))

---

## How Does the System Know Your Lens?

Two proposals live alongside each other, answering the same question from opposite directions. Both are on the table; neither has won.

### Edvin's Ethical Filter

One of the earliest and most underrated design ideas in the project. In a January 2011 conversation, Edvin proposed: skip ethical -isms entirely. Don't ask users "are you a utilitarian or a deontologist?" — most people don't know, and the labels are misleading. Instead:

- Present users with **canonical ethical dilemmas** (trolley problems, contested policy cases, etc.)
- Compute a **"percentage similarity" profile** from their intuitions
- That profile becomes their **personal filter** on how arguments are weighted

The attraction is that it asks how you decide and not what you call yourself. It has a weakness of its own: answers to such dilemmas shift with the order they are asked in, for professional philosophers as much as for anyone else, so a profile built on them would shift too ([research/what-counts-as-evidence/testimony-experience-and-normative-evidence.md](https://deliberus.com/docs/research/what-counts-as-evidence/testimony-experience-and-normative-evidence)). A **felicific calculus overlay** (Bentham-style utility calculation) was also discussed for actual decision support — acknowledging "it's more complicated than that." (See [research/chat-logs-analysis.md §4](https://deliberus.com/docs/research/chat-logs-analysis))

### Bottom-Up Emergence (from spec session)

A natural objection: what SPECIFICALLY changes when you switch lenses? What are the "dials" — value weights, evidential priors, axioms, risk tolerance, time horizon, moral foundations (Haidt's six — care/harm, fairness/cheating, loyalty/betrayal, authority/subversion, sanctity/degradation, liberty/oppression)?

**Fredrik's response** (verbatim, from spec session): "I feel like maybe this is putting the cart before the horse, trying to top down a problem that's supposed to maybe come to us in a more bottom-up way... I'm undecided. I want to conceptually explore this but I'm genuinely unsure how to grasp what the true indivisible units are here."

**The resolution**: don't define worldview dials in advance — that imposes a taxonomy that is itself a worldview (the [neutrality illusion](https://deliberus.com/docs/research/zizek-schmachtenberger-connections)). Instead, build the graph, let people evaluate claims, and let the worldview groupings EMERGE from patterns of agreement and disagreement. Polis's PCA approach — but applied to an argument graph with typed claims, not just opinion statements.

This is the [analysis ↔ attunement dialectic](analysis-and-attunement.md) made concrete: the analytical infrastructure (claims, their reasons, the questions asked of them) generates the data from which attunement patterns could emerge.

**One dial has since become concrete: where a claim starts.** Before anyone has examined a claim, it starts from a prior, read from the kind of claim it is, and that prior is the same for every reader. Somebody who thinks it is wrong can say so in a claim about that kind, and a lens can hold such claims in supposition. A conclusion that holds under every reasonable set of priors is robust; one that flips between two lenses shows exactly where two worldviews part. Full treatment: [research/starting-values-and-the-problem-of-the-prior.md](https://deliberus.com/docs/research/starting-values-and-the-problem-of-the-prior) § 6.6.

Edvin's 2011 version and the 2026 bottom-up version may be the same answer from opposite ends: both start from concrete cases and not from labels. One starts from a curated dilemma set; the other starts from whatever the user happens to evaluate on the graph. Whether to seed with dilemmas, wait for emergence, or rely only on what people state is the live design question.

---

## Žižek's Warning: Interpassivity

Slavoj Žižek's concept of "interpassivity" poses a genuine challenge: the tool might do the perspective-taking FOR you, creating the *illusion* of having transcended your own ideology. "I've looked through all the lenses, therefore I see clearly now" — which is itself a deeply ideological position (liberal pluralism).

The worldview filter must be designed to create **discomfort**, not comfortable tourism. If switching lenses feels like browsing a museum, the system has failed. It should feel like the moment you suddenly see your own premise from the outside and the floor shifts. Wearing "the other side's glasses" should produce the unsettling experience of seeing your own premises challenged — not the reassuring experience of "understanding" the other side (which often means containing them within your existing framework).

Some contradictions are irreducible. Žižek's "parallax view": no neutral position exists from which to see reality "as it really is." Deliberus should mark **parallax claims** where disagreement is structural — where the system explicitly says "this disagreement may not be resolvable through more information or better reasoning." This honesty is both epistemically virtuous and differentiating. (See [research/zizek-schmachtenberger-connections.md §1.3](https://deliberus.com/docs/research/zizek-schmachtenberger-connections))

---

## The Convergence Thesis Connection

The worldview filter shows WHERE worldviews diverge. The [convergence thesis](convergence.md) is a bet about what you find when you drill deep enough at those points: more shared ground than you expected. The lenses show where people part. Going deeper there is how we find out whether the bet holds, and it can lose.

If the convergence thesis holds, the worldview filter doesn't just map difference — over time, it reveals how much is shared. The most powerful moment isn't "I see how they think differently." It's "I see that at the deepest level, they want the same things I do — we just built different conceptual architecture on top of the same foundations."

---

## What the Lens Is Actually For

The filter has always been justified as helping a person surface their own unspoken assumptions — Žižek's *unknown knowns*, the frameworks that structure perception while staying invisible to the one perceiving. His objection to that justification is on the record and unanswered: glasses you consciously choose to put on are no longer functioning as ideology, so an interface may transform the thing it meant to reveal.

**The answer that emerged from the error-taxonomy work is that the interface is not the instrument — another person is.** You cannot see your own frame; someone standing in a different one can. What the lens does is not grant transcendence of your position but hold two positions in one addressable structure, so the *gap between them* becomes an object rather than an atmosphere. That reframes the parallax gap from a limit on the analytical pole into the mechanism the most valuable human judgment depends on. Full argument, and the four acts it licenses: [research/what-human-judgment-is-for.md](https://deliberus.com/docs/research/what-human-judgment-is-for) §4b. The same point at the level of a single word: a term's *periphery* — the criteria and weightings a community attaches to it — is visible only from another community, which is why the concept layer exists ([research/core-periphery-and-the-concept-layer.md](https://deliberus.com/docs/research/core-periphery-and-the-concept-layer)).

**The lens, seen from the system's side, is something the mind of Deliberus does between two other minds.** The founder's image is a Vulcan mind-meld, *"bridging their perceptions and beliefs about the world, showing what a worldview looks like from the inside, to hopefully increase mutual understanding and curiosity"*, and the capability to apply *"fractally… at each scale of its creation and structure"*. The subject changes from the reader who puts the glasses on to the system that holds both positions; his words whole in [research/three-minds-and-the-leap.md](https://deliberus.com/docs/research/three-minds-and-the-leap) § 1–2. A related proposal, not decided: **a lens is made of holders' words, never of a model playing a holder.** Imagining another's perspective does not make people more accurate while asking does (Eyal, Steffel and Epley 2018), and models given a political persona judge evidence by whether it suits the persona (Dash et al. 2025); [research/causes-of-belief-and-the-three-minds.md](https://deliberus.com/docs/research/causes-of-belief-and-the-three-minds) § 5.

**A lens weighs which likenesses count, and the weighing partly follows the conclusion wanted.** Two readers can look at the same two cases and see different things as alike. How alike two things are depends on which respects are weighted, and people differ in the weights (Tversky 1977). Goodman's *Ways of Worldmaking* (1978) names weighting as one of five ways in which worlds differ: two worlds can hold the same classes *sorted differently into relevant and irrelevant kinds*. The weighing is no neutral starting point either. In two experiments people judged a precedent more like the case at hand when its outcome suited their policy view, most of all when the cases were moderately alike, and legal training did not reduce it (Braman and Nelson 2007, abstract). So a likeness that feels apt is no independent evidence for the conclusion it serves, and a worldview that looks coherent from inside may owe some of that to weights chosen afterwards. Sources and how far each was read: [research/what-a-rule-rests-on.md](https://deliberus.com/docs/research/what-a-rule-rests-on) § 13.

**What a person finds in need of explaining.** Two people can agree on what happened in a case and still differ on whether it needs explaining: one asks *why did this go wrong?*, the other says *that happens*. Psychology finds that our sense of *normal* mixes what usually happens with what ought to (Bear and Knobe 2017), so that difference can be a value hiding in what each takes for granted. Asking *would that call for an explanation?* is a plain question that brings it out. Full treatment: [research/normic-rules-normative-reasons-and-trying-rules-out.md](https://deliberus.com/docs/research/normic-rules-normative-reasons-and-trying-rules-out) § 5.

**A reader's what-if, a lens between two people and a policy trial are one computation.** Hold a set of claims granted or denied in supposition, recompute what follows, and show which suppositions carry the weight. Only the source of the set differs. The arithmetic for it exists, and no view shows it yet. The studies we found point one way: build a lens from what its holder has stated, and count it a success when the holder recognises themselves in it, not when anyone moves. [research/what-if-and-lenses.md](https://deliberus.com/docs/research/what-if-and-lenses).

## What the Predecessors Lacked

The structured argumentation platforms in the graveyard (20+ since 2007) were purely left-hemisphere: decompose, categorize, score, rank. That is not the only reason they died. People had to do the structuring by hand, and Kialo, just as analytical, survived by finding schools. But analytical tools alone don't motivate sustained use, and none of them offered the other half. The worldview filter is meant to be that **emotional and motivational hook**. The analysis serves the attunement; the attunement motivates the analysis. Without the lenses, Deliberus is another Kialo. With them, it's a new category.

---

**See also**: [Analysis ↔ Attunement](analysis-and-attunement.md) · [Vision](vision.md) · [Civilizational Vision](civilizational-vision.md) · [Semantic Disambiguation](https://deliberus.com/docs/research/semantic-disambiguation-and-concept-tracking) · [Žižek & Schmachtenberger](https://deliberus.com/docs/research/zizek-schmachtenberger-connections) · [What the theorists would say](https://deliberus.com/docs/research/theorists-on-normic-rules-exceptions-numbers-and-many-minds) § 5 (Arendt's representative thinking, McGilchrist's return edge, Rosa, Vervaeke, on the paragraph above about what a person finds in need of explaining)
