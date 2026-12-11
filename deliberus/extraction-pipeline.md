<!-- Copied 2026-12-12 from https://deliberus.com/docs/extraction-pipeline by scripts/sync_deliberus.py. The site is the source. -->

# The Deliberus Extraction Pipeline

This is the short, plain-language version of how Deliberus turns a pasted text, URL, or PDF into graph structure today.

Two limits worth knowing up front. **Audio and video are not accepted as sources** — spoken input is transcribed for the conversational path, but there is no way to submit a recording or a video for analysis. And **a whole source is analyzed at one evidential level**: methodology is assessed per source rather than per claim, which is fine for a single study and wrong for a review that covers many at different levels of certainty. Both are open, with the reasoning in [research/long-form-sources-and-meta-analysis-weighing.md](https://deliberus.com/docs/research/long-form-sources-and-meta-analysis-weighing).

It is the pedagogical layer, not the full design argument. For the deeper reasoning behind the pipeline, see [research/extraction-pipeline-design.md](https://deliberus.com/docs/research/extraction-pipeline-design), [research/temporal-extraction-architecture.md](https://deliberus.com/docs/research/temporal-extraction-architecture), and [research/scheme-bounded-decomposition-and-evidence-as-subgraph.md](https://deliberus.com/docs/research/scheme-bounded-decomposition-and-evidence-as-subgraph).

## Why It Has Multiple Phases

Deliberus does not trust one giant prompt to do everything at once.

Each phase has one job. That makes the process easier to inspect, easier to improve, and less likely to quietly flatten important distinctions like evidence vs values, support vs attack, or shared words with different meanings.

## The 8 Steps

### 1. Scout

Deliberus first reads the whole source for a quick overview.

It asks: what are the main arguments here, who is saying what, and which stretches of the text seem structurally important?

### 2. Extraction

Deliberus then breaks each argument into smaller claims.

This is where a bundled sentence like "we should do X because of Y and Z" starts becoming separate pieces that can later be challenged, supported, or decomposed further.

### 3. Structure Pass (two parallel lanes)

This phase splits into two lanes that run side by side.

#### 3a. Relations

Deliberus maps how the claims relate: one claim supports another, attacks it, or is a part of it. Until 24 October 2026 it could also say that one claim *qualifies* or *reframes* another; that answer was where a link went when nothing else fitted, and it weighed nothing, so it was taken off the list ([the-yellow-link.md](https://deliberus.com/docs/research/the-yellow-link)).

It also classifies the argument pattern when possible, using Walton-style schemes.

#### 3b. Contested Words

At the same time, Deliberus checks whether important words are being used in different ways.

This is where it notices that two people may both say "freedom" or "safety" while meaning different things.

### 4. Critical Questions

Once Deliberus has a candidate argument pattern, it generates the specific critical questions that pattern must survive.

Those questions are not decorative. They are part of the reasoning structure and often become new claims that need answers.

### 5. Self-Check

Before saving anything, Deliberus audits its own work.

It asks whether claims were missed, relations look wrong, or classifications feel too loose.

### 6. Store

The current extraction is saved into the graph and database.

Claims, sources, relations, contested concepts, and other extraction artifacts become inspectable product state rather than temporary prompt output.

That still does not mean they count as final truth. New extraction output can enter as candidate graph structure and later be clarified, decomposed, strengthened, weakened, or superseded as the graph evolves.

### 7. Embed And Link

Each claim gets an embedding so Deliberus can search by meaning, not just exact words.

That makes it possible to find nearby claims, build local neighborhoods, and prepare later cross-source linking.

### 8. Auto-Connect

Finally, Deliberus looks for claims from different sources that appear to support, attack, or meaningfully overlap with each other.

This is how the graph stops being a pile of separate extractions and starts becoming one shared deliberation space.

Before any relation is named, the sameness keeper reads each candidate pair: since 2026-10-18 it first asks whether the two claims have any evidential bearing on each other at all, writes the shortest chain of claims that would connect them and counts how many of those steps the claims themselves assert, and only then names a key; a claimed overlap that rests on a long chain, or on steps neither claim asserts, is refused, since sharing a subject is not sharing evidence ([research/three-minds-and-the-leap.md](https://deliberus.com/docs/research/three-minds-and-the-leap) § 4a).

A floor step stands in front of this, always: every entering claim is read by the splitter and cut to its separable parts first, and linking reads a pair only when both its claims stand at the floor, holding the rest. A sentence that gives its own reason inline (*because*, *since*) is cut first into its conclusion and reasons, the reasons linked as support for the conclusion and a rule kept under the link rather than linked on its own (T9, built the same day). On the production site every microtask is switched off, so nothing is cut or linked there. Why the order matters, and his ruling: [one challenge, one home](https://deliberus.com/docs/research/one-challenge-one-home) § 2d.

## What Comes Out

At the end of the pipeline, Deliberus has not just a summary, but a structured map:

- claims that can be inspected and challenged
- relationships between those claims
- contested terms that may explain disagreement
- critical questions that show what still needs work
- links to related reasoning elsewhere in the graph

## What This Does Not Mean

The pipeline is not the whole product.

Short authored questions can now take a lighter "Think with Deliberus" path before full extraction. And the graph can later be queried as a read layer without re-running the full pipeline. This document is only about the extraction path itself.


## When no scheme fits (added 2026-08-19)

The relationship pass classifies inferences against a curated set of argument schemes — and that set is open by construction (Walton's own field test found 37% of real arguments initially fit none; see [scheme-set-exhaustiveness](https://deliberus.com/docs/research/scheme-set-exhaustiveness)). So the classifier carries an honest escape value, `does_not_fit`, rather than forcing the nearest label. Since 2026-10-10 the code asks for it first, as its own question (*does a listed scheme fit?*), before any scheme is named; that change is not on the live site yet. An unclassified inference still opens a descent: it receives four generic critical questions that apply to any inference at all — is the premise acceptable, does the conclusion actually follow from it, is there an exception, is there a stronger case for the opposite (the meta-level set from Yu & Zenker 2020). The rate of `does_not_fit` firings is itself a signal: rising means the taxonomy has met a kind of text it was not built from. It stayed at zero for three weeks, because a second catch-all label (`default_inference`, "plain step, nothing special") sat beside it and absorbed the confessions; it first fired on 2026-09-12 once the two were told apart in the prompt, and retiring the second label is proposed (`research/scheme-set-exhaustiveness.md` § The three runs that made it fire).

---

**Why every pass carries provenance, in one sentence from 1945**: Merleau-Ponty's charge against
reflective analysis — it *"substitutes a reconstruction of experience for a description of it"* —
is exactly what an extraction pipeline risks, and his remedy (reflection that confesses its own
ground) is what source spans, provenance labels and the disagreement-preservation check implement.
[research/reflection-and-the-graph.md](https://deliberus.com/docs/research/reflection-and-the-graph) § 1.
