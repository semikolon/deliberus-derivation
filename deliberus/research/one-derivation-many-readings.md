<!-- Copied 2026-12-13 from https://deliberus.com/docs/research/one-derivation-many-readings by scripts/sync_deliberus.py. The site is the source. -->

# One derivation, many readings: what strict logic, worldview lenses and best guesses have in common

*Fredrik's ask: "more research and work that could bridge Derivation with Deliberus … Certainly anything challenging what we've built thus far or
foundational theory in our docs". The reading and the proposals are a session's, unruled; a model with none of the session's context has set the
proposals against everything settled, and no person has checked them. Sources and how much of each was read:
[sources-as-read.md](https://deliberus.com/docs/research/one-derivation-many-readings/sources-as-read). The model behind every number:
readings.py. The logics that join many frameworks are another session's
(`formal-bridges-to-derivation/`).*

## 0. In short

1. **What people can share is the derivation: what each claim follows from. A strict yes or no, a worldview and a strength are three ways of
   reading it.** Database theory has had this as a theorem since 2007. It says in one sentence what both projects reach for with *one map, many
   worldviews*.
2. **It comes with a test for our arithmetic, and half of it passes.** *The weakest premise, the best argument* can be passed from claim to
   claim as a strength alone and is always right. Probability cannot: on 2,000 random maps it went wrong on 1,256, by up to 0.49.
3. **What looks like a fault in the arithmetic is first a claim nobody wrote.** Of three cases, two need something written that is missing (§ 3); ⚠ the burglary then needs arithmetic too
   ([imagining-what-is-not-on-the-map.md](https://deliberus.com/docs/research/imagining-what-is-not-on-the-map) § 5). His question found this: *"The burglary example, is it just a failure of imagination?"*
4. **Logic and probability are the two ends of one scale**, with *how much has been shown for it, how much against, and how much nobody has
   shown* in the middle. That middle needs no prior, which is what our map lacks on 1,011 of its 1,014 counted reasons.

## 1. The idea, on one example

*Turn the lights off at night* follows in three ways:

- birds steer by the stars + lights hide the stars + birds matter;
- the bill is too high + lights cost money at night;
- people sleep badly in bright light + sleep matters.

That list is the conclusion's **label**: every smallest set of beliefs it follows from (de Kleer 1986). It is worked out once, from the
map alone, and belongs to nobody. Then each reading puts something on the beliefs and evaluates the same list:

| Put on each belief | What the list gives | Whose question it is |
|---|---|---|
| held or not | does it follow for this person: for the astronomer by the first way, for the treasurer by the second | Derivation's, and a lens's (BD26, a lens is a setting of the contested choices) |
| nothing | the list itself: which worldviews carry this conclusion | an overlapping consensus, made visible: three camps, one conclusion, no belief in common |
| a strength | the best way's weakest belief | Deliberus's default until independence is read (Q38, weakest premise within an argument, independent arguments add) |
| a chance | how likely it is that at least one way holds | the middle of § 4 |
| nothing, read backwards | the fewest beliefs that would have to go before it falls: three here | what somebody's stance rests on ([what-if-and-lenses.md](https://deliberus.com/docs/research/what-if-and-lenses) § 12) |

Green, Karvounarakis and Tannen (2007) proved why this works. Where a scheme has one operation for *needed together* and one for *either will
do*, and the two behave as *and* and *or* do, the list can be evaluated after the fact and always gives what the scheme would have given one
inference at a time. Strict logic is such a scheme, and so is the weakest link.

**So *one map or many* is two questions.** The derivation can be one while the readings are many, and neither has to give way to the other.
A way of knowing that judges by its own standards is a reading with its own scheme; a reader whose premises differ is the same scheme with other beliefs held.

**This has been built for communities that disagree.** Between 2006 and 2010 several research databases let curators of one collection keep
conflicting views of it, each computed from whom they trust. Two of their failures are worth having in advance. A view that takes changes one
at a time depends on their order. And where two people take a value from each other, it survives after its source has withdrawn it, so every
value must have a line back to somebody who asserted it. Deliberus recomputes from the map, and one claim of 584 stands on a circle today.

## 2. What a strength alone can carry upward

Deliberus computes a claim's strength from its reasons' strengths and forgets the rest. Expert systems did this in the 1970s, and the field
left it in the 1980s because it miscounts whatever two reasons share. The standard case: radio, television and a newspaper each report thousands
dead, all from one interview. Give the interview even odds and each outlet 0.9 at passing it on:

- strengths passed upward say **0.83**;
- the label says **0.50**, since every way goes through the interview.

On 2,000 random small maps:

| Rule | Passed upward and read from the label |
|---|---|
| weakest premise, best argument | the same on all 2,000 |
| chance that some argument holds | apart by more than 0.01 on 1,256, by up to 0.49 |

The first row passes because the rule is *absorptive*: a longer way that contains a shorter one adds nothing, and a belief used twice is used once. That is
also what makes it proof against padding, so two reasons the rule was chosen for are one property.

**The second half of our rule has no such protection.** Reasons read as independent add in log-odds (Q46). That is not a reading of the label at
all: say one belief twice in other words and the label stays as it was, while the sum goes from 0.80 to 0.94. So adding is only ever as
good as the reading that says the two are independent, and that reading is made on the two sentences, not on what lies beneath them. In the live
arithmetic, with every link fully relevant and the three reports read as telling different stories, an interview at 0.90 gives *thousands dead*
0.999 (`tests/test_combination_models.py`, an expected failure until something cures it).

**How often this bites.** Of 1,171 pairs of reasons for or against one claim on the live graph, 34 share a claim somewhere beneath them, in 17
claims; in nine pairs the shared claim stands under a reason for and a reason against. No number is wrong by this today, since no two reasons
have been read independent and only the best counts. It is a cost that *grows* as designed: reuse of claims is what Deliberus is for, and every reuse is
a shared root.

**What the ruled guard does, and leaves** (AX2, code reads the graph before a model reads a pair; built). Each exact value comes from a small world
where everything can be counted:

| Two or three reasons for one claim | added in full | AX2 | right |
|---|---|---|---|
| three outlets repeating one interview at 0.90 | 0.999 | 0.988 | 0.90 |
| two reasons at 0.8, the second wholly the first over again | 0.94 | 0.80 | 0.80 |
| the same two, a tenth of the second coming from the first | 0.94 | 0.80 | 0.92 |

So a fixed overlap is far too little for the first case, and *count the better one* too much for the last, where a very weak link written from one of
somebody's reasons to the other would take away nearly all the second one adds. Both lack the size of what is shared. Over all small worlds the rule is still a good one
where one reason supports the other (7 % of states badly off, 20 % without it), and does little for a shared ground (16 % against 18 %;
[imagining-what-is-not-on-the-map.md](https://deliberus.com/docs/research/imagining-what-is-not-on-the-map) § 5a). Nothing on the live graph reads wrong by this today, since no pair has been read independent.

**The first cure is already ruled, and is better where it fits: draw the map so that nothing is shared.** The three outlets are signs of one interview, so
they go under it, and the interview supports the conclusion once (Q42, a shared doubt becomes a claim between; AM19, a common cause as the middle). An
outside reader pointed this out; the first version of this note had missed it. What redrawing cannot absorb is a claim that is a ground of two
reasons which each have grounds of their own: *Swedish authorities already use advanced AI systems* stands under two separate reasons for an institute.

**For those, the cure the field found** is to stop passing the strength alone. Either evaluate the label, or work the conclusion out once with the shared
claim true and once with it false, and weigh the two by how likely it is. The second is what the what-if computation already does when it
holds a claim. ⚠ *Not enough by itself, found when it was run in every small world instead of in the one example above: with each link bearing as much as before, it is further off than the rule already built. It needs two things
more, how much each reason still tells with the shared claim known (BC8, a consideration counts once) and how likely the shared claim is given what is known above it (the backward reading, AU14); with both it is
nearly exact. The interview came out right only because every link in it was complete.* It takes for granted that the two reasons are independent once the shared claim is settled, which nothing records, so the result says so beside it. It also has no price for an attacker: a trivial claim slipped in under both of somebody's reasons moves neither, so it changes nothing,
where a rule of *shared root, so count only one* would let anybody stop an opponent's reasons from adding.

## 3. A failure of imagination, or of arithmetic?

The alarm is a sign of a burglary, and an earthquake is another cause of the alarm. With both links in the graph and an earthquake granted, the burglary
rises. This note first called that a fault in the arithmetic and proposed stopping a cause's gain at a sign. He asked whether it is *"just a failure of
imagination"*. Worked out exactly (a burglary 1 night in 100, an earthquake 2 in 100):

| The burglary, given | the world | the map as drawn | gain stopped (the first proposal) | the objection written |
|---|---|---|---|---|
| an earthquake, no alarm heard | 0.01 | 0.18 | 0.01 | 0.02 |
| the alarm | 0.58 | 0.58 | 0.58 | 0.58 |
| the alarm and an earthquake | **0.03** | 0.58 | **0.58** | 0.04 |

He was right: the first proposal cured the case nobody minds and left the one that matters. ⚠ *And withdrawing it whole was the same mistake again. Tried in every state of every small world, the stopped gain, the written
objection and a third thing, the sign weighed against how likely it already was, are all needed, and together are exact; the objection alone does well here because an alarm is rare
([imagining-what-is-not-on-the-map.md](https://deliberus.com/docs/research/imagining-what-is-not-on-the-map) § 5).* What the map lacks is an objection, *the
earthquake may have set it off*, at the link from the alarm to the burglary. Every reading of a sign carries an unsaid *and nothing else caused it*, and that
is where the objection lands; relevance is already ruled to be argued there (Q33), and Q42 already puts *it was not dew* there for the lawn.

**The three cases side by side**

| | Two causes, one sign | One cause, several signs | One ground, two reasons that each say more |
|---|---|---|---|
| Case | burglary or earthquake → the alarm | one interview → radio, television, paper | *Swedish authorities already use advanced AI systems* → two separate reasons for an institute |
| What is missing | an objection at the link | the cause in its place, between the signs and the conclusion | nothing |
| The question that finds it | *what else could have caused this?* | *where did they all get it from?* | none: the map is complete |
| What puts it right | writing it (Q33, Q42, BC9: rival explanations share one question), and then two repairs to the arithmetic | drawing it so (Q42, AM19) | arithmetic |

What they share: a strength arrives without saying where it came from. The first two are each other's mirror image. The second and the third are the two ends of
one scale, how much of each reason comes from what they share. With the shared claim at 0.7, adding the two as if they were separate is off by 0.13 when
all of it does, by 0.05 when most does and by 0.01 when some does.

**A real sign with another cause.** Schneider and Turner, in the graph's map of the machine-consciousness debate: if an AI system has been trained on
material describing consciousness, the evidence that it is conscious *"is much weaker"*. Talk of feelings is the alarm, consciousness the burglary, the training
text the earthquake. *They would say that anyway* is the same objection about a person with something to gain.

**What is left for code**, besides those two repairs, is to notice. The earthquake was on the map already, under the alarm, and nobody asked what it means one link further up. Once a
generalization says whether it is causal or evidential (AU15), code can find every sign with another recorded cause and put the question at the link. Where the
other cause is on no map, somebody has to think of it, and a sign whose rivals nobody has looked for can at least say so (BC9: no rival proposed is a gap in coverage).

## 4. Between logic and probability

Put a chance on some beliefs and leave the rest to logic, and ask how likely it is that the conclusion *follows*. Haenni calls it the degree of
support. With no belief uncertain it is strict logic; with every claim given a chance it is ordinary probability. So the two projects stand near the two ends of
one scale, and each could walk toward the other without leaving its own ground. The October note found three layers of logic in Deliberus, strict,
computed and gradual ([derivation-sciencepedia-and-the-logic-core.md](https://deliberus.com/docs/research/derivation-sciencepedia-and-the-logic-core) § 4); what lets one chain
mix them is that all three read the same derivation.

What the middle adds is a second value. Support for a claim and support for its denial need not add up to one, and the rest is what nobody has
shown. *Shown for 0.1, shown against 0.1* and *shown for 0.5, shown against 0.5* are different states of a question, and a single probability calls
both one half. Deliberus has asked for this under other names: the record's weight beside the posterior (Q41), *unexamined* and *nothing stands*.

**It matters now because of the priors.** A refuted reason counts against its claim only where the reason has a stated prior (Q35). Measured today, 3 of 1,014
counted reasons have one. On the rest, finding the reason true moves its claim and finding it false does nothing, so on 1,010 links the claim's strength can be
expected to move one way only: toward whoever attached the reason. The literature note named this a free option; the count says how far it reaches. Priors
end it. Until they are written, *how much has been shown* is a value the map can give honestly.

## 5. What challenges Derivation

From its public pages only.

- **Margins of error do not travel by themselves.** The pages want *"margin of error"* and *"the odds of certain events happening"*. If each statement
  carries one and the next is computed from it, § 2 applies in full.
- **A strict network says little until it knows which premises belong together.** The label of *Sweden should set up an AI safety institute* on our own
  graph is 36 single beliefs, any one enough, because on the reasons of ordinary claims nobody has yet read which premises belong to one argument. The place for it is ruled and in use
  (an argument is premises its rule needs together, Q38 and Q49; marked under 211 claims, 209 of them claims about a step), so what is missing is the reading, which is what Derivation starts from.
  *(⚠ This first said *our gap (BI3)*, which takes an open question on how an argument is stored for the argument's absence: `the-kind-of-mistake-we-make.md` § 11.)*

## 6. What to try

1. **Guard the sum.** Code looks for a claim beneath two reasons before any model reads them: ruled on 24 October (AX2, code reads the graph before a model
   reads a pair), which this note first missed, and built since. Where they are signs of it, it goes between (Q42). Else AX2 counts the pair as partly one story, at
   a fixed overlap. The size can be worked out instead, with the shared claim held true and held false, once each link has been read with that claim known (§ 2, the ⚠): a question to
   the relevance judge at the 20 pairs code finds today, not a change to how strengths add. It waits on BC8's build; the independence sweep need not wait for it, only for premises to be grouped into arguments.
2. **The label on a page**: *what you would have to believe*, for one conclusion whose arguments are recorded whole. The conclusion three camps reach by three roads
   is the one to show first.
3. **With Derivation**: one small argument as a map of premises needed together, read three ways: strictly by Derivation, by weakest link, and as a degree
   of support. It needs no shared format beyond the list in § 1.

Proposed in the ledger as Arc BP, all open: BP1 (the derivation is shared, its readings are many), BP2 (a shared claim is settled before reasons add), BP3 (a sign's
other causes are asked about), BP4 (shown for, shown against, and not shown).

## Cross-references

[what-if-and-lenses.md](https://deliberus.com/docs/research/what-if-and-lenses) §§ 10 to 12 · [how-independent-reasons-add.md](https://deliberus.com/docs/research/how-independent-reasons-add) ·
[reading-backward.md](https://deliberus.com/docs/research/reading-backward) · [strength-calculus-literature/bayesian-and-informal-logic.md](https://deliberus.com/docs/research/strength-calculus-literature/bayesian-and-informal-logic)
§ 2.3 (the free option) · [starting-values-and-the-problem-of-the-prior.md](https://deliberus.com/docs/research/starting-values-and-the-problem-of-the-prior) ·
[catching-a-proposal-made-unnecessary.md](https://deliberus.com/docs/research/catching-a-proposal-made-unnecessary) (truth maintenance for the ledger) · `tests/test_combination_models.py`
