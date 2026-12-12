<!-- Copied 2026-12-13 from https://deliberus.com/docs/research/one-inference-per-link by scripts/sync_deliberus.py. The site is the source. -->

# One inference per link: how to make the keeper's chain provably small, without asking twice

*2026-10-24. A pass of the all-angles kind: the corpus first, then what published work adds, then tests on
recorded and constructed cases, then recommendations. No keeper call was made (his hold, below). Every
reading of a step here is Claude's unless it names another reader.*

## 0. The answer

*Where it stands (2026-10-26, late): built in the keeper and measured on real pairs; § 9 has the build, every run and what is still open (AM14, AM20, AM21, AM22).*

The form check is package code, `deliberus/inference_form.py` (the trial scripts here import it),
with a sixth check: a declared premise that restates the conclusion is refused. Strict chains of more than one rule
application go to clingo there (ledger AX5, ruled). No microtask calls it yet; writing rules in slots is AM14, open.

**Yes, it can be made checkable by code, and asking a model a second time is not needed for it.** Write
each link of the chain in slots: a rule with a placeholder in its condition and its outcome, the term it is
said of, the case, the conclusion, and the rule's kind (strict, normic or statistical). Then code checks
that the case is the condition said of the term, that the conclusion is the outcome said of the term, that
the rule does not name its own case, and that each case is the first claim, an earlier conclusion or a
premise declared as new. A leap then cannot pass in the arrow. It can only sit in a rule written in the
open, which is a claim anyone can attack, and whose exceptions count by the rulings on rules.

**Tested on the floor trial's 25 recorded steps** (each labelled gap or no gap by that trial's
reader, a model asked the refutation question): the form check, read by hand, refuses all 8 steps whose
gap is that the conclusion says more than the rule's outcome or the condition is not stated, and refuses
one step the reader passed, whose starting claim is idle (the second test of the ruled floor). The reader's
other 5 gaps are each a doubt about whether a written rule or premise is true, which the floor's own third
clause gives a place: the rule's claim. **A small NLI model scores the reader's gap steps higher on
*follows* (0.93) than the 12 without a gap (0.70)**, so a meaning-based check cannot stand in for the form check:
it reads a near-miss as a match.

## 1. His questions, and what is already decided

His words, 2026-10-24, on the keeper's chain: *"Yes but is it provably only making one logical inference
step between each link in the chain? That's only for deductions ofc... I'm just thinking it's liable to make
irresponsibly large leaps, since LLMs and humans seem prone to do that a lot, this has been mentioned in one
of the recent CC sessions from yesterday, consider it deeply"*. The session he meant: his instruction to the
institute map, 23 October, *"think about the smallest-step / link in the chain / inferences that should be
spelled out in the map. Don't make leaps that are irresponsibly large."*

On a second reading: *"But a second-reading? Would that be a second model call? Haven't I argued against
that? Search in my messages/sessions. We need method, not repetition, without clarification, the answer is
not liable to change much. Any other way in which we could ensure/check/enforce this, ideally with as little
effort as possible, but as stringently as possible."* He has: *"'Asked twice'? I don't think I ever blessed
that particular part."* (2026-10-10, ledger AD14).

On rules: *"So, with all possible exceptions? Should we trust a rule's own words? In a saturated graph, all
rules would have exceptions/counterexamples/cases, right, but we don't have that yet. So maybe we
could/should teach method about this to the model as well, from our rulings and corpus distilled? Seems
sensible?"*

And his hold: *"we shouldn't run more keeper tests until I'm happy with updated keeper pass prompting and
the theory behind that etc."*

| | State |
|---|---|
| A machine-written step is at its floor by two tests, no gap and nothing removable; *the way a step is tested is the refutation question* | RULED, AG14 (2026-10-14) |
| The floor's third clause: one stated rule, applied once, to one stated case; every doubt left is about a written sentence or is a standing question of that kind of step | RULED 2026-10-14 (`the-chain-inside-a-link.md` § 10.3) |
| The keeper's chain is written to that floor | RULED today, AM11 |
| A pass is taught the method, the graph's contents are never its lesson | RULED today, AM12 (resident) |
| A generalization keeps one number, its *usually* made exact in its words; the writer asks whether a failure calls for an explanation; strict, normic and statistical; an exception is a claim of its own | RULED, AT1, AT2, AT12, AT13 |
| Asking the same thing twice | never blessed (AD14) |
| How the floor is checked; which rulings on rules go in the keeper's grounding | OPEN, AM14 and AM13 |

**The open half in one sentence**: how to check, as stringently and cheaply as possible, that each link of a
machine-written chain is one inference, given that the ruled test is the refutation question and asking a
model twice is not blessed.

## 2. What the corpus already holds

| Angle | Where | What it says |
|---|---|---|
| The floor and its tests | `the-chain-inside-a-link.md` § 10–11 | the floor's definition; ten links written to it; the refutation question found a gap in 13 of 25 steps where *is anything missing?* found none; asked the same wording twice the reader changed side on 6 of 25 |
| Two tests give completeness, not smallness | `claim-parts-and-inferential-reasons-2026-10-14.md` § 9–10, 13 | a two-application chain passes both tests; *smallest* needs the allowed moves named |
| Step checks in the literature | `writing-out-the-unwritten/outside-reading-explication-with-checks.md` § 3 | Natural Program (only cited premises: 52% to 69%); voting raises acceptance, not rejection (38% to 40%); a four-way rubric κ .85; a solver on a formalisation is deterministic; an NLI verifier transferred poorly (REVEAL) |
| Verification in the same context against a fresh one | `writing-out-the-unwritten/outside-reading-dependable-small-tasks.md` | Chain-of-Verification: factored (fresh context) beats joint; error rates rise when a model's context holds its own earlier output |
| Machines naming the missing premise | `what-a-link-rests-on/outside-reading-machines-naming-premises.md` | whether the added premise is the right one has no measured check anywhere |
| Rules and their exceptions | `normic-rules-normative-reasons-and-trying-rules-out.md`, `what-a-case-counts-for.md` | the AT and AY rulings |
| The keeper's chain today | `deliberus/keeper.py` | asks *one inference per step*; code refuses only *overlaps* on a chain longer than two |

