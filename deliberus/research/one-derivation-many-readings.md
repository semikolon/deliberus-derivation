<!-- Copied 2026-12-12 from https://deliberus.com/docs/research/one-derivation-many-readings by scripts/sync_deliberus.py. The site is the source. -->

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
3. **The strengths every page shows break a constraint our backward reading was built to keep**: a claim raised by its cause passes that on as if
   it were a sign. Told of an earthquake, they make the burglary likelier. The ruling that a generalization says which it is (AU15, worded causal or
   evidential) is what a cure needs.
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
0.999 (`tests/test_combination_models.py`, where this and § 3's case stand as expected failures until something cures them).

**How often this bites.** Of 1,171 pairs of reasons for or against one claim on the live graph, 34 share a claim somewhere beneath them, in 17
claims; in nine pairs the shared claim stands under a reason for and a reason against. No number is wrong by this today, since no two reasons
have been read independent and only the best counts. It is a cost that *grows* as designed: reuse of claims is what Deliberus is for, and every reuse is
a shared root.

**The first cure is already ruled, and is better where it fits: draw the map so that nothing is shared.** The three outlets are signs of one interview, so
they go under it, and the interview supports the conclusion once (Q42, a shared doubt becomes a claim between; AM19, a common cause as the middle). An
outside reader pointed this out; the first version of this note had missed it. What redrawing cannot absorb is a claim that is a ground of two
reasons which each have grounds of their own: *Swedish authorities already use advanced AI systems* stands under two separate reasons for an institute.

**For those, the cure the field found** is to stop passing the strength alone. Either evaluate the label, or work the conclusion out once with the shared
claim true and once with it false, and weigh the two by how likely it is. The second is what the what-if computation already does when it
holds a claim. It takes for granted that the two reasons are independent once the shared claim is settled, which nothing records, so the result says so beside it. It also has no price for an attacker: a trivial claim slipped in under both of somebody's reasons moves neither, so it changes nothing,
where a rule of *shared root, so count only one* would let anybody stop an opponent's reasons from adding.

## 3. A cause is not a sign

The alarm is a sign of a burglary. An earthquake is a cause of the alarm. With both links in the graph and *there was an earthquake* granted:

| | before | after |
|---|---|---|
| the alarm sounded | 0.50 | 0.75 |
| there was a burglary | 0.50 | **0.63** (0.99 where both links are fully relevant) |

The second line is wrong: an earthquake says nothing about burglars, and once the alarm is known to have sounded it speaks against one. Pearl's rule:
what a claim gains from its cause is not passed on to what the claim is a sign of. [reading-backward.md](https://deliberus.com/docs/research/reading-backward) § 3c names this constraint,
and the backward reading is computed so that it holds. The forward strengths were not checked against it, and they are what every page shows.

Until AU15 was ruled nothing in the graph said which way a link runs. It puts that in the generalization's own words (*brings about*, *is evidence
of*). How many chains on the live graph run cause and then sign is not counted: it waits on that reading.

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
  graph is 36 single beliefs, any one enough, because we hardly ever record a rule and its premises as one argument. That is our gap (BI3, an argument has an identity of
  its own, open), and the thing Derivation starts from.

## 6. What to try

1. **Guard the sum.** Before two reasons add, code looks for a claim beneath both. Where they are signs of it, it goes between (Q42); else code works the conclusion out with it held true and false: 0.90 in the case
   of the three reports. No model; 34 pairs today. Owed before the independence sweep runs over the live graph.
2. **The label on a page**: *what you would have to believe*, for one conclusion whose arguments are recorded whole. The conclusion three camps reach by three roads
   is the one to show first.
3. **With Derivation**: one small argument as a map of premises needed together, read three ways: strictly by Derivation, by weakest link, and as a degree
   of support. It needs no shared format beyond the list in § 1.

Proposed in the ledger as Arc BP, all open: BP1 (the derivation is shared, its readings are many), BP2 (a shared claim is settled before reasons add), BP3 (a cause's
gain stops at a sign), BP4 (shown for, shown against, and not shown).

## Cross-references

[what-if-and-lenses.md](https://deliberus.com/docs/research/what-if-and-lenses) §§ 10 to 12 · [how-independent-reasons-add.md](https://deliberus.com/docs/research/how-independent-reasons-add) ·
[reading-backward.md](https://deliberus.com/docs/research/reading-backward) · [strength-calculus-literature/bayesian-and-informal-logic.md](https://deliberus.com/docs/research/strength-calculus-literature/bayesian-and-informal-logic)
§ 2.3 (the free option) · [starting-values-and-the-problem-of-the-prior.md](https://deliberus.com/docs/research/starting-values-and-the-problem-of-the-prior) ·
[catching-a-proposal-made-unnecessary.md](https://deliberus.com/docs/research/catching-a-proposal-made-unnecessary) (truth maintenance for the ledger) · `tests/test_combination_models.py`
