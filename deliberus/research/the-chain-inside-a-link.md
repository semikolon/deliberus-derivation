<!-- Copied 2026-12-11 from https://deliberus.com/docs/research/the-chain-inside-a-link by scripts/sync_deliberus.py. The site is the source. -->

# The chain inside a link: how small a step must be, and when the machine writes, widens and narrows

**Date**: 2026-10-10 · **Type**: a founder demand, answered from his earlier rulings, the notes of
7 and 8 October, the code, three counts on the live graph and three outside readings ·
**Status**: the rulings quoted are his. Every reading and proposal is Claude's and **unruled**
(ledger Arc AG), **except one that he ruled the same day**: the machine may and should write
deeper steps, under the quality control of the other small tasks (ledger AG6). This note said the
opposite in § 4.3 and § 5.1, and both are corrected below. What that quality control is:
[quality-control-for-deeper-steps.md](https://deliberus.com/docs/research/quality-control-for-deeper-steps). Nothing here is built.

**Added 2026-10-13 (§ 10, § 11).** He asked whether *how strongly a reason counts if it is true* is
anything other than relevance, and said that every step the machine writes under a link should be
the smallest inference possible, with the floor for a step the same kind of floor as the one ruled
for splitting a claim. His words and Claude's reading of them are in § 10. Unruled. On his word the
same day ten test links were written to the floor for him to read: § 11, a trial, with the page
[the-chain-inside-a-link/ten-links-written-to-the-floor.md](https://deliberus.com/docs/research/the-chain-inside-a-link/ten-links-written-to-the-floor).
**Ruled the same day (ledger AG14).** Asked *"is smallest-step the standard for what a machine
writes under a link? My pick is yes, stated as two tests: no gap, and no sentence that could be
removed"*, he answered: *"Excellent. Yes, agreed."* What that settles and what it leaves open: § 11.8.

**His words**, 2026-10-10, on the first proposal of
[alien-proofs-and-the-library.md](https://deliberus.com/docs/research/alien-proofs-and-the-library): *"all the dark matter of the
intermediate chain of reasoning/causality must be elucidated by the Deliberus graph somehow. We
must not make too-large leaps/steps, that would be irresponsible for any scientist. We must examine
and make it possible to review each step of the reasoning tree/chain/graph."* And: *"We also must
decide WHEN the machine writes its guesses and when it widens and narrows and based on what (the
subgraph? which subgraph exactly, connected to which exact claims/links?)"*. And: *"Use this new
corpus graph thingy I just built in a separate session."*

**How it was read.** The corpus graph was asked about nineteen ledger rows and seven notes
(`scripts/corpus_graph.py around …`). It returned the three readers' reports of 8 October, which
were then read in full, and they pointed at older passages that were opened in turn (§ 9).
Three counts were taken on the live graph with no model
(the script,
what it printed). Three outside sources were
read from their own texts as search extracts and are given in other words.

---

## 0. In short

1. **He has asked for this four times, and one of the four is a ruling.** On 25 August he ruled
   that the machine works out every claim's descent eagerly and shows it on contest. The proposals
   of 7 October narrowed that to *the first level eagerly, the rest on request*, and did not say
   so. § 1.
2. **Today 1 link of 1,569 has anything under it.** All 822 links the linking step drew between
   texts are bare: no pattern, no question, no reading of their bearing. § 2.
3. **A leap cannot be measured by counting the steps inside it, because that count has no place to
   stop.** It can be caught four other ways, two of them by code. § 4.1.
4. **So a leap may be left, and may not be left unmarked.** Every link says what has been found,
   written or examined under it, and the share of bare links is a published figure. § 4.2.
5. **The way down is finding first.** At every level the machine looks before it writes: on the
   map, in the two texts, in outside sources on both sides. Where it finds nothing it writes the
   level in its own words, and that sentence is a question on the link, never a finding.
   ⚠ *This point first said the machine writes one level and below it only finds and asks. He
   ruled otherwise the same day (AG6): it may and should write deeper steps, and the small tasks
   that write them are quality-controlled like the others.* § 4.3.
6. **The place for mechanism evidence already ships, on 6 links of 164.** One of the four causal
   patterns has a question about mechanism. All four should. § 4.4.
7. **Two dials must be kept apart**: how finely a step is written out, and how many cases its rule
   claims. His first demand is the first dial and his second is the second. § 3.
8. **When the machine writes, widens and narrows is a set of conditions on the graph, each with a
   stated reading set, and each write points at the record of what it read.** § 5.
9. **A rule is kept as every wording proposed for it.** Cases from texts and people push the
   narrowest standing wording wider. Counter-cases from texts and people push the widest standing
   wording narrower. The order they arrive in does not matter. § 5.3.
10. **Added 2026-10-13: a step has a floor of the same kind as a claim has.** A step is at its
    floor when it applies one stated rule once, and every doubt a reader could still have is about
    a written sentence or is one of that kind of step's standing questions. A leap is a step with
    a doubt that has nowhere to go. And a machine should not be asked how strongly a link bears
    while nothing is written under it. § 10.
11. **Added 2026-10-13: ten links were written that way, as a trial.** What comes out is the
    sentences a link silently needed, each a place to disagree. The floor needs two tests that
    pull against each other: no ordinary situation where the step's sentences hold and its end
    fails, and no sentence that could be taken away. A chain at its floor says what would have to
    be so, and does not say the link is good. One model, ten picked links, no person's reading
    yet. § 11. **He ruled the standard the same day, as those two tests** (ledger AG14; § 11.8).

---

## 1. What he has already said, and what was ruled

| When | His words | State |
|---|---|---|
| Session 9, spring 2026 | *"recursively decomposed (eventually, not instantly tho) until we aren't muddling properly separable aspects of reality that can and should be judged separately"* | **ruled** 2026-08-31 (ledger B2, *"Both blessed."*): the floor is separability, and contest is a way to spend a budget. *Eventually* is about pace ([decomposition-axes.md](https://deliberus.com/docs/research/decomposition-axes) § 4) |
| 2026-08-19 | *"I also believe in simply letting the system/LLM-prompting act like a five year old and ask 'Why?' recursively all the way down to philosophical/phenomenological bedrock, for each branch in the deliberation graph."* | his position ([taxonomy-gaps-and-the-closed-enum.md](https://deliberus.com/docs/research/taxonomy-gaps-and-the-closed-enum)) |
| 2026-08-25 | *"I want Deliberus to automatically recursively decompose all claims in each mapping-break. It should find as much research of high quality as possible and feed everything into the graph."* And: *"All unstated premises need to be clarified and scaffolded."* | **direction ruled** in [kartpaus-auto-enrichment-design.md](https://deliberus.com/docs/research/kartpaus-auto-enrichment-design): do eagerly, show on contest; surfaces present questions, never finished analysis; research on both sides; stop where nothing more could change what a reader sees. Unbuilt |
| 2026-09-29 | *"Yes."* to: review need not keep pace with a proven machine pass; depth is what compounds | **ruled** (ledger T1, a principle line): machine work built on machine work is capped by measured error |
| 2026-10-07 | *"I want to have all the implicit reasoning structure and premises be explicated and exposed and scaffolded automagically. To the extent that process can be trusted of course. This depends if we can split it up into microtasks that we can rely on deeply."* | his request; answered by proposals AD13 to AD21, unruled |
| 2026-10-10 | the words at the top of this note | his demand |

**What the October proposals did to the August ruling.** AD19 says depth comes from taking a rule
in its turn, when it recurs or is disputed, and that a chain is never written to the bottom in one
go. AD29 says any link can be written out on request, the first level eagerly. Both were written
with the ruling of 29 September in view and without the ruling of 25 August beside it. That ruling
has the machine explore the whole descent eagerly, fed by research, into a stage the default map
does not show. The two meet in § 4.3: eager and recursive stands, and what the September ruling
caps is how deep the machine may build on its own sentences, by a measure of its error that does
not exist yet (and by his ruling of 10 October, AG6, the lack of that measure does not hold the
writing back). Recurrence and dispute are an order of work. They were written as if they were the
standard.

---

## 2. What is under a link today

Counted on the live graph, 2026-10-10, for every live support or attack link between claims taken
from texts or written by people.

| | Links |
|---|---|
| All | 1,569 |
| Written by the linking step, between two texts | 822 |
| Written at extraction, inside one text | 667 |
| Carrying a pattern of argument, which is what gives a link standing questions | 639 (none of the 822) |
| With a relevance claim (a person's argument about how much the link bears) | 0 |
| With a machine's reading of its bearing | 0 |
| With a standing question whose answer anybody has touched | 1 |
| **With anything at all under it** | **1** |
| Support links whose middle is already on the map, as a path of two support links | 104 (74 of them drawn by the linking step) |
| Causal and sign links | 164 |
| ... whose pattern has a question about mechanism | 6 |

**Read plainly.** The arrows are bare. A link the linking step drew moves no claim's strength,
since a machine's guess is presumed to bear nothing until it is read or argued
(`deliberus/relevance.py`). On a map it is drawn like any other link.

*Added the same evening, from a reader's finding checked in the code:* the machine reader of a
link's bearing that is built (`deliberus/relevance_judge.py`) selects only links that carry a
pattern and are not marked unconfirmed, and the linking step's links carry no pattern and are
marked unconfirmed. So that reader passes over all 822, and today the only way one of them comes to
count is a person arguing its bearing.

---

## 3. Two dials that must be kept apart

**How finely a step is written out, and how many cases its generalizations, are different things.**
The philosophers of mechanism say so about scientific explanations: how much detail a description
of a mechanism includes is one matter, and the range of cases it covers is another (Machamer,
Darden and Craver 2000). A description can be very detailed and narrow, or coarse and wide.

| Dial | His demand | What turns it | § |
|---|---|---|---|
| Detail: how finely the step from one claim to the next is written | *no too-large leaps; review each step* | finding and writing what lies between | 4 |
| Reach: how many cases the general sentence under a step claims | *when it widens and narrows, and based on what* | cases, counter-cases and mechanism | 5 |

The first proposal of this morning ([alien-proofs-and-the-library.md](https://deliberus.com/docs/research/alien-proofs-and-the-library)
§ 4.6) was about reach only. His answer was about detail. Mechanism joins them, because it does
work on both dials: it is the fine-grained chain, and it says how far a rule can be carried (§ 4.4).

---

## 4. Detail: no leap left unmarked

### 4.1 What a too-large leap is, in terms that can be checked

**Counting the steps inside a link does not work.** On 7 October a model asked what else must be
true listed two or three further claims on nearly every link, the one-step links included, and an
optional middle was filled in on 27 of 45 links. How many claims one finds between two others
depends on how finely one cuts ([how-far-a-premise-is-from-its-claim.md](https://deliberus.com/docs/research/how-far-a-premise-is-from-its-claim)
§ 3a). A grade of distance on every link was considered and dropped: the model and the hand
reading agreed on 5 of 30.

**Four things can be checked instead.**

| Sign of a leap | Checked by | Measured |
|---|---|---|
| The map already holds a claim between the two | code: a path of two support links between the same claims | 104 links today |
| The two claims come from texts of different debates | code, once a source records its debate (AD3, open) | on 7 October no such link read as one step (0 of 9) |
| Written out, the step does not carry: a reader who is not told a link was drawn cannot get from the written sentences to the second claim, or gets there without the first claim | the blind reader of 7 October | of 30: 6 could not be written out, 5 were written around the link, 2 unsettled |
| A causal or sign link has no answer to *how* or to *what else* | the link's own standing questions | 0 answered on 164 |

**A leap is too large when one of these holds.** Otherwise the link stands as one step for now,
with its questions open under it.

### 4.2 A leap may be left. It may not be left unmarked, and the machine draws none bare

**What the 25 August ruling keeps hidden is the machine's analysis. It does not ask the map to hide
that an arrow is a guess.** Untouched machine structure shown as what it is has been the blessed
default since 2026-08-31. So:

- **Every link shows its state**: nothing under it; something found; something written by a
  machine; something a person examined.
- **A link a machine drew with nothing under it is shown as a proposal**, in a different line from
  a link a text states. It still exists, and it still weighs nothing.
- **A support link whose middle is on the map shows that middle.** No model is needed, and it is
  the cheapest first step: 104 links.
- **The share of links with nothing under them is a published figure**, beside the count of links.
  Today it is 1,568 of 1,569.

### 4.3 The way down is finding

**Each level under a link is filled the cheapest sound way first.**

| Way | What it is | Who | What it may weigh |
|---|---|---|---|
| Found on the map | a claim that already sits between the two; a claim of either text that states a sentence of the step | code, and a model that points while code checks the claim exists | what any link between claims from texts weighs |
| Found in a source | for a causal or sign step, what explains it and what rivals it, fetched on both sides, each as a located passage | the research step of 25 August, unbuilt | as a claim said by its author, marked as fetched by a machine |
| Made | the machine's own sentence: what ties the case to a rule, and the rule | the writer of 7 October | nothing, until a text states it or a person takes it up (AD17) |
| Asked | where nothing is found and nothing could be written that passes its checks: the question itself, with a move beside it | nobody yet | nothing; it is an invitation |

**What compounds is the third row.** The ruling of 29 September is that machine work built on
machine work compounds error. A found sentence stands as far from its text as the reading that
took the claim out of it and the pointing that found it, however deep in a chain it sits. A made
sentence under a made sentence adds a step each time.

⚠ **Corrected 2026-10-10, on his ruling of that day (ledger AG6).** This paragraph went on: *the
machine makes a further sentence on top of one of its own only as deep as its measured error
allows, and since no error rate has been measured, today that is one made level.* Asked whether
the machine may write deeper steps itself or should only find and ask, he answered: *"It may and
should write deeper steps. But the microtasks in charge of doing so need to be quality-controlled,
just like the other microtasks that are in play in Deliberus."* So an unmeasured rate does not bar
deeper writing. It obliges the measuring, and until there is a measure every made sentence carries
how many made sentences it stands on, weighs nothing and is read by nothing but the descent itself.
The controls, level by level, and a first trial of the second level:
[quality-control-for-deeper-steps.md](https://deliberus.com/docs/research/quality-control-for-deeper-steps).

**Recursion needs nothing new.** A found claim is an ordinary claim. The links into it carry
patterns, the patterns carry questions, and each of those can be answered in the same four ways.
This is the self-similar principle of April, and it is why the same act serves at every level.

**Where a chain ends.** In one of three things, and none is set by the machine:

- a located contact with the world: a passage in an identified source, a measurement, an
  observation, an utterance. It can be re-examined and it is not a smaller claim (ledger Q2, open);
- a resting place that is read from how the claims currently stand, with its date (ruled
  2026-09-15: read, never set);
- a marked gap with its question.

AD29 said a chain *ends in a named kind of stop*. The readers of 8 October found that this meets
the ruling of 15 September, and the wording here replaces it.

**His squirrel, by hand, as an illustration.** No source was opened for the biology.

- The link: *the squirrel smells of decomposition*, so *the squirrel is dead*. A step from a sign.
- Under it, in his own sentence of 2011: *dead squirrels smell of decomposition*. And the question
  a sign leaves open: what else would make that smell here.
- Under his sentence, the chain a biology text would supply: the animal dies; its defences stop;
  bacteria spread and break the tissue down; what they release is what is smelled. Four causal
  steps, each a claim somebody can point at, each with a source once one is fetched.
- Under the open question: a live squirrel that has rolled in something rotting; food rotting
  nearby. Each is a rival, and the chain above is what says which rivals are possible.

### 4.4 Where mechanism evidence goes

**It goes under the question *how*, and that question exists on one pattern of four.**

| Pattern | Its standing questions today | Links |
|---|---|---|
| cause to effect | is the generalization well supported; is the cause present; could something prevent the effect | 113 |
| sign | is the sign reliable; could something else explain it | 37 |
| correlation to cause | confounders; order in time; dose and response | 8 |
| effect to cause | other causes; base rate; **is there a plausible mechanism** | 6 |

All but one of these questions (whether the cause is present) are sorted in code as bearing on the
link's connection, which is the second factor of the ruling of 28 September. So an answer to *how*
moves how much the link bears.

**Proposed: every causal and sign link carries the question how.** Its answer is the chain of § 4.3.
The evidence note already proposes mechanism evidence as its own stream beside evidence from cases
(ledger Q8, open), and this is where that stream lands.

**A mechanism a machine writes is a guess at how it could work.** The philosophers of mechanism
separate a sketch, which has gaps where nobody yet knows what happens, from a filled description,
and a description of how something could work from one of how it does (Machamer, Darden and Craver
2000; the Stanford Encyclopedia's entry on mechanisms). Words like *causes* and *leads to* often
hold the place of a stage nobody has described. So a made chain is shown as questions, and only a
found chain counts as evidence.

**Mechanism also sets reach.** A rule holds as far as its mechanism operates. That is what the
evidence note's question about carrying a finding to a new case asks: is the causal structure the
same there, and are the supporting factors present (ledger Q11, open).

### 4.5 Shown so that each step can be reviewed

**Levels, opened one at a time.** Lamport's method for writing proofs is the nearest practice
(*How to Write a 21st Century Proof*, 2012). Every step has its own justification one level down.
A reader opens as many levels as they need and no more. He reports that detail added at lower
levels makes a proof easier to read where the same detail in running prose makes it harder, that a
level reads best at about four to ten steps, and that the way to find the gaps is to imagine a
child beside you asking why at every assertion. That is the founder's sentence of 19 August.

What that means here:

- **Each sentence under a link is a question with a move beside it**: dispute it; it is stated
  here; why (AD17, and the principle that no gap is shown without a move).
- **A level is kept small by the reader and never by the writer.** On 7 October the writer wrote
  3.6 added sentences a step where the blind reader needed 1.2. What the reader does not need is
  left out.
- **A sentence under one link does not lean silently on a sentence under another.** It points, or
  it stands alone. Lamport's rule that a step may use only what stands above it is the same guard.
- **A demand to open a step carries its reason.** A bare demand repeated without end is a way of
  stalling (ledger Q2, open).

### 4.6 What the arithmetic must not do

**Today it pays for the leap, on a link a text or a person drew.** Run through the strength code
on 8 October, a bare link gave its conclusion 0.519, and a link with its middle claim written in as
a chain of two arrows gave 0.500
([the-squirrel-and-the-strength-calculus.md](https://deliberus.com/docs/research/the-squirrel-and-the-strength-calculus) § 3). If
writing the middle lowers a conclusion, nobody will write it. *(Scoped the same evening: 0.519 is
for a link presumed to bear half, which is what a text's or a person's link is presumed. A link
the machine drew is presumed to bear nothing, so nothing written under it can lower it.)*

**That is why what is written under a link sits under the link's relevance claim and does not
replace the arrow** (AD22, and § 5 of that note). The direct link stays. Whether an examined
interior may also raise a link is the open question of the lift, and it is his
([weakest-link-arithmetic-and-the-merge-hunch.md](https://deliberus.com/docs/research/weakest-link-arithmetic-and-the-merge-hunch)
§ 9d). The test to hold any answer to was written on 8 October: the same weight however many
sentences a step is written in.

---

## 5. Reach: when the machine writes, widens and narrows, and on what

### 5.1 One rule for when

**Eagerly, into the draft stage. Shown on contest, as questions. Made depth counted on every
sentence, and capped by measured error once there is a measure; found depth not. Stopped where
nothing more could change what a reader sees.** Each clause is an earlier ruling or proposal:
25 August, 25 August, 29 September with his ruling of 10 October (AG6), 25 August.

⚠ *2026-10-10: the third clause first read "made depth capped by measured error", which with no
measure meant one level. And the last clause is weaker than it looks: measured that evening, the
stop as built prices 595 of 1,198 open questions on unexamined claims as worth asking, and it has
nothing to read under the 930 links that carry no pattern
([quality-control-for-deeper-steps.md](https://deliberus.com/docs/research/quality-control-for-deeper-steps) § 4.7).*

### 5.2 The acts, and exactly what each reads

**Two reading sets, named so the table can be short.**

- **The link's neighbourhood**: the two claims and the passages they were taken from; the link's
  kind, pattern and writer; every other live link into the second claim (its other reasons and its
  objections); whatever already sits under the link.
- **The rule's record**: every wording proposed for the rule; every link resting on it, with who
  drew it; the cases filed under it (84 links of the pattern *example* filed a case under a general
  claim when counted on 8 October); the claims that say why it holds; the cases that break it and the exceptions.

| Act | Fires when | Reads | Writes |
|---|---|---|---|
| Show the middle on the map | a support link, and a claim with support links from its first claim and to its second | the three claims and three links | pointers under the link, marked found by code |
| Write the first level | a link with nothing under it. Order: links the machine drew between texts; then links inside a text; a person's own link only after the person | the link's neighbourhood; the claims of the two texts; the nearest stored rule wordings | the step in the form its shape asks for, or *cannot be written*; a pointer where a text states a sentence |
| Answer a text's own questions | a link written at extraction whose pattern's questions have no answer | the link, the templates, the passage around both claims | tentative answers that point at the source's own sentences |
| Fetch what explains and what rivals | a causal or sign link with no answer to *how* or *what else*, where an answer could change what a reader sees | the link, the question, the two claims | located claims from outside sources, on both sides |
| Go one level down | a sentence under a link is disputed with a reason, or recurs under three or more links, or the stopping rule picks it | the sentence alone, with what is found for it; never how the sentence was written or checked | found first; where nothing is found, made in the form its kind of ground asks for, counted and checked ([quality-control-for-deeper-steps.md](https://deliberus.com/docs/research/quality-control-for-deeper-steps) § 4) |
| Propose a rule over a group | two or more links of one shape, from at least two authors, whose needs a reader judges alike in a stated respect | those links and their steps; stored rule wordings | one wording as a guess, with the respect of likeness named |
| Widen | a link a text or a person drew needs the rule, and the narrowest standing wording does not cover its case | the rule's record and the new link | a wider wording, added; the earlier one stays |
| Narrow | a case that breaks the widest standing wording is found in a text or brought by a person | the rule's record and the case | the wording marked broken, with the case; a narrower wording or an exception, added; every link under the broken part queued for reading again |
| Retire the machine's own link | a link the machine drew, confirmed by nobody, whose step could not be written or was written around it | the link and its step | the link superseded and kept visible, or redrawn as the chain it is (ruled 2026-09-13) |
| Read again | anything a recorded judgment read has since been superseded, recut or reworded | that judgment's own inputs | a new judgment; the old one stays |

The numbers in the table (two links, two authors, three links) are starting values to be set by
use.

**Whose steps.** Links the machine drew: always, since for them showing the work is the only way
to count. A text's own step: by tentative answers from the source, offered for correction. A
person's own step: the person is asked first, and the machine's guess is shown second. A claim
about a person's own body, spirit or sacred commitments: nothing uninvited (the carve of
25 August, and the consent and timing that the ruling on the sacred kept the same day).

**Never by the writer alone.** A case against a rule counts when it was found in a text or brought
by a person. A machine that drew the link, wrote the rule, imagined the case against it and checked
the step is one witness asked four times. Its imagined case becomes a question.

### 5.3 A rule is kept as every wording proposed for it

**The walkthrough of 8 October gave the picture: a rule you can open like a cupboard, with what
prompted it on the left and what failed to break it on the right.** This makes the cupboard a
record.

- Every wording proposed for a rule is kept, with who proposed it.
- **A wording is too narrow** when a link that a text or a person drew needs the rule and the
  wording does not cover its case.
- **A wording is broken** when a case found in a text or brought by a person falls under it and
  the step fails there.
- **Of the wordings that are neither, the map shows two**: the narrowest and the widest. A reader
  sees how much room is left between them.

**Cases move the first and counter-cases move the second.** A new link pushes the narrowest
standing wording just wide enough to cover it. A counter-case pushes the widest standing wording
just narrow enough to exclude it. Mechanism evidence says how far the first may be carried without
a case.

**The outside form is Mitchell's version spaces** (1977): keep every candidate rule that fits
the cases so far, represented by its most specific and most general members, and let each new case
remove the candidates it contradicts. Two properties carry over. The result does not depend on the
order in which cases arrive, which is the property ledger T4 asks of the whole graph. And the
method does not commit to one best rule, which is AD25's *rules in the plural* with a shape.

**What the gap means.** Where the narrowest and the widest standing wordings are far apart, the
cases have not settled how far the rule reaches, and that is where a new case or a mechanism is
worth most. Where they meet, the rule is hard to vary, which is the corpus's own test of a good
explanation ([depth.md](../depth.md)).

**His drawing of 2013, by hand.** The case: *it will save companies money to fire workers*. The
rule as he drew it: *companies will fire workers if it saves them money*. A link somebody draws
about a town council laying off staff to save money needs the rule, and the wording does not cover
a council: the narrow wording widens to *employers*. A case somebody brings of a firm that kept its
staff through a slump although firing would have saved money breaks *any employer, whenever it
saves money*: the wide wording gains *unless dismissal costs it more in other ways*. Why saving
money leads to firing (owners press for profit, and dismissal is allowed) says where the rule
cannot go: not to a firm its workers own. The council and the firm are invented for this note.

**For a sign there is no rule to widen.** The same record serves the law that runs from the thing
to its sign (*dead squirrels smell of decomposition*), and rivals attach to the link's question
*what else*, never to the law.

**Limits.** Narrower and wider need a ladder of kinds (squirrel, rodent, animal), and the machine's
ladder is everyone's average. Mitchell's method is known to fail when the cases contradict each
other, and here they will. So the record keeps a broken wording with the case that broke it and
does not delete it, and a contested case is a claim like any other.

### 5.4 What each guess was based on

**Every model call has been written down since 2026-10-06**, with its instructions and its inputs
(`deliberus/judgments.py`; the founder: *"Yes build it."*). The design's later step is the number
of that record on each claim and link a machine wrote. With it, *based on what* has an exact
answer for every guess: the texts its record lists. And *read again* in § 5.2 is a query: which
recorded judgments read something that has since changed.

---

## 6. What this changes in the earlier proposals

| Proposal | As written | As it stands after this note |
|---|---|---|
| AD19 | depth by taking a rule in its turn; never to the bottom in one go | the order of work for *made* sentences. Finding goes down without that limit, and the standard is his: nothing separable stays bundled. *No chain in one go* stands as a control: one level to a call (ruled direction AG6; controls AG7 to AG11) |
| AD29 | any link can be written out on request, the first level eagerly; each chain ends in a named kind of stop | eagerly at every level, found first and made where nothing is found; made depth counted, checked and, once measured, capped; a chain ends in a located contact, a dated reading or a marked gap |
| AF1 | the machine's sentence starts narrow, widens as far as a mechanism reaches, narrows at each case that breaks it | kept, with its form given in § 5.3: every wording stored, two shown |
| AD3 | across debates the step proposes and does not draw | folded into § 4.2: any machine link with nothing under it is shown as a proposal |

---

## 7. Proposals (ledger Arc AG; unruled, except AG6)

| # | Proposal | § |
|---|---|---|
| AG1 | **A leap may be left; it may not be left unmarked.** Every link shows what has been found, written or examined under it; a link a machine drew with nothing under it is shown as a proposal; a support link whose middle is on the map shows that middle; the share of bare links is published. | 4.1, 4.2 |
| AG2 | **The way down is finding first.** At every level the machine looks before it writes, and what it writes where it finds nothing is a question on the link. A chain ends in a located contact with the world, a dated reading, or a marked gap. *(First written with: below its first level the machine only finds and asks. Withdrawn by AG6.)* | 4.3 |
| AG6 | **Ruled 2026-10-10**: *"It may and should write deeper steps. But the microtasks in charge of doing so need to be quality-controlled, just like the other microtasks that are in play in Deliberus."* What that control is, is proposed in rows AG7 to AG11: [quality-control-for-deeper-steps.md](https://deliberus.com/docs/research/quality-control-for-deeper-steps). | 4.3 |
| AG3 | **Every causal and sign link carries the question how**, and its answer is a chain of located claims, each with the same questions. A mechanism a machine writes is shown as questions. | 4.4 |
| AG4 | **A rule a machine proposes is kept as every wording proposed for it**, with the narrowest that covers the links texts and people drew and the widest that no found case has broken. | 5.3 |
| AG5 | **The pass that writes under links acts on conditions of the graph, each with a stated reading set, and every write carries the number of its recorded judgment.** Whose steps it may write under is part of it. | 5.1, 5.2, 5.4 |

---

## 8. What this does not settle, and what could go wrong

- **More steps are not more safety.** A long chain of steps that each look sound can hide an error
  that nobody can locate. The threat model has held this since July, and its named guard is that a
  decomposition come out the same when it is made again. On 7 October, 12 of 24 links had two
  different sets of sentences that were each enough, which the corpus reads both as several
  arguments and as a warning.
- **One family of models all the way down.** Hence the rule that cases, counter-cases and
  mechanisms count when found in a text or brought by a person.
- **No person has read a written-out step.** By the principle of 2026-10-06 a person reads a pass
  before anyone proves how often it is wrong. Everything measured here is a model reading a model.
- **Writing the unsaid is not neutral.** Some things are left unsaid on purpose. A written rule is
  offered and never put in an author's mouth.
- **Cost.** Seventeen calls a link on 7 October. The four ways of § 4.3 are ordered cheapest first
  for that reason, and the first needs no model.
- **A mechanism can be a story.** The record of what was found, and where, is what separates one
  from the other.
- **The lift is open**, and until it is ruled an examined step can lower a link and can hardly
  raise it.

---

## 9. What was read, and how far

**In the corpus, this session.** In full: [how-far-a-premise-is-from-its-claim.md](https://deliberus.com/docs/research/how-far-a-premise-is-from-its-claim);
the walkthrough of 8 October ([what our own notes already knew](https://deliberus.com/docs/listening/2026-10-08-what-our-own-notes-already-knew));
the three readers' reports of 8 October in `what-a-rule-rests-on/`;
[kartpaus-auto-enrichment-design.md](https://deliberus.com/docs/research/kartpaus-auto-enrichment-design). In the sections cited:
[writing-out-the-unwritten.md](writing-out-the-unwritten.md) § 0, § 6, § 7, § 9, § 10;
[philosophy-of-the-unwritten-step.md](https://deliberus.com/docs/research/philosophy-of-the-unwritten-step) § 4, § 5, § 6;
[the-squirrel-and-the-strength-calculus.md](https://deliberus.com/docs/research/the-squirrel-and-the-strength-calculus) § 0 to § 6;
[what-a-rule-rests-on.md](https://deliberus.com/docs/research/what-a-rule-rests-on) § 0, § 6; [decomposition-axes.md](https://deliberus.com/docs/research/decomposition-axes)
§ 3, § 4; [what-counts-as-evidence.md](https://deliberus.com/docs/research/what-counts-as-evidence), the passages on mechanism,
on a reasonable challenge and on carrying a finding to a new case;
[proving-a-pass-reliable.md](https://deliberus.com/docs/research/proving-a-pass-reliable) § 1;
[relevance-and-the-two-factors.md](https://deliberus.com/docs/research/relevance-and-the-two-factors) § 0;
[storing-the-record-of-machine-judgments.md](https://deliberus.com/docs/research/storing-the-record-of-machine-judgments) § 7a.
Not opened: [what-a-link-rests-on.md](https://deliberus.com/docs/research/what-a-link-rests-on), which is known here through the
notes that build on it.

**In the code.** `deliberus/relevance.py`, `deliberus/relevance_judge.py` (its header),
`deliberus/latent_questions.py`, `deliberus/extraction/schemes.py` (the causal patterns and the
table that sorts each question), the route that argues a link's relevance in `deliberus/api.py`,
and the header of `deliberus/judgments.py`.

**Outside, on 2026-10-10, as search extracts from the works themselves. Verify before citing
outward.**

| Source | Read | Used for |
|---|---|---|
| Lamport, *How to Write a 21st Century Proof* (Journal of Fixed Point Theory and Applications, 2012), and his *Making Math More Rigorous* | long extracts of both | § 4.5 |
| Machamer, Darden and Craver, *Thinking about Mechanisms* (Philosophy of Science, 2000); Stanford Encyclopedia of Philosophy, *Mechanisms in Science* | extracts of § 5 of the paper and of the entry | § 3, § 4.4 |
| Mitchell, *Version Spaces: A Candidate Elimination Approach to Rule Learning* (IJCAI 1977), with two later papers that restate the method | abstract and extracts | § 5.3 |

---

## 10. The floor of a step, and what is left on a link (2026-10-13)

**His words**, 2026-10-13. A session had told him that four models agree on whether a reason bears
on a claim and disagree on *how strongly*.

> *"Isn't that the same thing as relevance? If the reason is true then we're pretending it has 100%
> strength/truth-value, right? So what then remains in the epistemic calculus except relevance?
> Which can be fluid/scalar I guess. Maybe this confusion is the reason your test with the four
> models ended up in chaotic disagreement?"*

> *"I think I am having an important insight: I want each deep step scaffolded/created from each
> link to be the smallest step/inference possible, such that each step can be addressed and
> challenged in itself. This feels important, so we don't make inferential leaps that are
> irresponsibly large. The separability floor for splitting seems to me horizontally analogous to
> the floor of each inference we can split from the link chain vertically here. Does that make
> sense?"*

**Status.** The words are his, and he asked whether they make sense. Nothing in this section is
ruled. The reading is Claude's. No model was run for it, and the two worked examples are by hand.

### 10.1 Yes: *how strongly* is relevance

**The rule he ruled on 28 September has two factors**: how well a reason itself stands, times how
much it bears on the claim if it stands (ledger Q33). Suppose the reason true and the first factor
is at its top. What is left on that link is the second, which the corpus calls relevance. *Does it
bear at all* is that factor's gate. *How strongly* is its degree. The session had used three
wordings for one thing.

**What else is in the calculus once a reason is supposed true.** On the one link, only which way it
points. Across a claim's links: how several reasons count together
([the-squirrel-and-the-strength-calculus.md](https://deliberus.com/docs/research/the-squirrel-and-the-strength-calculus) § 2),
whether together they are enough (the lift, open), where a claim starts before anything is
examined (ledger Q35 and Q36, open), and what a failed reason does (ruled for now on 30 September:
nothing, unless somebody argues that it counts against).

**And the one word, as a number, covers at least three.**

| | Asks | |
|---|---|---|
| Gain | how much likelier is the claim with the reason than without it | needs two numbers, one for each case |
| Enough | would the reason settle the claim by itself | one number |
| Need | how much is lost if the reason fails | a precondition is weak as a gain and strong as a need: 0.78 with it and 0.02 without, on one link both machine readers had called weak ([jev-and-the-judgement-layer.md](https://deliberus.com/docs/research/jev-and-the-judgement-layer) § 6e) |

**He was here in 2011.** *"I've decided to skip the relevance metric. It seemed redundant, since
the validity metric should encapsulate all we need anyway. If an argument is valid, it is
automatically relevant. Right?"* (18 December 2011, recorded in
[writing-out-the-unwritten.md](writing-out-the-unwritten.md) § 1). Today's question is the same
thought from the other end: if truth is granted and the step is written out in full, what is there
left for a separate number to say?

### 10.2 Did that confusion cause the disagreement? It fits what was measured, and no run has tested it

**What the four models were asked** (the judge's own prompt, `deliberus/relevance_judge.py`): a
gate, a direction, and one of five steps: *settles*, *strong (a strong reason, though others
matter)*, *moderate (a real reason among several)*, *weak*, *marginal (barely moves it)*.

- **The scale mixes the three numbers.** Its top step is about *enough*. Its bottom steps are about
  *gain*. Its middle steps compare the reason with the claim's other reasons, and the prompt shows
  the reader no other reasons, so each reader supplies its own.
- **What was measured on those twelve links** ([whose-tokens-pay-for-mapping.md](https://deliberus.com/docs/research/whose-tokens-pay-for-mapping)
  § 3e): the gate came back as stored on 11 or 12 of 12 from every model, the direction on 10 to
  12, the step on 4 to 6, and one model answered *strong* twelve times.
- **The September review said the same of the prompt before any second model was tried**: it
  measures direct change and whether the reason would be enough, where the ruled rule needs the
  gain ([relevance-and-the-two-factors.md](https://deliberus.com/docs/research/relevance-and-the-two-factors) § 6).
- **One reader was asked the other way**, for two likelihoods, with the reason and without it. The
  difference had the filed sign on 10 of 12. The unsteady side was the one that supposes the reason
  false. No second model was asked that way, so whether that form reads the same across models is
  not known.

**So his suspicion has the record behind it, and it is a reading of earlier measurements.** The run
that would test it has not been made: the same twelve links, the same four models, the degree asked
as the two likelihoods. It needs the prepaid router account, a few tens of cents, and is his to
ask for.

**There is a second cause, and it is his second point.** A bare link has no step written under it.
On 7 October a model asked what else must be true named two or three further claims on nearly
every link, and 12 of 24 links had two different sets of sentences that were each enough (§ 8). A
reader asked how far such a link carries first fills in a chain of its own and then rates that
chain. Two readers rate two chains. A degree asked of an unwritten leap has no one thing to be a
reading of.

**His 2013 board shows the trap from the other side.** One drawing writes a second premise under
the arrow, *"Om lärare ofta är arga, är de arga"*, and gives it 0.9. That sentence says only what
the arrow said, so the 0.9 is the relevance number moved to a new place, and nothing has been cut
([writing-out-the-unwritten.md](writing-out-the-unwritten.md) § 1). His other drawing writes a rule
and a fact about the case, which is a cut. The test in § 10.3 tells the two apart.

### 10.3 The same floor, in the other direction

**His analogy holds, and it can be carried through line by line.** *Across* is his horizontal, the
parts of one claim. *Down* is his vertical, the steps inside one link.

| | Splitting a claim (across) | Writing out a link (down) |
|---|---|---|
| The floor | nothing separable is still bundled (ruled, ledger B2) | no step holds a doubt that has no place of its own |
| The test of a seam | could a reader affirm one part and deny another? | could a reader grant the first claim and the written rule and still doubt the second claim? |
| Nothing lost | the parts together say what the claim said | a reader given only the written sentences reaches the second claim (the blind reader of 7 October) |
| Nothing added | no part says more than its claim asserts | every written sentence is needed, the first claim included |
| The count does not pay | three parts and twelve score the same (ruled 2026-08-31) | the same weight however finely a step is cut: written 8 October and **not met** (§ 4.6) |
| No last bottom | nothing is permanently atomic | every rule can be asked why, and a step rests until somebody asks with a reason |
| The wrong cut | a cut through a concept, which is an argument filed as a split | a step written around the link, which is the second claim said over in general form (5 of 30 on 7 October) |

**His own criterion already covers both.** His sentence from the spring, which B2 ruled, speaks of
*"properly separable aspects of reality that can and should be judged separately"*. It does not
say parts of a claim. A leap bundles inferences that can and should be judged separately. Ledger
AG2 had borrowed B2 for the way down on 10 October, as Claude's reading. Today he states it for
links himself.

**And what the two directions share is a line already in the canon**: machine work is judged by
whether it gives a reader more places to disagree. A bundled claim hides a place to disagree inside
a sentence. A leap hides one inside an arrow.

**A definition that follows.** *A step is at its floor when it applies one stated rule, once, to
one stated case, and every doubt a reader could still have is either about a written sentence or
is one of the standing questions of that kind of step.* A leap is a step with a doubt that has
nowhere to go. **RULED 2026-10-14 as the floor's third clause**, so the two tests of AG14 reach the
smallest step and not only a complete argument (founder: *"Yes that's good too, that's what I want."*).

**This is sharper than § 4.1**, which could only list four signs that a link is too large. It also
finds the next cut without counting: ask a second reader for a reason to doubt the conclusion that
is no doubt about anything written. What that reader names is the missing sentence. This is the
way by refutation of [philosophy-of-the-unwritten-step.md](https://deliberus.com/docs/research/philosophy-of-the-unwritten-step)
§ 10, used as the test of the floor. The floor is reached, for now, when the second reader finds
nothing new. It is reopened when somebody does.

**By hand: his squirrel of 2011 is already at its floor.** *The squirrel smells of decomposition*
is the case, and a doubt about it is a doubt about that sentence. *Dead squirrels smell of
decomposition* is the rule, and a doubt about it is a doubt about that sentence. The step is from
a sign, and a sign's standing question is *what else would make it smell so*: a live squirrel that
has rolled in carrion. Every doubt has a place. In the same comment of 29 August 2011 he asked
whether premises *"have to be deconstructed/reduced so that what remains is one most proximal set
of premises on which the inference is made"*, and answered *"Leaning towards no. But I'm sleepy."*
The example he gave was such a set.

**By hand: one live link that is a leap.** *In expected-value reasoning, tiny probabilities
multiplied by astronomical value can dominate every other consideration*, filed against *a
sufficiently large expected future value can override the competing claims of people alive today*.
Three models read the first as a reason for the second and one read it as filed
([jev-and-the-judgement-layer.md](https://deliberus.com/docs/research/jev-and-the-judgement-layer) § 6e). The doubt with nowhere to
go: is that domination a fault? Cut, the arrow is two steps with one written sentence between
them: *a way of reasoning that lets a tiny probability outweigh everything cannot be trusted where
it does so*, and *the claim about future value rests on that way of reasoning exactly there*. The
first of those is a claim of value that people dispute in the open. Once it is written, nobody has
to say how strongly the arrow bears, and the models' split has become a sentence anyone can
attack. Both examples are illustrations by one reader and no result.

### 10.4 What *smallest* has to answer

**The corrected reading of 7 October stands.** That evening's note said that once a step is written
in full, whether it bears *has become whether its written premises are true*, and withdrew it the
same night as too quick: a complete step can still fail to pass support on, a rule's standing is
not the link's strength, and a generic rule's list of *unless* is open
([philosophy-of-the-unwritten-step.md](https://deliberus.com/docs/research/philosophy-of-the-unwritten-step) § 9). So cutting to
the floor moves the doubt to where it can be addressed. It does not make the degree vanish. For a
step from a sign, from a like case, or from cases to a rule, a degree belongs to the step by its
nature, and at the floor it is held by the rule and by the standing questions, both of which can be
argued and given evidence.

1. **There is no smallest by count, and no last bottom.** How many claims lie between two others
   depends on how finely one cuts (§ 4.1), and a rule written in as one more premise needs a rule
   in its turn (Carroll's regress, [philosophy-of-the-unwritten-step.md](https://deliberus.com/docs/research/philosophy-of-the-unwritten-step)
   § 3; ⚠ 21 October: the regress is of the step written as a premise, not of a stated rule, [retrofitting-the-reasons-channel.md](https://deliberus.com/docs/research/retrofitting-the-reasons-channel) § 9). So *smallest* is a test and never a size, as the floor for splitting is separability and
   never an atom. His lean of 2011 may have been this: reduction with no end. The floor as defined
   in § 10.3 has an end for now.
2. **The arithmetic has to stop paying for the leap.** His analogy predicts the answer the August
   ruling gave across: the count must not matter, so the steps of one chain are things the step
   requires, and the weakest governs. That rule came from linked premises to begin with
   ([the-squirrel-and-the-strength-calculus.md](https://deliberus.com/docs/research/the-squirrel-and-the-strength-calculus) § 0).
   Run on the code on 8 October, steps drawn as required parts under the link are safe and nearly
   silent. What they cannot yet do is raise a link whose every step is established, which is the
   open question of the lift. His to choose.
3. **A chain can be sound at every step and wrong as a whole.** The threat model has held this
   since July. Support passes along a chain only where the middle claim screens the first off from
   the last ([philosophy-of-the-unwritten-step.md](https://deliberus.com/docs/research/philosophy-of-the-unwritten-step) § 7). So
   the direct link stays, the chain sits under it (§ 4.6), and what
   a machine makes on top of its own sentences is counted and checked
   ([quality-control-for-deeper-steps.md](https://deliberus.com/docs/research/quality-control-for-deeper-steps)).
4. **Smallest is where the writing ends, never what the map shows.** A level reads best at four to
   ten steps (§ 4.5), and the map opens on about ten boxes. The floor is the bottom of what a
   reader can open.
5. **Whose the steps are differs between the two directions.** A text that asserts a bundle asserts
   each part, so a split writes what was found. A text that draws a link is committed to some
   licence for it, and to no particular chain. Most steps under a link are made, which is why a
   machine's sentence there is a draft that moves no strength (ruled and built, ledger AG12), while
   a clean split writes.
6. **One link can have several chains that are each enough** (12 of 24 on 7 October). The floor is
   a property of a route, and a link may keep more than one.
7. **Cost.** Seventeen calls a link on 7 October, before any cutting to the floor.

### 10.5 What it changes in the proposals (all unruled)

| Proposal | As it stood | With his words of today |
|---|---|---|
| AG1 | a leap may be left, and may not be left unmarked | stands for a link nobody has written under. What is written under a link is written to the floor |
| AG2 | the standard for the way down is B2, borrowed by Claude | the same standard, now in his own words for links. Still his to rule |
| AG5 | *write the first level*; *go one level down* when a sentence is disputed, recurs, or the stopping rule picks it | those are the pace. The target is the floor, and one more condition fires a level: a second reader names a doubt with nowhere to go |
| The machine reader of a link's bearing (the proposed tier of Q33; ledger W5, AD7, AD17) | Q33 has it write a confident reading; AD7 and AD17 say no machine reading may weigh a link | a third position: its yes or no and its direction, which read the same on four models, may count. Its degree is not asked of a link with nothing written under it. The degree is read from what is written |

**Two trials would test this.** The first is the run of § 10.2, and it is not run. The second was to
write the thirty links of 7 October to the floor, on the plan engine and into no graph, for him to
read, and then put the yes or no on each small step to more than one model. **Ten of the thirty
were written the same day, on his word: § 11.** More than one model was not tried.

### 10.6 What was read for this section

In full or in the sections cited, this day: this note; [writing-out-the-unwritten.md](writing-out-the-unwritten.md)
§ 1; [philosophy-of-the-unwritten-step.md](https://deliberus.com/docs/research/philosophy-of-the-unwritten-step) § 2 to § 4, § 9,
§ 10; [the-squirrel-and-the-strength-calculus.md](https://deliberus.com/docs/research/the-squirrel-and-the-strength-calculus) § 0 to
§ 3; [relevance-and-the-two-factors.md](https://deliberus.com/docs/research/relevance-and-the-two-factors) § 0 to § 2, § 6;
[whose-tokens-pay-for-mapping.md](https://deliberus.com/docs/research/whose-tokens-pay-for-mapping) § 3e;
[jev-and-the-judgement-layer.md](https://deliberus.com/docs/research/jev-and-the-judgement-layer) § 6e; the depth page's sections on
the descent and on what lies under a link; ledger rows AG1 to AG5, AD23 and B2; and the judge's
prompt in `deliberus/relevance_judge.py`. The corpus graph was searched for the analogy and
returned no note that states it. On 8 October his question had joined the two directions at the
arithmetic ([the-squirrel-and-the-strength-calculus.md](https://deliberus.com/docs/research/the-squirrel-and-the-strength-calculus)
§ 2). Today he joins them at the floor.

## 11. Ten links written to the floor: a trial (2026-10-13)

*His word, the same day, to the question whether ten of the test links should be written to the
floor for him to read before he rules on it as the standard: **"Yes, write the ten links to the
floor"**. The page for him is
[the-chain-inside-a-link/ten-links-written-to-the-floor.md](https://deliberus.com/docs/research/the-chain-inside-a-link/ten-links-written-to-the-floor).
This section says what was done, what was predicted before each part ran, and what came out. A
trial on ten picked links by one model: no rate may be read from it, and no person has read a
step yet.*

### 11.1 What was done

**The ten links** are from the thirty of 7 October
([writing-out-the-unwritten.md](writing-out-the-unwritten.md) § 5), drawn with a fixed seed to
span that day's hand readings: all four read as several steps (2, 5, 10, 24), three of the eleven
read as one further claim (8, 23, 29), two of the eight read as one step (14, 19), and one of the
seven read as not a reason (1).

**The procedure follows § 10.3.** A writer is given the two claims and writes the route from the
first to the second as a chain of small steps, each with a sentence it starts from, up to three
further sentences it needs, one general rule, and the sentence it arrives at. It may answer that
no route can be written. A second reader is then shown one step at a time, with nothing else, and
asked whether something further would have to be so that no sentence of the step says. Where it
names something, the writer is handed that one step and the reader's sentence and writes the step
again. Three rounds at most.

**Every final step was then put to the reader in a second wording**, as the gotcha about asking
twice requires: *describe the most ordinary situation in which every sentence here is true and what
the step arrives at is false*, and say what makes it possible: an exception the rule allows for,
the standing question of that kind of step, or a gap the sentences leave. This is the way by
refutation of [philosophy-of-the-unwritten-step.md](https://deliberus.com/docs/research/philosophy-of-the-unwritten-step) § 10,
asked for directly.

**Where it ran.** The operator's plan engine, one model (`claude-sonnet-5` answered every call),
at low effort. Nothing was written to the graph. Every call is in the record of machine judgments,
as every model call is. Scripts, predictions and every answer:
`docs/research/the-chain-inside-a-link/floor_trial.py`, `floor_trial_predictions.txt`,
`floor_trial.json`. One link (14) was run once beforehand to check the script; two faults in the
script's own counting were fixed and no prompt was changed.

### 11.2 The first pass, against what was predicted

Nine chains were written, 25 steps in all. Link 1 was refused: *"no general, believable rule
connects redirected optimization effort to confident self-praise about output quality"*, which is
the hand reading of 7 October.

| | Predicted before the run | What came out |
|---|---|---|
| P1 | the writer refuses link 5, as on 7 October, and writes link 1 | **the other way round.** One refusal in ten, as predicted, and it was link 1. Link 5 was written as four steps |
| P2 | of the two links read by hand as one step, at least one ends with more | **held**: two steps and three |
| P3 | each link read by hand as several steps ends with at least three | **half**: four and four, two and two |
| P4 | at most half the chains end with every step read as *nothing missing* | **failed the other way**: all nine do |
| P5 | of the steps the first wording passes, at least a quarter are a gap under the second | **held, and by more**: 13 of 25 |
| P6 | a reader who has not seen the link picks the second claim from the chain's sentences on at least seven chains, and on at most two with the first claim taken away | **first half held (9 of 9), second failed (8 of 9)** |
| P7 | the reader names *a rule applied to a case* for at least four steps in five | **held**: 25 of 25 |
| P8 | three to five steps a chain | **just under**: 2.8 |

**The cutting stopped, and that says little.** The first wording found something missing seven
times in 32 readings. Each time the writer added one sentence to the step and made no new step, so
the 25 steps first written were still 25 at the end. Six of the seven added sentences say that two
names are one thing, that a thing is of a kind, or who reported it (*"the J-space workspace
referred to here is the same thing as the mental workspace whose signatures Anthropic's research
found in Claude"*; *"employers are (typically) rational buyers of the input of worker labor"*). One
is a claim about the world that its whole link turns on: that AI capability's accelerating pace
*"actually reaches the point of becoming self-driving"* (link 5).

**The second wording found what a doubter would say.** In 13 of the same 25 steps it described a
situation that breaks no sentence of the step and is no exception to the rule, and wrote the
sentence that would close it. Three examples, each from a link read by hand as several steps:

- Link 24. *Almost all AI systems will pursue self-improvement*, and *AI systems exist today*, so
  *AI systems existing today are pursuing self-improvement*. The gap: *"Today's AI systems have
  the capability and opportunity to act on their self-improvement tendency."*
- Link 5. *A takeoff is a period of rapid, autonomous gain*, so *once it begins there will be
  insufficient time for human deliberation*. The gap: *"The deliberation and strategic response
  that a change calls for cannot be substantially completed before the change itself occurs."*
- Link 10. *Egoists have reason to work toward a positive Singularity*, so *egoists have strong
  rational reasons to*. The gap: that the reason *"is a strong one"*.

So the two wordings are not two readings of one question. *Is anything missing?* finds unstated
facts about the case. *Can every sentence hold and the end fail?* finds where a rule does not reach
as far as what the step arrives at. Eight of the nine chains had at least one such place.

### 11.3 The second pass: cutting where the end can fail

Since the first wording stopped at once, a second pass was added the same day, with its own
predictions written after the first pass had been read and before it ran. The second wording now
drives the cutting: a step it reads as leaving a gap goes back to the writer with the reader's
closing sentence. Three rounds at most. Before that, the same wording was put once more to the 25
steps as they stood.

| | Predicted | What came out |
|---|---|---|
| S1 | asked the same wording twice, the reader lands on the same side for at least 20 of 25 steps | **19.** A gap both times on 10, no gap both times on 9, one of each on 6 |
| S2 | of the eight chains that begin with a gap, at least half still have one after three rounds | **failed: three of eight**, and no chain needed a third round |
| S3 | at least two cuts in three keep one step and add the reader's sentence | **held**: 12 of 16. Four made a new step in between |
| S4 | a step that was cut is read as a gap again at least one time in three | **held**: 6 of 16, all after a first cut and none after a second |
| S5 | the writer answers *already there* at most twice | **three times** |
| S6 | under 3.5 steps a chain, and what grows is the sentences a step also needs | **held**: 3.2 steps; 26 such sentences became 40 |

**So on these links the cutting has a place to stop.** The 25 steps became 29. Of those, the reader
finds no situation at all for 20, an exception the rule allows for in 6, and a gap in 3. The three
are the places where the writer answered that the reader's sentence was already said by the rule.
In one of them the reader looks right by hand: a rule that the time is too short for deliberation
does not exclude deliberating beforehand (link 5).

**What a cut does is narrow the rule.** Twelve of sixteen cuts kept the step, wrote the reader's
sentence in as a fact about the case, and usually wrote the same condition into the rule: *a
tendency said to hold for almost all members of a kind holds for the members that currently
exist*, then with *"provided those members have the capability and opportunity to act on it"*.
That is the narrowing act of § 5.2 reached from below: there the case that breaks a wording comes
from a text or a person, and here a machine reader imagined it.

**What it leaves on the page is the link's unwritten premises.** Link 24 first read *drives toward
self-improvement, so recursive self-improvement is a present-day phenomenon*. After cutting it
needs, in written sentences: that today's systems have the capability and opportunity to act on
the tendency, that the self-improvement they pursue is of each system by itself, and that the
pursuit is continuous. Each can now be disputed by itself, and none had been written anywhere.

### 11.4 Is what a step starts from needed?

§ 10.3 has a line *nothing added: every written sentence is needed, the first claim included*. The
reader of 7 October who has not seen the link was to check it on the whole chain. It picked the
second claim out of four from the chain's sentences on all nine chains, and still picked it with
the first claim taken away on eight, in both passes. With four claims to choose from, the subject
is enough to pick by, so that check tells nothing here.

So the line was checked on each step, by the second wording with the sentence the step starts from
taken away. Predictions were written while the second pass ran.

| | Predicted | What came out |
|---|---|---|
| N1 | the start does no work in at least three of the 25 first-pass steps, and at most a third | **three** |
| N2 | the first step of link 29 is one of them | **held**: its rule says what the step arrives at |
| N3 | at least one chain has an idle start in its first step | **held**: link 29 before the cutting, links 29 and 23 after |
| N4 | steps the second pass cut are idle more often than steps it left alone | **held**: 5 of 14 against 3 of 15 |

**The two tests pull against each other.** *Nothing missing* asks for more sentences. *Nothing
added* asks that each one be needed. Closing a gap by adding sentences moves a step toward a
deduction from the added sentences alone, and then the claim the link started from has less to do:
after the cutting the start is idle in 8 of 29 steps. In link 10 the last step now holds *"the
reason … is a strong one"* and *"expressible … in purely egoistic terms"* as sentences it also
needs, and those two give its end without the step before.

**By both tests together**, 19 of the 29 steps have no gap and a start that is needed, and one
chain of the nine has that at every step (link 24). The idle reading is one draw by the same
reader. In link 5, step 3, it looks wrong by hand: the added sentence is a conditional, and without
the start nothing says its condition is met.

### 11.5 What the trial says about the floor (Claude's reading, unruled)

1. **The definition of § 10.3 can be run, and what it yields is worth having.** A link goes in.
   What comes out is the sentences it silently needed, each one a place to disagree. That is the
   canon's gate for machine work, more places to disagree, met by construction.
2. **The test of the floor is the refutation question.** *Is anything missing?* passes leaps.
   *Describe a situation where every sentence holds and the end fails* finds them, and names the
   closing sentence.
3. **The definition needs its other half.** A step is at its floor when (a) no ordinary situation
   makes its sentences true and its end false, other than an exception its rule allows for or the
   standing question of its kind, and (b) taking away any one of its sentences, the first
   included, opens such a situation. The first half alone is met by a rule that says the step's
   conclusion in general form, and by a chain that has stopped needing the claim it started from.
   That is the wrong cut of the table in § 10.3, *written around the link*, now found inside
   chains.
4. **A chain at its floor does not say the link is good.** Six chains ended with no gap. One of
   them stands on an added sentence that looks false: that the space arose from the model's *"own
   ongoing processing, not merely from the training procedure"* (link 19). So does a step the
   reader passed in link 14: that nothing is active in the workspace but what belongs to the
   topic. The chain says what would have to be so. Whether it is so is for the texts, for people and for evidence. So the proposal of
   7 October stands that no machine reading weighs a link (ledger AD7), and every sentence the
   writer added is a machine's sentence: a draft that nobody asserts and that moves no strength
   (ruled, AG12).
5. **One answer to his question about *how strongly*, as an illustration.** Link 10 ends on
   *strong rational reasons*. Its chain reached *have reason*, and the reader's gap was the word
   *strong*. After the cut the degree is a sentence, *"the reason … is a strong one"*, which a
   person can dispute. The degree was read from what was written (§ 10.1), in one case.
6. **Cost.** 224 calls for the ten links through every part, checks and repeats included, all
   answered by one model; a list price of $7.65 on the plan engine (0.3 points of the week, 2 kr of the plan fee). Without
   the trial's repeats a link would take about a dozen calls. That figure is an estimate.

### 11.6 What it does not show

- **No person has read a step.** By the principle on reading before proving, his reading comes
  first, and the page is built for it. The 59 items of the first-reading sitting of 10 October are
  also still unread.
- **One hand.** One model wrote, read and cut. Its *no gap* is one draw: asked twice it changed
  side on 6 steps of 25, and part of why the cutting stopped may be that.
- **Ten picked links.** No rate may be read from them.
- **More than one model was not tried**, so the expectation of § 10.2, that small steps read alike
  where leaps did not, is as untested as it was.
- **The arithmetic is untouched.** A chain drawn under a link still scores lower than the bare
  link (§ 4.6).
- **Refusal.** One link in ten was refused, the one a hand reading called no reason. Link 5, which
  the same model refused on 7 October as one step, was written as a chain.

### 11.7 What it changes in the proposals

- **AG1, AG2, AG5.** The trial suggested stating *the smallest inference possible* as the two
  tests of § 11.5 point 3, and naming the refutation question as the way a step is tested. He
  ruled that the same day (§ 11.8); the rest of this list is unruled.
- **It is not yet a pass.** What is missing: his reading, a second model as reader, and somebody
  to settle the places where writer and reader disagree. Until then it runs in a trial script
  only.
- **A use that needs no ruling on weight.** The sentences a link also needs could be shown under
  the link as open places to answer, each with its move. Proposed, unbuilt.

### 11.8 Ruled: the smallest step is the standard, by two tests (2026-10-13)

The page was sent to him with one question: *"is smallest-step the standard for what a machine
writes under a link? My pick is yes, stated as two tests: no gap, and no sentence that could be
removed."* His answer: ***"Excellent. Yes, agreed."*** It is ledger row AG14.

**What it settles.** What a machine writes under a link is written as the smallest steps. A step
counts as smallest when both tests of § 11.5 point 3 hold: no ordinary situation makes its
sentences true and its end false, and no sentence of it could be taken away.

**What it leaves open**, each its own row: what the arithmetic does with a chain (§ 4.6); when
the machine writes and how far down (AG5, AG7 to AG11); the mark on a link nothing is written
under (AG1); and the order of the way down, finding first (AG2).

**What it does not make true.** Nothing is built. The two tests ran once, in a trial script, with
one model as writer and reader. A chain that passes both says what would have to be so. It gives
no reading of whether the link is good.

**Read from outside the next day** (`claim-parts-and-inferential-reasons-2026-10-14.md` § 9): the two
tests together do not give *one smallest step*. *It rained; if it rained the ground is wet; if the ground
is wet the path is slippery; so the path is slippery* has no removable sentence and no ordinary situation
that breaks it, and it applies one rule twice. Smallest needs the allowed moves named, which is what § 10's
definition adds (*one stated rule, once, to one stated case*), and that clause is Claude's reading and
not his ruling. Put to him 2026-10-14 as a third clause for the floor; **RULED the same day**, founder:
*"Yes that's good too, that's what I want."* The same note sorts the
tests as *argument completeness*, which says nothing about whether the sentences are true (content) or
whether every objection has been heard (evidence).

### 11.9 The sentient-silicon pair, run through the pipeline's rules by hand (2026-10-18)

Two claims the keeper had called `overlaps` by topic, cut and chained under the pipeline's own rules: seven
steps forward with the first blocked by an unasserted antecedent, three backward reaching one sense, the one
resemblance a shared concept. The keeper now writes the chain before its key and refuses an overlap on a
long or unasserted chain (`deliberus/keeper.py`). The run, the counts and the critical question that struck
the antecedent off the path: [`the-chain-inside-a-link/sentient-silicon-pair-through-the-pipeline.md`](https://deliberus.com/docs/research/the-chain-inside-a-link/sentient-silicon-pair-through-the-pipeline); the
rulings it opened, AM1 to AM7 in the ledger.

**2026-10-24**: how the floor is checked for a machine's chain without a second reading, in code, with the trial's 25 steps read for form (8 of its form-type gaps refused, and the idle start): [one-inference-per-link.md](one-inference-per-link.md).

## See also
- [folded-routes-and-shared-premises.md](https://deliberus.com/docs/research/folded-routes-and-shared-premises) (2026-10-23): the inverse direction, his *collapsible inference leaps*: a path of links between two distant claims shown folded as a route, never as a link (support does not carry along a chain), with where it is weakest and what it shares with sibling routes (ledger AX4).

[quality-control-for-deeper-steps.md](https://deliberus.com/docs/research/quality-control-for-deeper-steps) ·
[alien-proofs-and-the-library.md](https://deliberus.com/docs/research/alien-proofs-and-the-library) ·
[writing-out-the-unwritten.md](writing-out-the-unwritten.md) ·
[philosophy-of-the-unwritten-step.md](https://deliberus.com/docs/research/philosophy-of-the-unwritten-step) ·
[what-a-rule-rests-on.md](https://deliberus.com/docs/research/what-a-rule-rests-on) ·
[how-far-a-premise-is-from-its-claim.md](https://deliberus.com/docs/research/how-far-a-premise-is-from-its-claim) ·
[kartpaus-auto-enrichment-design.md](https://deliberus.com/docs/research/kartpaus-auto-enrichment-design) ·
[the-squirrel-and-the-strength-calculus.md](https://deliberus.com/docs/research/the-squirrel-and-the-strength-calculus) ·
[self-similar-decomposition-and-claim-ontology.md](https://deliberus.com/docs/research/self-similar-decomposition-and-claim-ontology) ·
[corpus-graph/README.md](https://deliberus.com/docs/research/corpus-graph/README)

## From the Topic Index

*The `CLAUDE.md` Topic Index entry that pointed here, word for word as it stood on 2026-11-15, before the index was trimmed to the warnings only it carries. The index keeps a short entry; the full text lives here.*

- **"No too-large leaps" / the chain inside a link / the smallest step, and its floor / is *how strongly a reason bears* anything but relevance / when the machine writes its guesses, widens and narrows, and on what / where mechanism evidence goes** → `docs/research/the-chain-inside-a-link.md` (2026-10-10; ledger AG1 to AG5, unruled; AG6 and AG14 ruled). **RULED the same day (AG6): *"It may and should write deeper steps. But the microtasks in charge of doing so need to be quality-controlled, just like the other microtasks that are in play in Deliberus."* Do not restate the note's first answer, that below its first level the machine only finds and asks.** **Do not restate *the first level eagerly, the rest on request* as the design**: his ruling of 25 August has the whole descent worked out eagerly (`kartpaus-auto-enrichment-design.md`), ledger B2 makes separability the floor, and what the ruling of 29 September caps is how deep the machine builds on its own sentences. Counted that day: 1 link of 1,569 has anything under it (`docs/research/the-chain-inside-a-link/what_is_under_a_link.py`). **His words of 2026-10-13 (§ 10): every step the machine writes is to be *"the smallest step/inference possible, such that each step can be addressed and challenged in itself"*, with a floor of the same kind as the one for splitting.** Claude's reading: a step is at its floor when it applies one stated rule once and every doubt left is about a written sentence or is one of that kind of step's standing questions. **Do not ask a machine how strongly a link bears while nothing is written under it** (the judge's five steps mix three numbers, and four models parted on the degree alone), **and do not say that a step written out in full makes its bearing a matter of whether its sentences are true**: written 7 October, withdrawn that night, and nearly restated on the 13th. **Tried on ten links that day, on his word (§ 11; the page for him: `docs/research/the-chain-inside-a-link/ten-links-written-to-the-floor.md`).** The question that finds a leap is *describe a situation where every sentence of the step holds and its end fails*: *is anything missing?* passed all 25 steps and that question found a gap in 13. **Do not read a chain with no gap as a good link** (it says what would have to be so), and check that each step still needs the sentence it starts from, since closing gaps by adding sentences left it idle in 8 of 29 steps. One model, no person's reading yet. **RULED that day (AG14)**, asked whether smallest-step is the standard for what a machine writes under a link, as two tests, no gap and no sentence that could be removed: *"Excellent. Yes, agreed."* The arithmetic for a chain and the build are open.
