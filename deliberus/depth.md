<!-- Copied 2026-12-12 from https://deliberus.com/docs/depth by scripts/sync_deliberus.py. The site is the source. -->

# Depth: No Copout Axioms, No Permanent Bottom

Most things people call "axioms" in arguments are not bedrock — they are **conclusions that haven't been examined deeply enough.** The acid of reason and introspection keeps dissolving, in every direction at once. The founder's wish for this is plain: *"I don't want any copouts, I want people and AI agents surfing around in Deliberus to see exactly what the best minds on our planet think in detail and what the best evidence shows."* Here is what that looks like, worked by hand on a real example.

Decomposition is the main instrument for lowering the cost of finding out why another mind holds its position, which is the conviction the whole project rests on ([Opacity Is a Cost, Not a Mystery](vision.md#opacity-is-a-cost-not-a-mystery)). Calling something an axiom is how that cost gets declared unpayable — usually prematurely.

## A Decomposition in Two Directions

*And a third axis: scale.* The two directions below run downward and outward from a single claim. A 2026 reading of Jonathan Rowson's converging-timescales essay makes the *upward* direction legible too — the same mechanism recurring from premise to crux to aggregation rule to worldview to epoch-frame, with one invariant (the transaction cost of understanding another mind) and one honest caveat (each rung up adds an adversary, so the mechanisms are homologous, never free to transfer). The scale ladder, and the temporal rung where the graph currently has no representation at all: [research/fractal-scales-and-temporal-frame.md](https://deliberus.com/docs/research/fractal-scales-and-temporal-frame).

Peter Singer's drowning-child case. A child is drowning in a shallow pond. You can wade in and save them at small cost to yourself. Almost everyone agrees you must.

> **"I must save the drowning child in front of me."**

Ask *why*. Two legitimate branches open, and honest decomposition requires following both.

**Toward the practical and political** — what the claim binds to in institutions:

```
→ Because failing at near-trivial cost would make me a moral monster.
  → Because a society of agents like me needs the standard that such failure is punished.
    → Because law already distinguishes the murder we prosecute from the starvation we tolerate half a world away.
      → Because rule systems can only sustain lines their agents can actually follow
         without collapsing into infinite demand.
```

**Toward the phenomenological** — why the claim has the *weight* it has:

```
→ Because the child is vivid, proximate, and present in my perceptual field.
  → Because moral weight tracks features of the situation IN consciousness —
     vividness, proximity, felt agency, felt causation.
    → Because those features are how evolved moral circuitry computed
       "help who you can actually help."
      → Because at this depth, the Singer-style conclusion
         ("therefore you must donate to distant charity")
         is not irrational to resist. It is the honest report that
         the phenomenological weight of a statistical obligation
         is lower than the phenomenological weight of a drowning child,
         and that asymmetry is itself moral data, not a bug to be reasoned away.
```

And here is the move that most existing platforms can't make: **at depth, the branches meet.** The political standard ("society needs this rule") and the felt imperative ("I cannot leave this child") are tracking the same underlying computation — *who is in my field of effective help, how strongly is their condition pressing against my consciousness, and what rule could a society of agents with my kind of mind actually sustain.* The disagreement between an effective altruist who donates aggressively and a neighbor who doesn't — which looks on the surface like a fight about donation percentages — is, at depth, a disagreement about whether the phenomenological weighting system should be corrected by explicit reasoning or honored as load-bearing moral data. Neither answer is stupid. The graph doesn't settle this. It exposes it at the level where it can finally be argued honestly.

The weighting of phenomenological elements — vividness, proximity, felt agency, temporal pressure, the intensity of another mind visibly present — may be more universal across humans than any political conclusion built on top of it. That is the [convergence thesis](convergence.md) in miniature: the middle layers, where slogans and policies and tribal affiliations live, are where the confusion is loudest. The ground underneath, where moral weight is actually computed in conscious experience, is where we expect the sharing to be.

There is a technical reason to take problems like this apart as well. Many ethical decision problems are NP-hard (Stenseke, 2024), so in general nobody can compute the best answer in one go. Splitting a problem helps where its parts barely depend on each other, which is the property described [further down](#why-a-decomposable-structure-is-revisable-at-all). And Tao's [verification thesis](https://deliberus.com/docs/research/ai-safety-and-tao-augmentation-research) says the same from mathematics: ideas are cheap, and checking them is the bottleneck.

> People can put words to more than they think they can, if they try. Not many things are truly ineffable.

This principle drives every layer of Deliberus — from the extraction pipeline to the [convergence thesis](convergence.md) to the platform's potential as [alignment infrastructure](https://deliberus.com/docs/research/deliberus-as-alignment-infrastructure).

---

## The Socratic Function

The platform should NEVER accept unexamined premises as stopping points. The Socratic function — "you marked this as foundational; can you articulate what's underneath?" — extends progressive disclosure to the value premises themselves. What looks like bedrock at one zoom level can be expanded at the next.

Architectural implication: the fourth claim type is **"value premise (currently undecomposed)"** — not "value axiom." The label marks depth-relative status, not permanent bedrock. The system invites further decomposition, always. (See [research/extraction-virtual-run.md §The "No Copout Axioms" Principle](https://deliberus.com/docs/research/extraction-virtual-run))

---

## The Descent, Defined — and Scaffolded

**A descent is following any claim downward through what it rests on**: asking, of the claim in front of you, *why? — resting on what?* — and then asking the same of each answer. Every step is small: one claim opens into the premises beneath it, each premise is itself a claim, and the question repeats. A **deep descent** is nothing more exotic than continuing past the two or three steps where conversation normally stops — down to where a branch reaches ground. Ground comes in kinds, and naming the kind is the point: a checkable fact (empirical), a value you hold (and may mark as yours), a choice of definition, a weighing that turns out to be contextual, or an honest *this is bedrock for me*. Nothing about the descent requires cleverness; it requires only not stopping, and the map remembers where you have been.

**What makes it possible for ordinary users is that the machine carries everything except the judgment.** Developmental psychology has a precise name for why this matters: people reliably perform above their unsupported level when a scaffold carries part of the load (Vygotsky's zone of proximal development; Fischer's supported-versus-functional gap). The operation a descent invites — holding your own premise as an object you can examine without losing the ability to inhabit it — is exactly the operation the scaffolding must support (Kegan's subject-object move; see [research/coupling-the-poles.md](https://deliberus.com/docs/research/coupling-the-poles)). The scaffold here is of the kind that stays: nobody plans to take it down. Concretely, the machine is to hold seven things so the user holds one:

1. **It does the cutting** — what it finds is written as the machine's, and you keep, reword or drop any of it; you never author structure from a blank page.
2. **It asks one question at a time** — taps, not essays; a question arrives as a small answerable thing, and *this doesn't fit* is always an answer.
3. **It holds the map** — you never keep the tree in working memory; you look at one seam while the graph remembers the whole.
4. **It reads what ground you have reached** — *this looks like a value choice / a definition / missing evidence*. That is a reading of the map as it stands, never a stamp on the claim.
5. **It offers the return move** — your position rendered whole again after the descent, through your own lens or another's, so analysis ends in re-inhabitation rather than in pieces.
6. **It never shows a gap without a move** — an open question always comes with a next step, because a gap with no move produces avoidance, not curiosity.
7. **It lets you stop anywhere** — absence is a state, not a failure; the descent's depth at any point just is how far anyone has cared to go.

*How much of this exists:* the cutting, the map and the reading of the ground are built, and the cutting is paused on the public site until it is reliable enough to trust. The return move is not built. And today a claim page shows its questions together and asks for typed answers, which is the opposite of the second point.

The one thing the machine cannot carry is the only irreplaceable part: recognizing *yes, that is my reason* or *no, that is not it*. Everything else — tracking, sequencing, typing, remembering — is load the scaffold takes, which is why the depth of the graph is not capped by the stamina of its users.

**Does the answer depend on how you slice?** That is the standing attack on any score built on decomposition. Here the question has a short answer: cutting a claim moves no number. A claim's strength comes from the reasons for and against it, and its parts pass nothing up (more below). Before that was settled we measured it the hard way, in August 2026, on 87 claims that had been taken apart. Their parts were filed in four different ways, and 91% of the verdicts came out the same under every filing that gave one. (One filing, with no parts at all, gave almost none.) Full run and honest limits: [research/slicing-stability-first-run.md](https://deliberus.com/docs/research/slicing-stability-first-run).

## Reason as Universal Acid

Dennett's Universal Acid (from "Darwin's Dangerous Idea"): once understood, evolution dissolves every boundary. Reason is the same — once applied to any topic, it dissolves assumptions and reveals structure regardless of what it's applied to. The value is in the **method**, not the content. Any sufficiently contentious topic produces rich structure when rational decomposition is applied.

The starting topic doesn't matter. The acid works on everything. The seed is almost arbitrary.

---

## Extended Universally

This principle applies not only to value premises but to ALL claim types. The founder again: *"evidence that also is decomposed into its constituent parts/arguments"*.

- **Empirical evidence**: "Study found d=0.4" opens into sample size + methodology + statistical test + confounders + replication status
- **Expert testimony**: "Leading climate scientist says X" opens into what exactly was said, the evidence behind it, and whether the speaker is in a position to know. (Credentials are reasons to believe somebody. They are not parts of what was said.)
- **Meta-analyses**: open into individual studies, which open into their methodologies
- **Evidence as subgraph**: a PDF uploaded as evidence should be extractable into its constituent claims, each examinable — not a black-box attachment
- **What evidence finally rests on** (a proposal from the September 2026 evidence research, not yet decided): no *statement* is atomic, but every piece of evidence ends in a *moment of contact* with the world — something seen, measured, recorded or said, at a place you can point to. That moment can't be broken into smaller claims; it can only be looked at again, re-measured or repeated. Everything *about* it (was the instrument working, was the witness there) stays open to question like any claim. (See [research/what-counts-as-evidence.md § 7](https://deliberus.com/docs/research/what-counts-as-evidence))

The graph has no natural bottom; it has a *current* bottom ([sorry markers](https://deliberus.com/docs/research/lean-deliberus-analogies)) that is always invitable to go deeper. The same holds where a branch seems to end. That ending is a *horizon*: a reading of the map as it stands today, never a proof that nothing lies deeper, and it is read again whenever the map changes ([Convergence](convergence.md) carries the full statement). Depth at any point reflects how much the community has cared to examine that thread — and that asymmetry IS the information. (See [research/scheme-bounded-decomposition-and-evidence-as-subgraph.md](https://deliberus.com/docs/research/scheme-bounded-decomposition-and-evidence-as-subgraph))

**Depth is a property of the graph; usability is a property of the response** (a proposal): the graph has no permanent bottom, but every answer it gives has a first sentence that must summarize honestly. So show the *shallowest* gaps first, those closest to the conclusion, and make deeper inspection effortless. "No Copout Axioms" and "beginner-readable first layer" are not in tension — they operate at different layers. Asking first the question whose answer would move the conclusion most is the form of this a machine can compute. (See [research/truth-graph-evidence-system.md §"No Copout Axioms" Is a Property of the Graph](https://deliberus.com/docs/research/truth-graph-evidence-system))

**The acid applies to the system itself**: what the machine writes is "currently undecomposed," not "permanently atomic," like everything else. A sentence like "Dr. Smith is a credible expert on labor economics" hides a publication record, an affiliation and the agreement of peers. Each can be checked on its own. They are reasons for the claim, each a claim that can be attacked, and not parts of it, since an expert can lack any one of them. That her expertise covers labor economics is different: it is part of what the sentence says, and if it fails, the sentence is false. The pattern repeats at every level: each opening shows the next level's gaps. (See [research/self-similar-decomposition-and-claim-ontology.md](https://deliberus.com/docs/research/self-similar-decomposition-and-claim-ontology), [research/a-part-and-a-reason.md](https://deliberus.com/docs/research/a-part-and-a-reason))

**The acid has a floor, and the floor is separability — not a verifier's convenience.** The founding position states its own stopping criterion: decompose *"until we aren't muddling properly separable aspects of reality that can and should be judged separately"*, and get there *"eventually, not instantly"*. That is a completeness criterion. It is satisfied when nothing separable remains bundled, and **not** when some external scorer stops improving.

The decompose-then-verify literature is often read as refuting maximal decomposition, and it does not — it refutes something narrower. Those papers measure **automated claim verification**: given a claim and retrieved evidence, decide true or false without a human. Their finding is that splitting a claim helps *that* task only when each child gets its own aligned evidence, and hurts when one undifferentiated evidence blob is handed to every child ([arXiv:2602.10380](https://arxiv.org/abs/2602.10380): improvement comes "only when evidence is granular and strictly aligned"). Deliberus does not do that task. It does not certify truth; it makes reasoning **addressable and contestable**, and no verification metric measures whether a person can now point at the part they disagree with.

**So decomposition has one job here, addressability**: making each separable aspect its own pointable, attackable node.

- **Two axes, not one.** *Atomicity* is how far apart the pieces are pulled. *Decontextuality* is whether each piece still stands alone. Mixing them up is how "molecular, not atomic" gets misread as a ceiling on separation: "molecular" says do not strip the context a reader needs, never leave separable things bundled. Wanner et al. name **low atomicity a failure mode in its own right** (*"Charles Babbage was a French mathematician"* is a bad decomposition because the nationality and the profession are still fused), and their theory-guided method wins by producing **far more subclaims while maintaining coherence**. So maximal separation with every piece self-contained is the target, and it is the founding position restated. There is a real trade between the two, since adding the context that makes a piece self-contained makes it less atomic. The way out is to **keep both forms** and read the bare one in the context of the full one. Deliberus stores only the full form today ([research/the-jhu-decomposition-line.md](https://deliberus.com/docs/research/the-jhu-decomposition-line)).
- **No number moves.** A part is something the claim itself says. A reason argues for it. Until October 2026 parts fed the strength of the whole, and that needed a defence: cut one claim into twelve, and it could look twelve times better supported. Now parts pass no strength up at all. A claim stands as strong as the reasons for and against it make it, so cutting it finer gains nobody anything.

**And the descent has a check.** Three independent dimensions govern whether a decomposition is any good — **coverage** (did it drop something the parent asserted), **coherence** (did it invent something the parent did not), **atomicity** (are separable things still fused). Coverage is the dangerous one because it fails *silently*: nothing downstream can see what was never written down. So a second call asks a model to put the parent together again from the parts and reports what went missing. It is not a blind test, since that call can see the original too, and it lets faults through: when all 66 cuts on two maps were read afterwards, six had a real fault it had passed. Still, it turns "as lossless as possible" from an aspiration into something counted ([research/the-jhu-decomposition-line.md](https://deliberus.com/docs/research/the-jhu-decomposition-line)).

**The rule that follows is not "decompose less". It is: decompose freely, and put each reason where it belongs.** Evidence is **linked, never duplicated**, to the part it speaks to, so a shared source stays visible. Where nobody can judge which part that is, the honest thing is to say so and count what was left unplaced.

**And a budget heuristic is not a principle.** "Decompose along an axis only when someone contests along it" is reasonable for *prioritising* machine spend, and wrong as a rule about what the graph should contain — because the most valuable decompositions surface premises nobody has contested *because nobody could see them yet*. Converting what went without saying into something sayable is the core operation ([research/the-load-bearing-unsaid.md](https://deliberus.com/docs/research/the-load-bearing-unsaid)), and the engagement gradient puts decomposers at a fraction of one percent, so gating on contestation gates on the rarest behaviour in the system. (See [research/decomposition-axes.md](https://deliberus.com/docs/research/decomposition-axes) for the eight axes and the alignment evidence; [research/engagement-gradient-priors.md](https://deliberus.com/docs/research/engagement-gradient-priors) for the gradient.)

**And the acid reaches the design of the map, where it finds a theory already installed.** The design encodes positions nobody decided to take. The kinds of ground a branch can end on were drawn with moral questions in mind. They take for granted that facts and values come apart. Strength was once added up because adding is what one does. What sorts these is a mechanical test: a commitment belongs in the graph if the system can hold disagreement about it and keep working, and in the design if it cannot. When the test finds one, there are three answers, cheapest first: turn it into a setting that is recorded and can be changed, give its list a way to say *none of these fits*, or publish it as a claim the system's own mechanisms can attack. The split between facts and values has been published that way, with a live objection attached. (See [research/what-belongs-in-the-ontology.md](https://deliberus.com/docs/research/what-belongs-in-the-ontology))

---

## Deutsch's Error-Correction Frame

David Deutsch's epistemology gives the depth principle its institutional meaning. Knowledge grows through conjecture and criticism, not final justification; good explanations are hard to vary while still doing their explanatory job. For Deliberus, depth is the mechanism that turns vague, easy-to-vary explanations of disagreement into more constrained ones: not "they are irrational," but "they are using a different operative definition of fairness and weighting a different empirical mechanism."

That makes decomposition an error-correcting institution, not just a UX affordance. The graph does not certify final truth; it exposes assumptions, criticisms, missing premises, and contested definitions so errors can be found and corrected without violence or status combat. In the non-zero-sum cooperation synthesis, this is the bridge between Deutsch and Wright: improving our ability to correct errors in collective reasoning is itself the deepest positive-sum game. See [research/david-deutsch-deep-research-non-zero-sum-economics.md](https://deliberus.com/docs/research/david-deutsch-deep-research-non-zero-sum-economics) and [research/non-zero-sum-economics-and-civilizational-cooperation.md §10](https://deliberus.com/docs/research/non-zero-sum-economics-and-civilizational-cooperation).

---

## The Convergence Thesis

The deepest implication of "No Copout Axioms" is not just that you CAN keep decomposing. It is a bet about what happens when you DO: that people find more shared ground than they expected. Drill past the middle layers (definitions, cultural framing, empirical beliefs) and most of a disagreement turns out to live there. Some of what is left will still divide people, and it is narrow and can be named. The rest, we believe, is shared: consciousness matters, suffering is real, shared humanity is foundational. In the founder's words: *"For the vast majority of the population, they have good hearts. They just interpret what's feasible and wise differently?"* This is a founding conviction, not a proven fact, and the map is built so that it can show us losing. That is what makes the civilizational graph a potential *discovery*, not just a map.

**Full exploration**: [convergence.md](convergence.md) — the thesis, MGE empirical support, the Lean analogy at full depth, Constitutional AI as snapshot vs camera. [research/deliberus-as-alignment-infrastructure.md](https://deliberus.com/docs/research/deliberus-as-alignment-infrastructure) — the full alignment case with formal ethics research.

The acid reaches weightings too: when someone reports "liberty outweighs safety," asking *what exactly is being weighed against what* splits the weight into compressed empirical beliefs, a risk posture, a scope choice, an aggregation rule — and a horizon far narrower than the original "value difference," of a kind that can be named. Tested against six hard cases in [research/value-weighting-decomposition.md](https://deliberus.com/docs/research/value-weighting-decomposition): no scalar weighting survived decomposition; what survives is precisely stateable, and still arguable.

---

## Tao's Verification Thesis

Terence Tao's "Mathematical Methods and Human Thought in the Age of AI" ([arXiv:2603.26524](https://arxiv.org/abs/2603.26524), March 29, 2026) validates this architecture from the world of mathematics. His core argument: verification is the bottleneck, formal infrastructure (Lean) provides structural guarantees, but meaning and value remain irreducibly human.

Replace "mathematical theorems" with "claims about the world" and "Lean" with "Deliberus":

- **Ideas are free**: Anyone can make claims. LLMs can generate thousands. Social media produces millions daily.
- **Verification is the bottleneck**: Which claims are supported? What are they built on? Which are contested?
- **Lean is the answer for math**: A formal verification system where every step must be justified.
- **Deliberus is the answer for reasoning**: A structured argumentation system where every claim can be taken apart, questioned, and connected to the evidence it rests on.

Tao didn't just *argue* this — he demonstrated it. In 2023 he and roughly 25 mathematicians, most of whom had never worked together, formalized a 33-page research paper (the "PFR conjecture") in the Lean proof assistant in three weeks. They coordinated through a color-coded blueprint where each `sorry` marker was a structural placeholder anyone could claim and fill in. Trust between the contributors was not required, because the kernel verified the join. Deliberus applies the same pattern to reasoning about the world instead of reasoning about mathematics — sketch the structure with holes, let others contribute individual premises, let the system check the join. One difference matters. Lean's kernel certifies that a proof is right. Here the machine can check only the *form* of an inference, and people argue about the rest. Still, the 13-year-old "No Copout Axioms" principle and the 2023 Lean social protocol turn out to be the same discovery from opposite directions. (See [research/lean-deliberus-analogies.md](https://deliberus.com/docs/research/lean-deliberus-analogies).)

Tao also warns about **AI collapse** — AI trained on AI outputs degrades without genuine human content. A record of reasoning where every sentence says who it came from is one defence: what a person wrote stays marked as theirs, and what a machine wrote as the machine's. (See [research/ai-safety-and-tao-augmentation-research.md §5](https://deliberus.com/docs/research/ai-safety-and-tao-augmentation-research))

**On the same blog, a guest post by Grant Sanderson** (September 2026) argues that proofs were always a stand-in for understanding, so *"every AI-generated proof is born an unsolved exposition problem."* The same holds for a machine-made map of an argument: checked is not yet understood. His test for a good explanation (a new idea may enter only after the problem it solves) is a rule this project keeps arriving at from its own side. ([research/understanding-after-the-proof-machines.md](https://deliberus.com/docs/research/understanding-after-the-proof-machines))

---

## The Truly Ineffable

The truly ineffable exists — but it is much deeper than where most debates stop and most platforms accept defeat. Polanyi's "tacit knowledge" — we know more than we can tell. Embodied intuitions, aesthetic judgments, the felt sense that a worldview is right before articulation. This layer may be fundamentally outside Deliberus's scope — or it may be what the [worldview filter](worldview-lenses.md) approximates non-propositionally.

The depth at which language is genuinely exhausted is MUCH deeper than where most people stop trying. The system's job is to keep inviting decomposition — gently, Socratically — until the user reaches their actual bedrock, not a convenient stopping point.

In Deliberus's own terms: the end of decomposition is not a declared axiom — it is a marker the community has repeatedly tried to decompose, and every child claim it produced has been withdrawn. That's the Lean/Mathlib deprecation pattern stated as a depth principle, and it's also what falsification of this entire page would look like: a claim that consistently resists decomposition over many honest attempts is where Deliberus would, in good faith, rest.

This is the point where Deliberus parts from Wittgenstein's *Tractatus* (1922), which drew the limit of the sayable before any analysis began and ended *"Whereof one cannot speak, thereof one must be silent."* Here the limit is found by attempts, dated, and moved; where the book prescribes silence, Deliberus keeps mapping and owes attunement in proportion to the depth. Read in full against the corpus: [research/the-tractatus-and-deliberus.md](https://deliberus.com/docs/research/the-tractatus-and-deliberus) § 4c.

---

## The Hormesis Frame

The biological concept of hormesis — small doses of stress strengthening organisms — names the same principle from a different angle. The machine should carry as much of the work as it can. What it should not take away is the one piece of friction that does something for you. The Socratic function is hormetic: it applies controlled epistemic stress ("can you articulate what's underneath?") at exactly the site where productive discomfort generates insight. Simon's scientific-method frame adds: the Socratic function is Step B applied recursively — each invitation to go deeper is an invitation to check that the current bottom is not a convenient stopping point. See [research/wiki-that-writes-itself-and-productive-friction.md](https://deliberus.com/docs/research/wiki-that-writes-itself-and-productive-friction), [research/scientific-method-two-steps-and-deliberus.md](https://deliberus.com/docs/research/scientific-method-two-steps-and-deliberus).

---

## No Permanent Bottom Is Also an Engine

This page argues for endless decomposition on epistemic grounds. It turns out to answer a motivational problem nobody had posed to it.

Curiosity, in the account that has held since Loewenstein's 1994 review, is what happens when a person notices a gap between a question they have activated and an answer they do not have. Its least convenient property is transience: curiosity is intense but shallow, and it "tends to disappoint when satisfied." Answered questions *lose* their importance. For anything built to close gaps, that is a structural problem — the mechanism that delivers the value also removes the motive that brought the person.

A system with a permanent bottom would hit this wall. This one cannot, because nothing here is ever more than *currently* undecomposed: every closed gap exposes the next layer's gaps, and every place where a branch seems to end stays open to a new move. The principle chosen because reason should have no privileged stopping point doubles as an inexhaustible supply of the one thing curiosity requires. Worth recording as a coincidence rather than a design triumph, since it was not designed for this — but also worth recording, because a project this dependent on sustained voluntary attention should know where its supply comes from. Full treatment: [research/curiosity-as-growth-fuel.md](https://deliberus.com/docs/research/curiosity-as-growth-fuel).

## Why a Decomposable Structure Is Revisable At All

There is a reason beyond preference that reasoning should be built in layers, and it is the oldest argument in the study of complex systems. Herbert Simon's *architecture of complexity* (1962) identifies **near-decomposability** as the signature of every evolved complex system: interactions inside a subsystem are far stronger than interactions between subsystems. Matter to molecule to organelle to cell to tissue to organ. Simon's point is not that complex things happen to look layered. It is that near-decomposability is *what makes them modifiable at all* — a change inside one module does not force the whole system to be recomputed, so evolution can improve a part without redesigning the whole.

That is exactly the property this graph needs. A stranger must be able to revise one premise without re-deriving everything above it. No permanent bottom gives the descent somewhere to go; near-decomposability is what makes each step of it survivable.

It also names its own boundary, and the boundary is one the project has already met. Simon's property requires within-module coupling to exceed between-module coupling, which holds for most arguments — it is what makes a subtree a subtree — and fails precisely where a sub-claim belongs to two parents at once. The corpus found that failure independently and gave it a sharper name: **overlapping subtrees are a sheaf gluing condition**, and failure to glue is contextuality ([research/decomposition-axes.md](https://deliberus.com/docs/research/decomposition-axes)). Read through Simon, that failure is not an inconvenience in the implementation. It is the edge of the decomposability assumption itself, showing up where the theory says it should. Full test of this conviction against other scales: [research/convictions-across-scales.md](https://deliberus.com/docs/research/convictions-across-scales) § 2.4.

---

**See also**: [Vision](vision.md) · [Civilizational Vision](civilizational-vision.md) · [Analysis ↔ Attunement](analysis-and-attunement.md) · [Lean Analogies](https://deliberus.com/docs/research/lean-deliberus-analogies) · [Worldview Lenses](worldview-lenses.md)

## What descending actually does to the descender

The descent is this doc's subject, so the honest state of the evidence belongs here. Asking someone
to explain a thing mechanically **reliably punctures their sense of understanding** — that result
replicated under three preregistered close replications. Whether it then **moderates their position**
did not: those same replications nulled it, and one study at N=5,139 found the reverse. So
***descent humbles*** stands on much firmer ground than ***descent moderates***, and humility is the
smaller and better claim.

Two consequences this design already anticipates. The moderator is **what the branch bottoms out
in** — attitudes grounded in consequentialist reasoning respond, protected values are shielded —
which is the same cut the map makes when it reads what ground a branch ends on, so the sharp prediction is *descent moderates in proportion to
how close the branch bottoms out to a checkable fact*. And on a protected value **argument is the
wrong instrument entirely**: material and argumentative pressure produces outrage, while symbolic
recognition produces flexibility. That is why nothing sacred is fenced off here, and why going deep there
asks for more understanding rather than more argument. The founder: *"I don't see any fundamental need to
put up stop signs for ourselves in facilitating either/both however, just because it's sensitive and
sacred."* Full reading, including the entrenchment hazard that would be invisible to every
instrument here: [research/does-descending-change-the-descender.md](https://deliberus.com/docs/research/does-descending-change-the-descender).

## Under a link, and behind a rule

The descent on this page runs from a claim to what it rests on. Two further directions opened in October 2026.

**Under a link.** Between a reason and its claim there is usually something nobody wrote: a fact about the case, and a rule that lets you pass from one to the other. A machine may write that out, and it is meant to. It writes one small inference at a time, with nothing left for the reader to fill in and nothing that could be taken away. The founder's standard: *"the smallest step/inference possible, such that each step can be addressed and challenged in itself"*. Each sentence it writes is a claim marked as the machine's. Nobody has asserted it yet, anybody can attack it, and it moves no strength until somebody has examined it. The rule is kept where it matters, as the ground for how relevant the reason is.

This is built, and switched off on the public site until it is reliable enough to trust. What is not settled is how far it should go: whether every link is written out, or a link when somebody asks. A map on the scale of a mile to the mile would shut out the sunlight. Full reading: [research/the-chain-inside-a-link.md](research/the-chain-inside-a-link.md) § 10, [research/philosophy-of-the-unwritten-step.md](https://deliberus.com/docs/research/philosophy-of-the-unwritten-step), with the trial in [research/writing-out-the-unwritten.md](research/writing-out-the-unwritten.md).

**Behind a rule.** A rule is drawn from compared cases, and which cases count as alike depends on a
wider rule, itself drawn from earlier cases. Nobody read for this found a level at which that stops.
So this direction has no permanent bottom either, and where a chain of whys rests is a dated reading and never a floor
([research/what-a-rule-rests-on.md](https://deliberus.com/docs/research/what-a-rule-rests-on) § 14.2). Full reading: [research/what-a-rule-rests-on.md](https://deliberus.com/docs/research/what-a-rule-rests-on).