Not covered, and researched for this note (§ 3): scheme-constrained steps, form checks by code
(natural logic, templates), defeasible-logic solvers fed by a model, small trained step verifiers, and
real cases with known answers.

## 3. What published work adds

Two research reports, saved verbatim: `one-inference-per-link/report-methods-for-one-inference.md` and
`one-inference-per-link/report-datasets-and-historical-cases.md`. Read-status tags are the helpers'.

- **Nobody has measured one-inference-per-step for defeasible natural-language steps.** The nearest
  measurements are on formal logic with a fixed rule set (FineLogic, Findings EMNLP 2025), purely deductive
  chains (Sadeddine & Suchanek, Findings ACL 2025) and human annotation of argument form (Saadat-Yazdi &
  Kökciyan, ACL 2024).
- **Prompting alone rarely produces atomic chains**: 1.6% to 5.7% of chains had every step one rule
  (GPT-4o, DeepSeek-R1, Llama-3.1-8B, few-shot); fine-tuning on structured symbolic steps raised it to 20% to
  25%; natural-language steps *"fuse multiple reasoning rules"* (FineLogic). So a form check will refuse
  much of what an unprompted writer produces, and how often a prompted writer gets the slots right is the
  number this design still lacks.
- **Checks that parse free text are precise and blind**: a parser plus a natural-deduction solver had
  precision 0.94–0.97 and recall 0.16–0.26 on real chains (FOLIO); adding an NLI model raised recall to
  0.60–0.69 at precision 0.74–0.81. The form check here avoids parsing by having the writer fill the slots,
  which moves the difficulty to the writer.
- **Conformity is not validity**: a model asked to fill named slots *"generated nonsensical phrases while
  conforming to the required output structure"* (Saadat-Yazdi & Kökciyan). The check guarantees the shape,
  never the truth of what is in it.
- **Scheme naming is unreliable on real text**: classifying the argument scheme of natural arguments reached
  0.5–0.65 F1 over four to seven schemes and about 0.29 over 24 in dialogue; template-written text classifies
  back at 0.94–1.00, because the reader reads its own template.
- **Machine judges of completeness over-credit**: judges kept giving middling coverage scores with 70% of
  the steps deleted, correlation with true coverage 0.13–0.33 (C2-Faith, preprint 2026); zero-shot leap
  detection about a third precision and recall (CoT-Bridge, NeurIPS 2025).
- **Rules with exceptions are where models fail**: at best about 0.64 F1 on generic rules with exceptions
  (DEFREASING, NAACL 2025); reasoning with several defaults fell to 39% on the valid side (LogicBench).
  This is the evidence for teaching the method on rules (AM13).
- **Structured output can cost accuracy when the answer key comes before the reasoning key**, and one
  provider once sorted keys alphabetically (Tam et al. 2024; a practitioner replication). The project's
  reason-before-verdict test covers the order in our models; whether the provider honours it was not
  checked here.
- **Datasets**: EntailmentBank (5,881 steps, each written as one inference, positives only), REVEAL (human
  step labels on model chains, gated, no derivatives), METGEN's four-way labels (release unconfirmed),
  Becker et al. (719 argument pairs with the missing premises written by experts, location unconfirmed).

## 4. Theory first

**What one inference is.** In logic an inference applies one rule of inference to premises. In the floor's
terms the rule of inference is fixed (put the term into the rule, then detach the outcome) and the content
is a stated rule, a stated case and a conclusion. That is a property of form. It can be checked without
judging whether anything is true, the way a proof checker checks a proof without believing its axioms.

**Why the form check meets both of the floor's tests by construction.** If the case is the condition said
of the term and the conclusion is the outcome said of it, then for a strict generalization no situation makes the
rule and the case true and the conclusion false: that would make the rule false of this term, so not every
sentence would hold. For a normic generalization the only such situations are the rule's exceptions, which the floor
allows. For a statistical generalization they are the expected minority. So the no-gap test is met by form. The
nothing-removable test is met too: without the rule nothing licenses the conclusion, and without the case
the rule is applied to nothing, unless the rule has no condition, which the check refuses (the idle start).

**Where the leap goes.** Nowhere hidden. A large leap must now be written as a rule (*whenever a
capability's pace accelerates, there is no time to deliberate*), which is a claim: a reader can attack it,
cases move it, and the writer has to answer the ruled question about it, whether a failure would call for
an explanation. A rule that is a leap is a rule with many failures nobody explains. That is something the
graph can see over time, and the step check need not.

**What the form check cannot see.** Whether the rule is true, whether the case sentence is true of the
claims, and whether the writer chose the right rule. The first two are doubts about written sentences, with
a place by the floor. The third is the content choice that no published check measures (§ 2). None of the
three is a leap.

**Why not ask a second time.** The literature in the corpus agrees with him: voting does not help a reader
reject a wrong step, and the same wording asked twice moved 6 of 25 answers in the trial. A different
question in a fresh call is a different instrument, and Chain-of-Verification shows a fresh context checks
better than the writer's own. But once the form is checked by code, the second question's only remaining
job is whether a rule is true, which is the graph's job, not the step's.

**What this predicts, written before the test**: the trial's form-type gaps (conclusion says more than the
outcome, a condition not stated) are refused by the form check; its other gaps are doubts about written
sentences; an NLI model does not find the gaps, since they are near-misses in wording.

