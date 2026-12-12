<!-- Copied 2026-12-13 from https://deliberus.com/docs/extraction-pipeline by scripts/sync_deliberus.py. The site is the source. -->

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

For now it also names what kind of argument a link is, from a list of argument types, or says that none of them fits. That list is on its way out (step 4).

#### 3b. Contested Words

At the same time, Deliberus checks whether important words are being used in different ways.

This is where it notices that two people may both say "freedom" or "safety" while meaning different things.

### 4. Critical Questions

Every link from a reason to its claim is asked the same few questions. Is the premise acceptable? Does it bear on this conclusion here? What could defeat it? A more specific question is added only where it brings out an objection of its own.

The questions are invitations. An answer becomes a claim, filed where its content belongs: on the reason it doubts, or on the claim that says how that reason bears on its conclusion. Only there can it move anything.

Until November 2026 each argument type brought its own list of questions. Two such lists could ask for the same objection in two places, and one objection should have one home ([one challenge, one home](https://deliberus.com/docs/research/one-challenge-one-home)).

### 5. Self-Check

Before saving anything, Deliberus audits its own work.

It goes back over what it wrote, claim by claim and link by link, and asks whether each one holds up against the text. What it cannot catch is what was left out. On one real text, two premises that the whole second half rested on were dropped, and nothing noticed.

### 6. Store

The current extraction is saved into the graph and database.

Claims, sources, relations, contested concepts, and other extraction artifacts become inspectable product state rather than temporary prompt output.

That still does not mean they count as final truth. New extraction output can enter as candidate graph structure and later be clarified, decomposed, strengthened, weakened, or superseded as the graph evolves.

### 7. Embed And Link

Each claim gets an embedding so Deliberus can search by meaning, not just exact words.

That makes it possible to find nearby claims, build local neighborhoods, and prepare later cross-source linking.

### 8. Auto-Connect

Finally, Deliberus looks for claims from different sources that appear to support, attack, or meaningfully overlap with each other.

This is how the graph is meant to stop being a pile of separate extractions and become one shared deliberation space. It works best when a text's opponent is already on the map. A text that arrives alone in its debate gets almost no connections.

**Cut, then compare, then link.** Every claim that comes in is first cut until nothing separable is still bundled, and a pair is compared only when both claims have been cut that far, since sameness can only be judged between sentences that each say one thing. A sentence that gives its own reason (*because*, *since*) is cut into its conclusion and its reasons, and the rule that ties them is kept under the link.

Before any relation is named, each pair is asked whether the two claims bear on each other at all. The machine writes the shortest chain of claims that would connect them, and counts how many of those steps the claims themselves assert. An overlap that rests on a long chain, or on steps neither claim asserts, is refused, since sharing a subject is not sharing evidence ([three minds and the leap](https://deliberus.com/docs/research/three-minds-and-the-leap) § 4a, [one challenge, one home](https://deliberus.com/docs/research/one-challenge-one-home) § 2d).

On the public site these small machine tasks are paused until each is reliable enough to trust, so nothing is cut or linked there today.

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


## When no argument type fits

The list of argument types was open by construction: in one field test 37% of real arguments at first fit none of them ([scheme-set exhaustiveness](https://deliberus.com/docs/research/scheme-set-exhaustiveness)). So the model may answer *none of these fits* rather than force the nearest label, and it is asked that first, as its own question. That order was learned the hard way. For three weeks the answer was never given, because a second catch-all (*a plain step, nothing special*) stood beside it and took every doubtful case.

A link without a type loses nothing: it is asked the same general questions as every other link (the meta-level set from Yu & Zenker 2020). That is part of why the list itself is being retired.

---

**Why every pass carries provenance, in one sentence from 1945**: Merleau-Ponty's charge against
reflective analysis — it *"substitutes a reconstruction of experience for a description of it"* —
is exactly what an extraction pipeline risks, and his remedy (reflection that confesses its own
ground) is what source spans, provenance labels and the disagreement-preservation check implement.
[research/reflection-and-the-graph.md](https://deliberus.com/docs/research/reflection-and-the-graph) § 1.