## 5. Tests

### 5.1 The exact case

`form_check.py`, run: his squirrel of 2011 at its floor passes; the same arrow concluding *the squirrel died
of poison* is refused (*conclusion is not the rule's outcome said of the term*); a rule written around the
link (*{x} is the squirrel that smells…*) is refused as naming its own case.

### 5.2 The floor trial's 25 recorded steps, read for form

Data: `the-chain-inside-a-link/floor_trial.json`, first-written steps, each with the trial reader's verdict.
Claude's form reading of each, with its reason: `form-reading-of-the-floor-trial-2026-10-24.json`.

| | Reader: gap | Reader: no gap |
|---|---|---|
| **Form check refuses** | 8 (steps 2, 8, 10, 11, 21, 22, 24, 25) | 1 (step 18, an idle start) |
| **Form check passes** | 5 (steps 1, 4, 6, 15, 16) | 11 |

- The 8 refused gaps are each a conclusion that says more than the outcome (*strong* reasons; *are
  pursuing* where the rule says *will pursue*; *a variety of* words; *appear to show* where the rule says
  *can be reported as*) or a condition no sentence states. Three of them are the trial's own three examples,
  and in each the reader's closing sentence is what the form check would demand be written.
- The 5 passed gaps are each a doubt about whether a written rule or premise is true (the rule says *each
  kind*, the reader asks *every instance*; is the identity of two differences true), which the floor's
  third clause places in that sentence's claim.
- Step 18 is the one the reader passed and the check refuses: its rule is the conclusion said generally, so
  the claim it starts from is idle, the failure the trial's second test found by hand (§ 11.4).

**What it cannot show.** The form reading is one model reading by hand; the code check runs only on steps
written in slots, and no writer has yet been asked to write in slots, which needs model calls and waits on
the hold. What it shows is what the check would decide on these 25 steps if they were written in slots.

### 5.3 A meaning-based check on the same steps

`nli_on_floor_trial.py` (the multilingual NLI model on this machine's CPU, premise = the step's sentences,
hypothesis = what it arrives at; results in `nli-on-floor-trial-2026-10-24.jsonl`): it flags 3 of the 25
and none of them is a reader's gap; mean *follows* is 0.93 on the reader's gaps and 0.70 on the rest. After
the trial's cutting (29 steps, 3 reader gaps) it flags 4, none a gap. The gaps are near-misses in wording,
the overlap these models are known to read as entailment
([the four papers](https://claude.ai/artifact/UbGX8PDKcewYFvHALNMFWB)). A negative result: no meaning-based
tolerance should replace the exact match.

### 5.4 A public set of single steps, with one premise taken away

`entailmentbank_test.py` on EntailmentBank's dev split (596 steps of two or more premises, each written by
trained annotators as one inference; 1,255 versions with one premise removed). Output:
`entailmentbank-test-2026-10-24.txt`.

| Check | Flags full steps | Flags cut steps |
|---|---|---|
| Coverage by code (every content word of the conclusion appears among the premises) | 222 of 596 | 1,210 of 1,255 |
| NLI, entailment below 0.5 | 88 of 596 | 842 of 1,255; AUC 0.817 |

On short science sentences the NLI model separates a full step from a cut one fairly well, and on the
trial's argument steps it did not separate them at all (§ 5.3): the cut there is a near-miss in wording,
here a whole premise gone. The word-coverage check catches nearly every removed premise and raises false
alarms on over a third of the complete steps (a complete step renames: *a mirror* for *a reflective object*). On
the trial's 25 steps it flags 10 of the 13 reader gaps and 8 of the 12 others. Neither is a gate. Both are
screens for free text a writer did not put in slots.

### 5.5 Four documented leaps, in slots

`historical_cases.py`; chains restated from the helper's sources (§ B of its report), output
`historical-cases-2026-10-24.txt`.

| Case | As argued | What the check does with the hidden premise |
|---|---|---|
| Kelvin's age of the Earth (1863) | refused: the case does not state the rule's condition | forces *the Earth cools by conduction alone* to be written: Perry's 1895 point |
| The Literary Digest poll (1936) | refused: same | forces *its answers represent the electorate* to be written |
| Farr's elevation law (1852) | passes | the leap is the rule (*where mortality falls with elevation, the disease spreads by air*), written in the open, which Snow's water-company figures attack |
| The Griess test, Birmingham Six (1975) | passes | the leap is the rule (*a positive test means nitroglycerine was handled*), written in the open, which the later tests attack |

**So there are two kinds of leap**, and the check handles both by refusing to let either stay hidden: a
premise missing about the case is refused until it is written; a rule too broad to be true passes and
stands as a claim, attackable, where its cases count against it. The check does not know which premise is
false. Neither did the reasoners, and the helper notes Kelvin's case has a decoy: the folk story blames the
missing heat source, while the documented flaw was conduction alone.

## 6. Recommendations

In order of dependency.

1. **Write each link of a machine-written chain in slots and check its form in code** (AM14, revised): rule
   with a placeholder in condition and outcome, its kind, the term, the case, the conclusion, any new
   premise declared. Code refuses a mismatch, a rule naming its case, a rule with no condition, an
   unconnected case, a chain that does not arrive. Evidence: § 5.1, § 5.2 (8 of 8 form-type gaps and the
   idle start), § 5.5. What it changes: the keeper's chain field becomes structured; the refutation question
   is no longer needed for the form, so no second call.
2. **A refused link goes back to its writer once, with the code's fault in words.** That is repetition with
   clarification, which his own sentence allows; a second reading of the same question without it is not
   asked. A link still refused after that is stored as refused, with the fault, and the pair's key is not
   written.
3. **No meaning-based model stands in for the form check.** The NLI model ranked the trial's gaps above its
   inferences without a gap (§ 5.3). *Without a gap* means only that the trial's reader found no situation where every sentence holds and the conclusion fails; it is not *sound* in the logician's sense, which would need the premises true. It may still order pairs for the keeper by opposition (`resonance-db-and-negation.md`).
4. **The method on rules goes in the keeper's grounding** (AM13): models fail on rules with exceptions
   (§ 3), and a form-checked chain moves every leap into a rule.
5. **Before building the retry loop, measure how often a writer fills the slots correctly**, on the
   twenty-one pairs of the machine-consciousness map (AM2): published prompting rates of 2% to 6% atomic
   chains predict many refusals. This is a keeper run and waits on his hold.
6. **A free-text screen for chains not written in slots** (the extraction's links, people's own steps): the
   word-coverage check, as a flag for a person, never a gate (§ 5.4).

## 7. What only he decides

- Whether the form check replaces the refutation question as the way the floor is tested for a machine's
  chain (AG14 names the refutation question; recommendation 1 keeps it for people and drops it as a second
  machine call).
- Whether a refused link may go back to its writer once (recommendation 2).
- AM13 and AM14 as revised.
- When the hold on keeper runs ends, and whether recommendation 5 is the first run after it.

## 8. Every kind of inference, and the method each owes

His question, verbatim: *"Just say what's generally hard for modern models to do and what the right thing is to
do here for all kinds of inferences that are logically possible? And following the method that we've ruled for
rules/cases/exceptions, all the induction related stuff, that's probably equally muddled by raw LLMs (and
humans, when uneducated). Minds need education and method to know how to do anything stringently and
carefully. Otherwise they'll just leap from neuron to neuron and it'll be a mess, not the crystallized lattice
that Deliberus should become."*

**What the evidence says about his claim** (`one-inference-per-link/report-what-is-hard-per-kind.md`, read
tags there): strong for statistical and methodological reasoning in people (brief rule-plus-example training
raised statistical answers and transferred to untrained domains; graduate fields that practise the rules
improved, chemistry did not), mixed for deduction (abstract logic training transfers poorly; pragmatic schemas
and worked examples help), and indirect for the rest. General critical-thinking instruction has a small average
effect; narrow, rule-specific training a larger one. **For models, the methods that measurably help add an
outside checker** (a solver, an interpreter, a computed Bayes step): a prose procedure the model follows alone
helps much less, and on rules with exceptions more deliberation was measured to hurt. Models propose induced
rules well and apply their own rules badly; they judge validity by how believable a conclusion is; they
neglect base rates when a description is representative; they stop at an explanation rather than the simplest
one; their analogies break on unfamiliar variants.

**So the design is method in the prompt and a checker in code, per kind** (`method_per_kind.py`):

| Kind | What the writer must state | What code refuses |
|---|---|---|
| every rule | the answers to AT12's two questions about a failed case: does it call for an explanation (no: statistical), could an explanation leave the rule standing (no: strict; yes: normic) | a rule with the questions unanswered, or a kind the answers do not give |
| normic | the exceptions it knows, each a claim (AT13) | |
| statistical | the proportion (AT1); the rule's condition is its reference class | a case outside the class as written |
| induction | each case filed under the rule (AY2); the band (AY3); from one case, the wider rule that says such cases go alike | a case that does not meet the condition; one case with no wider rule |
| abduction | the rivals that would also explain the observation (Q40's question) | an explanation with no rival named |
| analogy | the respect as a rule, *things alike in R are alike in Q*, and that the target has R | likeness with no respect written |

**Tested on six documented leaps** (`kinds_cases.py`, output `kinds-cases-2026-10-24.txt`; chains restated
from the helper's sources): the Griess test written as strict is refused with the two questions unanswered, refused again when
answered honestly (a failure could be explained and the rule left standing, so it is normic), and passes as
normic with its known exception written; Robinson's state-level rate applied to one immigrant is
refused as outside its reference class; Farr's air theory is refused until the water is named as a rival; the
2008 housing rule, induced from periods without a national downturn, is refused when applied to one; the Comet
analogy is refused until the respect is written, which is the airframe-matches-the-test premise (weaker
sourcing). **The Griess case changed the design**: written as strict it passed every form check, so every rule now
owes the answers that give its kind. ⚠ The first version of this fix (the same hour) asked a strict generalization
for *a definition or proof*: that took AT12's examples for its test. A law of nature is strict when a
counterexample would refute it, though it is neither; the test is the two questions. Corrected on his
question: *"What's the thing about \"naming the definition\"? Sounds off to me, explain it better, suspect it's
muddled, but I may be wrong"*, and his note on the pass as a whole: *"Seems like you didn't understand deep the
method rabbithole should go, the first time around"*.

**What it cannot do**: decide that a rule is true, that the rivals named are the right ones, or that the
respect named is the one that matters. Those are claims, argued in the graph, and the cases filed under them
move them over time.

**Recommendation (ledger AM15)**: every inference a machine writes names which kind it is and meets that
kind's form, checked in code; the method on rules goes in the pass's grounding (AM13). Unbuilt; the writer's
compliance is measured after his hold.

What software exists for each kind, and the design it points to (code compiles the filled slots into clingo or ProbLog, so the model never writes logic; refusals go back to the writer a few rounds): `tools-for-checking-inferences.md`, ledger AM16 and AM17, open. One piece is ruled and built the same night: several statistical generalizations for one case never reach an engine together, the narrowest counted reference class answers alone, and otherwise the rules combine by the graph's own rule (AM18, no engine combines two rules for one case; `deliberus/rules_for_one_case.py`; the tools note § 7).

## 9. The keeper's chain in slots, built and run

**Built** the night AM14 was ruled (*"Rule it and build it!"*): `deliberus/keeper.py` (`ChainLink`, `derive`,
`form_faults`, one round back), checks in `deliberus/inference_form.py`, tests in `tests/test_keeper_slots.py`.
Every key the keeper names rests on a chain whose rules are written out; a chain still refused after one round
back writes no key (`cant_tell`, refused `chain_form`).

**Run** on 20 real pairs: the 16 negation cases (`tests/fixtures/microtask_cases/negation-pairs.json`) and four
whose answer the keeper's prompt or the form trial fixes (Card and Krueger, coffee, the square, the squirrel),
through Claude Sonnet 5.5 on the plan's API credit; about 140 calls in all, 1.30 USD. Script
`one-inference-per-link/keeper_slots_run.py`; each run's output beside it, dated.

| Version | Right first time (form passed, no second call) | Passed after the round back | Key as expected |
|---|---|---|---|
| The keeper before slots, chain as free sentences (`keeper-sentences-…jsonl`) | (no check) | (no check) | **20 of 20** |
| Slots, writer fills case and rule separately (`keeper-slots-…-2026-10-26.jsonl`) | 8 | 15 | 14 |
| The same, plus *the chain must start from A* and *write in the claims' language* (`…-second.jsonl`) | 8 | 13 | 14 |
| **Writer writes only the sentences and each link's term; code builds the rule** (`…-derived.jsonl`) | **14** | 18 | 17 |
| The same, plus *a rule must say something beyond its placeholder* and *opposes implies the denial* (`…-derived-2.jsonl`) | 14 | 16 | 16 |

**What moved the first-time rate**: the redesign, not the wording. The first build asked the model to write each
sentence twice (as the case, and as the rule's condition with the term put in) and then checked that it had
copied itself; most refusals were miscopies. With the rule built in code from the two sentences the form is
right by construction, and what is left to check is substance. His word that prompted it: *"The whole thing
about making repeated model calls feels like a copout to me, why should that be necessary? Shouldn't we be able
to instruct it in whatever way such that it gets it all right the first time around? Optimize for that!"*

**What the redesign exposed**: a writer can satisfy the form with a degenerate rule (*happy* → *not happy* with
the term *happy* builds `{x} → not {x}`), so AM14's own clause *a rule with no condition is refused* is now
checked; and a chain built from declared premises alone said nothing about A, so a chain must start from A.

**The six left are one class**, and no wording fixes them inside this form: inferences that are not one rule
applied to one subject. A **restatement** (*remote work raises productivity* / *working from home makes people more
productive*, the `same` key): there is no shared subject, since the words for the subject are what changed. An
**instance generalised** (Card and Krueger to *modest minimum-wage rises do not reduce employment*): that is an
induction, which AM15 gives its own form. **Two predicates with no subject** (*happy* / *sad*): the fixture's
claims are not sentences. A Swedish pair whose two claims name different subjects. Each of these the keeper
before slots answered right. The writers' attempts to fit them show the form doing its job: the rules they built
(*Remote work raises {x} → Working from home raises {x}*; *New Jersey's {x} rise did not reduce employment →
Modest {x} rises do not reduce employment*) put the leap in the open, where it is plainly not a rule.

**⚠ The squirrel** ends `unrelated` in every slotted run although the chain passes: the writer counts no link as
asserted by the claims, and the overlap rule (one shared step the claims assert, ruled 2026-10-18) refuses
`overlaps`. That is the overlap rule meeting a one-link chain, not the slots; the expected key was this note's
own label and is open.

**Ruled the same night (AM20, *"I think this makes sense, rule it"*) and built**: a `same` pair writes no
chain but the one sentence the author of each claim would accept (AM1's consent test), refused in code when
empty; a link from one case to the general claim is an induction, with the class the case is filed under (its
membership declared as a premise), the band and the wider rule, checked in `keeper._induction_faults`. Run the same night on the twenty pairs, on his *"yes"* (`…-am20.jsonl`): **right first time on 17, the
expected key on 17**, against 14 and 16 before AM20. The restatement is now *same* with its sentence. Card and
Krueger passed after the round back, but through a loophole: the writer named *minimum wage* as the case's
subject, and the check compared it with *minimum-wage* in the general claim and saw no match. Fixed in
`inference_form.norm` (punctuation reads as a space; test `test_a_hyphen_does_not_hide_the_case_in_the_general_claim`),
after which that chain was refused (`…-card-krueger-after-hyphen-fix.json`). The instructions then said that an
induction's term is the particular the case is about, copied as the case words it (*New Jersey*), never the topic
both claims share; with that the pair passed first time with an honest chain (`…-card-krueger-term-example.json`).
The other nineteen pairs were not run again after those two changes.

**What is still lost against the keeper before slots, three pairs**: *happy* / *not happy* and *happy* / *sad*,
claims that are bare words with no subject, so no rule can be applied to anything (whether a test pair may be a
bare predicate is a question about the fixture, not the keeper); and the squirrel, whose one-link chain passes but
whose `overlaps` is refused by the overlap rule of 2026-10-18 when the writer counts no link as asserted by the
claims, a question that predates the slots.

**Sharpened instructions, measured the same night** (his question: *"Would anything in the prompt-engineering
skill help you sharpen the instructions to the model?"*). Three changes from the skill and the global rules: a
worked example of each chain form, calm wording in place of capitals, and the fixed text first with the two claims
last (so repeated calls can be cached). Rerun on all twenty (`…-am20-sharpened.jsonl`): the expected key on 18 and
right first time on 17, against 17 and 17. Two of the three examples are test pairs (Card and Krueger, the
squirrel), so the fair measure is the sixteen negation pairs: the expected key on 14 of 16 both times, right first
time on 13 against 14. **No measurable gain from the wording**; a difference of one in sixteen is within what one
model gives on two runs. Two `opposes` pairs came back first with no chain, likely from the restatement example's
*no chain*, and were corrected on the round back. **The change that moved the first-time rate was the redesign**:
8 of 20 when the writer wrote each sentence twice, 14 when code builds the rule from sentences written once.
Kept: the calm wording and the order (caching is its own reason); the examples stay until a set of pairs that
the prompt does not show can measure them.

**Subjects given and a held-out set, stopped by the spending cap.** On his *"yes"* the
bare-word pairs became *She is happy.* / *She is not happy.* and *She is sad.*, and the nine real pairs of the first
keeper stickprov became a held-out set (`tests/fixtures/microtask_cases/keeper-held-out.json`; only pair 1 is judged
by him, so it measures the first-time form rate). The run stopped after ten pairs at the router's own daily cap of
2.00 USD (`DELIBERUS_ROUTER_DAILY_CAP_USD`, counted by the local date): those ten all named `opposes`, both
subject pairs included, eight of them first time (`…-subjects.jsonl`); the other ten and the whole held-out set
came back `FAILED` and say nothing. Rerun both after midnight, or with the cap raised on his word.

**Rerun with the cap at 3.00 USD on his word** (*"yes do it"*), 03:09 to about 03:20, 2.35 USD for the day: on
the twenty, **the expected key on 19 and right first time on 18** (the keeper before slots: 20 of 20). The one lost
is the Swedish pair whose claims name different subjects (*befintliga strukturer* against *ett nytt institut*):
`cant_tell`, no rule to apply. Both subject pairs now name `opposes`. **On the held-out nine, right first time on 7,
passing after the round back on 8.** The keys moved: five of nine are now `unrelated` (one was before the slots), and pair 1,
which he judged too different to be the same, is still `same`. Whether the other moves are right is his to judge,
case by case (`…-held-out.jsonl`, with the 18 October key beside each).

**Rival answers write their question (AM22, ruled the same night: *"Excellent!"*, *"Rule and build it!"*).** The two
rival pairs of the twenty, *befintliga strukturer* / *ett nytt institut* and *raise the minimum wage* / *freeze it*,
now read `opposes` first time with no chain and the question both answer (`…-am22-rivals.jsonl`, four calls). The
first questions named their two answers (*raise it to $15, or freeze it?*), which leaves no room for *something
else* (BC9); asked to word the question as before either answer, the minimum-wage one became *What should be done
with the minimum wage?* and the Swedish one still named both. Code checks only that a question is written and ends
in a question mark; whether it names its answers is not checked yet.

## Held-out pair 1, counted by inference (Claude's reading, his verdict pending)

His question: *"How many atomic logical inferences separate them?"* A: *a piece of information becomes consciously
accessible when it gains entry to a small shared channel, the workspace* (the Anthropic text's rendering of global
workspace theory). B: *global workspace theory proposes that conscious experiences in humans occur when information
is made widely available to other parts of the brain* (Seth). Both are rules, a condition and an outcome, and one
rule entails another when the second's condition implies the first's and the first's outcome implies the second's.

**Checked by clingo** on his question *"The logic code library, can you use it to test this?"*
(`tools-for-checking-inferences/pair1_by_clingo.py`, over two systems, a human and a language model, every subset of
eight candidate premises tried):

| | A → B: three premises | B → A: five premises |
|---|---|---|
| condition | wide availability to brain parts → broadcast; broadcast → entry (only workspace contents are broadcast) | entry → broadcast; broadcast → wide availability to brain parts |
| outcome | accessible → experienced (contested) | experienced → accessible (denied by Block's overflow argument) |
| scope | none needed: any system includes humans | what holds of humans holds of every system (the open question whether the theory applies to a language model) |
| capacity | none needed: *small* is dropped | the workspace is small |

`same` needs none. A first reading the same evening gave three premises each way with the condition premises in the
wrong direction; the engine's count stands. Clingo also returned a one-premise set for A → B, B's rule stated for
every system: a premise that is the conclusion made more general, which the form check's rule against restating
the conclusion catches only when the words match.

**Played as the keeper**, on his *"Could you try to play the role of the keeper here?"*, following its prompt as
written: A asserts that entry to a small shared channel makes information accessible; B reports that the theory
ties experience in humans to wide availability across the brain. No restatement both authors would accept (A's
author writes about a language model, B's about humans). The chain needs three premises neither claim asserts, so
by the prompt's own rule (*"long and neither claim asserts any of its steps"*) the gate is `no` and the pair reads
`unrelated`. The form check agrees there is no chain: its links apply a rule to a case, and both claims are rules,
so no chain of today's links arrives at B (`check_chain`: *the chain does not arrive at the second claim*); the keeper's kinds today are strict, normic, statistical and induction, with no analogy.

**Candidate rule from the case (unruled):** when both claims are rules, the keeper compares them part by part, the
condition, the outcome and the scope, writing each bridge as a claim; `same` when every bridge is an identity,
containment when they all run one way, and otherwise the parts they share, here the theory's tie between the
workspace and consciousness. Neither the old key (`same`) nor the prompt as written (`unrelated`) says that.

**His answer, and what it corrects:** *"Yeah. Well there's certainly an ANALOGY here, and "unrelated" is
thus not really true, but..."* The engine's count answers whether one claim follows from the other, which is the
question for `same` and containment. Bearing is a different question: does establishing one change the other's
probability (the Carnap line in the keeper's prompt)? An analogy does that in one inference, so the prompt's gate rule
(*long and neither claim asserts any of its steps* → `no`) counts deductive distance where it should ask about bearing
of any kind, and it produced the wrong `unrelated`.

The analogy written as the kinds table asks (*the respect as a rule, things alike in R are alike in Q*): R, a shared
channel whose contents become available to the whole system; Q, that information in it is conscious; the source, the
human brain (B); the target, the system A speaks of, which in the Anthropic text is the language model. Its term map
is three claims, each attackable where the analogy is weak: the workspace's receivers are parts of the brain;
*accessible* matches *experienced* (contested: Block's overflow argument); what holds of humans holds of the model
(the open question). The keeper reads pairs in their source context once AM9 is built, and that context is what
names the model.

**Candidate rules (unruled):** the gate asks about bearing by any kind of inference, analogy and induction included,
and the deductive premise count decides only `same` and containment; analogy joins the keeper's kinds with its respect
written; such a pair reads `overlaps`, the respect as the one shared inference both assert in their own vocabulary,
so the blessed seven-key set needs no new key. Rejected: a key of its own for analogues, which would change the
blessed set for a case `overlaps` already holds once the respect is written. ⚠ Withdrawn the same evening: `overlaps` relates what two claims say, and an analogy relates two
cases through a shared pattern (ruling S6), so an analogy is recorded beside the key, not under it ([overlaps-and-analogy.md](https://deliberus.com/docs/research/overlaps-and-analogy)).

## 10. DeepA2 and its successors, field by field

His word, on DeepA2 being worth reading before the slots are fixed: *"ok look into it"*. Read: the paper whole (Betz
and Richardson, arXiv:2110.01509), its data structure and metrics, and in the successor, Argunauts, the checks
(`argdown-feedback`) and the design notes up to December 2026 (`argunauts-starter`, RFCs 0005, 0007, 0019 and the first
part of 0017). Addition 2 is built on his word; the other two are unruled, and none is a ledger row.

**The same design, reached separately.** A text's argument written out as numbered sentences, the model kept to words
where words are enough, a solver for the part that has a form, and the same two tests of a strict step: the end
follows, and no premise is idle.

| What is recorded | DeepA2, Argunauts | Our slots today |
|---|---|---|
| the premises, the conclusion, the steps between | yes | yes: rule, term, case, conclusion |
| who writes the logic | the model writes the formulas | code builds them from the slots, so a mistranslation cannot happen (AM16, *slots compile to the engines*, open; built for strict chains) |
| how the rule holds | strict only | strict, normic, statistical, induction |
| **whether the author said this sentence** | `explicit` on every premise | half: `stated_by` says *the first claim* or *new*, never whether the author's text says it |
| **where the author said it** | the words themselves and their position, checked against the text | nothing under a link |
| one step checked alone, and the whole | both | both |
| an idle premise | refused | refused (strict chains) |
| **premises that contradict each other** | refused | not checked: from a contradiction everything follows, so a strict chain with one would pass |
| **answers that cannot all be true together** | checked over the whole map | checked, as standing work (addition 2) |

**1. The author's own words for a sentence under a link.** Passage: *The bakery failed its inspection, and any place
that fails loses its licence until it is inspected again.* The rule *a business that fails a hygiene inspection loses its
licence* is the author's. Cut the second half and the same rule is ours, put in their mouth. Today both read `new`. The
field: the author's words for the rule or the new premise, copied, or empty. Code checks that they stand in the passage
(`deliberus/quote_tiers.py` already grades that) and marks the sentence *stated* or *reconstructed*; the model asserts
neither. It fits AM21 (*a microtask writes nothing twice*, ruled), since only the model can find the words and only code
can vouch for them, and it gives AX3 (*a reported belief is written down to its basis*) its mark *reconstructed* from a
check instead of a say-so. It needs the passage in the prompt, which AM9 (*the keeper reads a pair in its game*) asks for.

**2. Which answers cannot all be right together: standing work, with no model call.** His word on the offer, 2026-12-13:
*"Yes, make it a standing check"*. The successor gives each statement one true-or-false letter, adds what each link says
about truth, and asks a solver whether all can hold (RFC 0005 § 5.5). No formula is needed, only knowing which statement
is which. The keeper's keys say as much: *same*, two claims stand or fall together; *contains*, the whole says its parts;
*opposes*, not both. The check is `deliberus/joint_check.py`, shown by `scripts/standing_work.py clashes`.

*What it does.* Every sweep of the keeper runs it before it plans and after it reads, linking a source by hand
(`scripts/link_source.py`) runs it at its end, and the report prints its count.
Where one claim would say two things read as opposed, at least one answer on the way is wrong, or the claim contradicts
itself; the check never says which. So it orders and decides nothing (T15, a likely sign may only order the work):

- A reading made under older instructions comes first in the keeper's next sweep, the opposed pair included. That pair
  was on no queue before: an opposition gets an attack link and no resemblance link, and the queue is drawn from
  resemblance links.
- A reading made under today's instructions is not asked again. The same question to the same model is no second
  witness (R7), and he has called repeated calls *"a copout"* (AM17).
- Where no reading on the path will be made again, the clash is a person's. They say which answer is wrong
  (`scripts/versions.py take READING disagree`), and the check leaves that answer out from then on. Nothing new is stored.
- Left out of *the whole says its parts*: the sentences a machine wrote under a link (AG12), a part a reading has
  proposed is none, and a part a person added on a claim page, since 28 of the first 39 were reasons filed as parts.
- The count always comes with the number of places where a clash could have shown. Today that is small, which ends as
  more pairs are read.

*What it found*, on the live graph (measured 2026-12-13: 1,247 answered pairs, 7,954 part links): **17 places where a
clash could have shown, and 1 that did**. Its records are from the machine-consciousness map:

1. *The J-lens is an imperfect method …* has as a part *the J-lens can only identify concepts that correspond to a single token*;
2. the same claim has as a part *the researchers do not know what decides which concepts enter the J-space*, which **contains** *Seth reports that the team found signatures of a mental workspace*;
3. Seth's report **contains** *in the medication-dose example, representations linked to WARNING and dangerous become active*;
4. that example **contains** *the mental workspace contained a variety of words and phrases*;
5. *a variety of words and phrases* **opposes** *only concepts of a single token*.

The third answer is wrong, and the keeper's own reason shows how: it calls the example *a supporting instance* of the
broader claim, and *contains* means that the one says everything the other says. Seth's report says nothing about a
medication dose. ⚠ This note first called it the only wrong one. Another session had read the fifth pair among those the
keeper called opposed and found the two compatible
([one-challenge-one-home.md](https://deliberus.com/docs/research/one-challenge-one-home) § 4f, its pair 26): a workspace can hold many single-token words.
So at least two answers of five are wrong, which is why the opposed pair is a suspect like the rest. Read alone, each
answer looked sound; only the others could show it. No sweep can mend this one: two of its claims have been held at the
splitter for a person and one has been cut since, so it waits for a person, and the two commands are in `TODO.md`.

*Beside it, a fault mended.* The sweep counted its cap before it set aside the pairs whose claims the splitter has not
read. Read in the order found, the first 60 pairs of the queue are such pairs, so a sweep of four calls read nothing,
every time; in the usual order 17 are passed over to find two. A held pair now gives its place to the next.

No chain of *same* is longer than two claims yet, so the half of the check that tests sameness has had nothing to test.

**3. Premises that exclude each other, inside one strict chain.** The same check over the chain's own sentences, once
its premises have keys between them. Not worth building before a strict chain with three or more premises exists.

**What their figures say about which checks matter.** A valid reconstruction is easy to get: 72 to 73% by any one
route, and all of them when the best of 16 routes is taken. So passing the logic never shows that the added premise is the right one,
and the December 2026 instructions say it outright: *"There is no machine validator here."* They judge a premise twice,
by its fit to the text and by its fit to what is known. Ours divide the same way: the first is addition 1, the second is
the claim argued in the graph. It is also why the form check here was never offered as a reading of the link (AD7).

**What they tried and dropped, which bears on shared templates.** One vocabulary shared by all arguments was
weighed and rejected, and so was a joint check over formulas, because it would need that vocabulary: each argument keeps
its own words, and arguments meet only where they share a statement (RFC 0005 § 4, decisions 1 and 9; RFC 0019 later let
one argument borrow another's declared words for a single check). For us the meeting place is the
claim, whose identity the keeper already reads, so the joint check comes before any register of templates
([controlled-english-and-logic-the-landscape.md](https://deliberus.com/docs/research/controlled-english-and-logic-the-landscape) § 6).

## From the Topic Index

*The `CLAUDE.md` Topic Index entry that pointed here, word for word as it stood on 2026-11-15, before the index was trimmed to the warnings only it carries. The index keeps a short entry; the full text lives here.*

- **"Is the keeper's chain one inference per link?" / checking a machine's chain without asking twice / leaps in a chain** → `docs/research/one-inference-per-link.md` (2026-10-24; ledger AM11 ruled, AM14 ruled and built 2026-10-26, AM13 open). Each link written in slots (a rule with a placeholder, its kind, the term, the case, the conclusion) and checked by code: a leap can only sit in a rule written in the open. Read for form, the floor trial's 8 gaps of the form kind are refused; **a small NLI model scored the trial's inferences with a gap above those without one, so no meaning-based check stands in for the form check**. Published prompting gives fully atomic chains a few times in a hundred, so how often a writer fills the slots right is the first run after his hold on keeper runs. **Built 2026-10-26** (AM14, AX5, AM15; § 9, `deliberus/inference_form.py`): the keeper writes only the chain's sentences and each link's term, and code builds and checks each rule, the right relation on 19 of 20 real pairs and right first time on 18 (the keeper before slots: 20 of 20). A restatement writes the sentence both authors would accept instead of a chain, a generalisation is an induction link with its class, band and wider rule (AM20), and two rival answers write the question both answer (AM22); code counts which links the claims assert. Nine real pairs no prompt example shows (`tests/fixtures/microtask_cases/keeper-held-out.json`) await his judgment case by case. The redesign moved the first-time count; better wording and worked examples moved nothing measurable (AM21).
