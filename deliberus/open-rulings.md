# Deliberus: positions waiting for a ruling

Generated from the ruling ledger (https://deliberus.com/docs/research/session26-open-rulings) by `scripts/sync_deliberus.py`. 452 rows are open: positions a working session asserted that Fredrik has not yet ruled on. Each line is the row's own plain summary; the full row, its reasons and its evidence are on the site. Read `open-problems.md` first: that is the curated list of what is unsolved.

## Arc A — Measurement: extraction speed and the live-session budget

- **A1** How fast the paid Gemini model extracts claims from text, and how many claims it finds per thousand words.
- **A2** How fast and how densely the Claude backend extracts claims: far slower than Gemini, with about twice as many claims.
- **A3** Which Claude model the extraction backend should run, settled by timing Sonnet against the slower Haiku and Opus.
- **A4** How much one test document's extraction time varies between runs, and why a single timing therefore says little.
- **A5** Whether a higher Claude effort setting is worth turning on for extraction, when the difference sits inside normal run-to-run noise.
- **A9** Whether running extraction more often during a live session changes the ratio of waiting to talking.
- **A10** What a slow extraction run costs a live session: a longer break or a thinner map.
- **A11** That people recorded during a session break should know it, written into the session script.
- **A12** That the timing behind most of the live-session break budget rests on a single measurement.

## Arc B — Decomposition: how far to split a claim, how to judge a split (the JHU quality axes), and the tools built for it

- **B4** A research group's finding that splitting claims works best when the prompt carries a theory of what an atomic claim is.
- **B5** Three ways to judge a split claim: whether it covers the original, holds together, and has truly atomic pieces.
- **B6** That a split which leaves something out fails silently, and nothing here measures it.
- **B8** Why checking a split for omissions is a separate model call, so that no model grades what it left out itself.
- **B11** That the record keeps only the final split of a claim, so which part an objection attacks cannot be told.
- **B12** The results of one run looking for unstated premises across sources: how many it found, what it cost, how good they were.
- **B13** Why the cross-source premise sweep finds premises only at the level of a whole framing, never inside one sentence.
- **B14** That reading a text closely and reading around it each miss what the other finds.
- **B15** A correction of the reported share of unstated premises, which rests on too few arguments to mean anything.
- **B16** That finding few unstated premises fits a prompt asking for few, so it alone does not show the microtask misses them.
- **B17** That the only real sign of missed premises is hand extraction finding more per claim, in just two cases.

## Arc C — What human judgment is for

- **C1** Which kinds of remaining machine error a person can fix: something missing that nobody noticed, and a frame locked in place.
- **C2** Why asking a person to approve machine output is the worst use of their judgment.
- **C3** The four things a person contributes that a machine cannot: what is missing, a reframe, a refusal to endorse, and testimony of impact.
- **C5** The difference between consenting to something and checking it, two meanings one word was carrying.
- **C6** That the confirmed flag on links never meant a person checked them, only who wrote them, and why it was retired.
- **C7** That proposing has been built many times over in the code while checking proposals has been built once.
- **C9** Keeping votes, but only as readings of an instrument rather than as decisions.
- **C10** That a claim nobody has checked is not a lesser claim: the grey band marks it unexamined, never disallowed.

## Arc D — Canon and the two principles: seeing a position from outside, what no contribution can lose, and guards that never fire

- **D7** That the real line runs between acts that count like votes and acts that add something, not between objects and other acts.
- **D8** That nothing can be removed from the graph, but its strength scores are an aggregate a coordinated group could push.
- **D9** The separate defences of strength scores against manipulation, none yet tested against a motivated group.
- **D10** Three questions to review later: whether the strength defences hold, whether open contribution survives scale, and whether weightless contributions are honest.

## Arc E — The cognitive bias codex

- **E1** Reading a well-known chart of cognitive biases as the shortcuts minds take when forced to decide fast with little information.
- **E2** That the graph never forces a decision now, which removes one pressure that produces biased judgment.
- **E3** How four pressures behind cognitive bias each meet a feature of the graph that relieves them.
- **E4** The honest claim: the platform does not remove anyone's biases, it removes the pressures that produce them.
- **E5** The research finding that changing people's tools works better against bias than teaching them strategies.
- **E6** That favouring one's own side is unrelated to intelligence, so experts get no special gate.
- **E7** That people have no general proneness to bias, so scoring contributors for rationality would measure noise.
- **E8** That people stay blind to their own biases even after learning about bias, sophisticated people slightly more.
- **E10** That errors shared by similar people pile up rather than cancel, which makes a range of viewpoints a precondition.
- **E11** The risk that a vocabulary of named biases becomes a weapon against people instead of arguments.
- **E12** That the graph already handles a bias accusation as a standard argument form with its own critical questions.
- **E13** Never building a feature for tagging the biases of a person or a claim.
- **E14** The trap where one's own side's attacks on a person look relevant and the other side's look fallacious.
- **E15** Whether claims about persons belong in the graph at all.
- **E16** How four known failures of group deliberation apply to a live session, and what the graph does against them.
- **E17** That nothing in the graph answers polarization, and an attitude measurement added to the workshop design without asking.
- **E18** Three refusals: not importing the bias taxonomy, not claiming to debias, and never letting a model judge its own debiasing.
- **E20** The point at which a list of phrasings turns into a decision about what counts.

## Arc F — Borrowed taxonomies: when another field's categories earn a place here (assembly theory, the bias codex)

- **F1** That assembly theory and the bias codex fail as borrowed frameworks in opposite ways.
- **F2** That assembly theory claims a mechanism it cannot back, while the bias codex has no theory to argue with.
- **F3** That importing another field's categories also imports its evidence base and its unsettled disputes.
- **F4** Borrowing a field's categories without having lived through the arguments that shaped them.
- **F5** The one case where a borrowed set of categories works here, the argument forms, and its recipe for what does not fit.
- **F6** The test for a borrowed category: it earns a place only if it gives someone something to do.
- **F7** What survives when a borrowed taxonomy is rejected: the general idea behind it, one level up, can still be useful.
- **F8** That the default answer to importing another field's taxonomy is no.

## Arc G — Belief bias and the weakest assumption

- **G1** That belief bias, judging an argument by whether one likes its conclusion, is why rating logic apart from agreement can fail.
- **G2** That belief bias is strongest on bad arguments, exactly where a separate rigor rating should protect.
- **G3** That belief bias shifts what people accept rather than how well they tell good from bad, so it can be corrected for.
- **G4** Measuring each rater's belief bias by comparing their rigor ratings on claims they agree and disagree with.
- **G5** That persuasion research decides what a good argument is by pretesting, and is criticised as circular for it.
- **G6** That the critical questions of each argument form already give an independent test of argument quality.

## Arc H — Does descending change the descender: whether following a claim down to its reasons changes the person who does it

- **H2** The research on explaining how things work: sometimes it moderates views, sometimes it does nothing, sometimes it backfires.
- **H3** That explaining how something works reliably shows people how little they understand, but does not reliably moderate their views.
- **H4** That tracing a claim down humbles people more reliably than it moderates them.
- **H5** That the effect depends on where a claim bottoms out, which the graph's endpoint types already record.
- **H6** A testable prediction: tracing a claim down to its reasons moderates views more when the reasons end near checkable facts.
- **H7** That finding no difference between endpoint types would count against how those types are drawn.
- **H8** That treating sacred values differently is supported by the evidence, not merely kind.
- **H9** That breaking down a value claim is exactly the condition that failed to moderate in the research.
- **H10** That one button in the graph may both moderate and entrench, depending on what is broken down.
- **H11** That asking how something works and asking what it rests on are different prompts with different effects.
- **H12** That the benefit comes from breaking a claim down oneself, so readers get none of it and only contributors do.
- **H13** That the graph cannot check this today, since votes are yes or no and nothing measures attitude.
- **H14** A position slider asked again after someone traces a claim down, the same measure the workshop wants.
- **H15** That the risk of hardening views is invisible to every measure the project has.

## Arc I — Sustained exposure and sacred values

- **I2** A study where a month of seeing the other side's conclusions increased polarization.
- **I3** That the study showed people the other side's conclusions, not its reasons, and nobody has tested reasons.
- **I4** A study where arguments alone changed nothing, while arguments with personal stories lasted four months.
- **I5** That this study is the project's own approach as a field experiment, with the project's arm the one that did nothing.
- **I6** The finding that the backfire effect is much weaker than commonly believed, across many issues and subjects.
- **I7** The synthesis: what matters is whether people see conclusions or reasons, not how much or for how long.
- **I8** Research on sacred values: offering money or benefits for them backfires, while symbolic gestures of respect can help.
- **I9** That offering more reasoning to someone holding a sacred value acts like a material incentive, and so can backfire.
- **I10** Why accounts of how a decision affects people matter: they work as a symbolic concession to those affected.
- **I11** That the summary of where a person stands works, in structure, as a symbolic concession.
- **I12** The honest limit: a graph cannot apologise, and whether recognition built into its structure works is unmeasured.
- **I15** That the answer is never to show a gap without offering something to do about it.
- **I16** The difference between vague mixed feelings and uncertainty located at one point, which is not less certainty.
- **I17** That the graph's hinge points and worth-asking prompts already counter the drop in participation, unnoticed until now.
- **I18** That the remaining risk is any screen showing a gap with no move offered, the completeness check being the one case.

## Arc K — The two gap-types and the frame gap: gaps a map can show, and the one that lies outside its frame

- **K7** An existing way of weighing a claim through fourteen questions, which already helps people put a vague doubt into words.
- **K8** Two cautions: the questions are themselves a frame, and they must be gathered from real use, never invented.

## Arc L — Population, coupling, funding: many users are not many viewpoints, selecting for different frames, and the funding clocks

- **L1** That the population of users is itself the map of horizons, exactly and not as a figure of speech.
- **L2** That being in the same session is not engaging: one run found no pair of people actually engaging.
- **L3** That many users are not many viewpoints: a thousand readers of one community share one frame.
- **L5** That the cross-source premise sweep is the machinery for engaging other frames, and it is not wired in.
- **L6** That zooming in and out is not attuning to another view; a lens is.
- **L7** That the stranger test strips away the raw material that attunement needs.
- **L8** That each claim's source text and author are still kept in the data, only missing from what the screens read.
- **L9** Building the link back to the source first, and the lens second.
- **L10** A session in two phases, where the first forbids rebuttal, and that prohibition is what makes it work.
- **L11** Three deadlines in play at the time: a funding application, the Gemini billing and an election.
- **L12** That funding and readiness can be pursued together, but the election and readiness cannot.
- **L13** That the Claude backend lets the platform get ready without money.
- **L14** A suggestion to write the funding application draft next.

## Arc M — the gate before launch, the commit vocabulary and its instruments, and what vision.md now says (asserted after this ledger was written, 2026-08-27)

- **M2** Three reasons why the philosophy is the gate before launch.
- **M4** Using a falling rate of new discoveries as the test for when the launch gate lifts.
- **M7** That labelling commits by prefix split one motion of thinking and coding at an artificial seam.
- **M8** How a script sorts changed file paths into kinds of work.
- **M9** A safeguard in the work log: a stretch of time with no corrections counts as a warning sign, never as success.
- **M10** That documents cite the command giving a live number rather than copying the number.
- **M13** Whether the four conditions summarised in the project instructions match their source document.
- **M14** That the five consequences in the vision document read as standing orders rather than observations.
- **M16** The section of the vision document on why now: two halves of one condition, arriving within three years.
- **M17** An earlier, shorter set of tests a rule's headline had to pass, before a third test was added.
- **M18** A section of the design principles saying where the inversion principle stands and what it has been tested against.
- **M19** The stance of being a reference implementation, in the competitive landscape document.
- **M20** How a warning about invented languages fits the test that a borrowed category must give a move.
- **M21** That sweeps of the documents check whether something is written, not whether it is true.

## Arc N — the concept layer: senses, flattening, framing gaps (from 2026-09-06)

- **N1** A sixth way meanings get flattened: the model proposes an average sense of a contested word that nobody actually holds.
- **N2** The design principle that claims carry the shared core of an idea and word senses carry its personal edges.
- **N3** That the count of concepts with two senses reflects the detector, which always proposes two, more than the concepts.
- **N4** That the concept layer should record how someone's understanding of a word differs from the usual one, not describe the word.
- **N5** That who a speaker addresses is missing from the record, and that pandering means accepting different implications for different audiences.
- **N6** That whether a claim can be split is itself a judgment, so a split is a claim others can contest.
- **N8** What should happen to the answers people give when asked whether a debate is framed wrongly, still undecided.
- **N9** Why no mind should audit its own frame: motivated reasoning, and blindness to what is absent, which holds without any motive.
- **N10** Whether use eventually closes every gap in framing, and why that verdict cannot be seen from inside.

## Arc O — the terminus vocabulary: what to call the places where a line of reasoning stops, from glossary loop 2 (2026-09-14)

- **O3** When the endpoint type for a range of acceptable options earns its place, and when it is misapplied.
- **O4** That the graph could compute the kind of endpoint from its structure instead of asking someone to assert it.
- **O5** That every name for an endpoint should name a position and a direction, never an end state.
- **O7** Grouping the kinds of endpoint by who could settle them: the world, the users of a word, or nobody outside.
- **O8** That every reading of an endpoint carries the date it was read and a pointer to what was tried.
- **O9** Where the content behind an endpoint label lives: always in ordinary claims, the label only a summary read off them.
- **O11** That a computed reading can always be overturned and says so: dated, with its record of attacks shown.
- **O12** Showing what has been tried at a stopping point first, and the kind of endpoint after it as a dated sentence.
- **O13** That a part someone adds should get its weight from a machine's relevance proposal, not a flat half, or saboteurs win cheaply.

## Arc P — the Apr 5 truth-graph session, recovered 2026-09-26

- **P2** The founding idea that disagreements about probabilities should shrink once everything behind them is broken down and evidenced.
- **P3** That vague subjective impressions must not move an assessment unless they are broken down and checked.
- **P4** The baseline weights for kinds of study, from meta-analysis down to expert opinion.
- **P6** That a person's own probability estimate enters as an invitation to say what they know that the graph lacks, never averaged in.
- **P7** Whether the platform should ever show a probability, given that the strengths it computes are not probabilities.
- **P9** That the graph has no bottom, yet every answer still has a first sentence, with the gaps nearest the conclusion shown first.
- **P10** That a medical-style certainty reading could be assembled from fields the graph already has.
- **P11** That the framework admits it is contingent while still aiming for convergence, and keeps the split between facts and values.
- **P12** Whether senses of a word should merge automatically and be split by people later, and why senses are risky to merge.
- **P14** Whether the system should say it has nothing when the graph is empty, or answer from general knowledge with a caveat.
- **P15** That every answer to a query also tests whether disagreements converge as the graph deepens.
- **P16** Weighting the critical questions about a study by its sample size.

## Arc Q — what counts as evidence, and how it should enter the graph (2026-09-26)

- **Q1** That the platform answers what the evidence says, and maps but never answers what anyone should believe or do.
- **Q2** That evidence finally rests on a located encounter with the world, not on a smaller claim.
- **Q4** Treating independence as structure: sources as nodes, and inputs that share an origin counted as one channel.
- **Q5** That a claim's weight counts only independent inputs, levels off as its questions are covered, and shows how fragile it is.
- **Q6** Certainty as a third reading on the badge, graded from high to very low and never shown as a number.
- **Q7** Three linked claims for each study: its result, the body of evidence, and the claim that evidence is meant to support.
- **Q8** Retiring the ladder of study types as an input to a claim's strength.
- **Q9** Telling apart three ways to attack an argument and two kinds of critical question, so each affects strength the right way.
- **Q10** A claim that records a search which found nothing: what was searched, where, when, and how sensitive the search was.
- **Q11** Recording scope, exact locations and two kinds of provenance for empirical claims, and how faithfully a quote was taken.
- **Q12** Why the reliability of a source and the believability of one report from it are judged separately, as intelligence services do.
- **Q13** How testimony of impact enters the graph in three ways, and what each may and may not move.
- **Q14** Rewording how much authority a person has about their own mind, to fit the research on introspection.
- **Q15** That every disagreement drawn from shared evidence must be traced to a prior, a standard of proof, a model, or a piece of evidence.
- **Q16** That a standard of proof belongs to whoever asks the question, and the graph reports whether the reading meets it.
- **Q17** Grading claims about what ought to be by their own methods, and making the stakes behind evidence thresholds explicit.
- **Q18** A status meaning the evidence does not decide this, kept distinct from no effect.
- **Q19** Importing other fields' evidence frameworks only as critical questions and settings, never as fixed categories or ladders.
- **Q20** Two facts shown beside strength but never added to it: support from independent directions, and a cluster resting on nothing anchored.
- **Q21** That a microtask's measured error rate should lower confidence in everything it wrote that nobody has checked.
- **Q22** Labelling how several pieces of evidence for one claim combine: corroborating, converging, contradicting and so on.
- **Q23** That a source caught fabricating flags every claim routed through it, and passing through others never clears a source's doubts.
- **Q24** Flagging evidence that jumps more than one level, such as from a measurement straight to what ought to be done.
- **Q25** Wording rules for the evidence badge: name the rival, and never call near-neutral evidence weak support.
- **Q26** Having contributors answer a critical question before they see the current reading of the claim.
- **Q27** That under today's rule answers to critical questions barely move a claim's badge, as measured while repairing the evidence layer.
- **Q28** A register of every tunable setting, with arguments about each setting in the graph and a person deciding any change.
- **Q39** Recording which sense of a contested word each claim uses, as an input to whether a reason is relevant.
- **Q41** That probability is the strength aimed at, reached claim by claim, with the record's weight shown beside the posterior.
- **Q43** Showing, beside a sum of independent reasons, how many truly independent reasons it is worth and how the search went.
- **Q45** Counting reasons found by only one or two sources, to estimate how many reasons the search has not found yet.
- **Q53** What the graph may take as observed, so that some claim can be the first to leave its prior.

## Arc R — what would make Deliberus better, and interpassivity versus housekeeping (2026-09-26)

- **R1** That the project's bottleneck is integrating what it already has, not producing more.
- **R2** That research Claude starts on its own may open new ledger rows only by bringing as many old ones to a decision.
- **R3** Presenting rows in bundles by topic, each with a recommendation, so a sitting can rule on a whole bundle at once.
- **R4** Using walks with listening pieces as a way to make rulings, the answers recorded word for word in the matching row.
- **R5** When the long series of reviews should end, so the project can move on to trying the platform and reworking its interface.
- **R6** A test suite that checks the code against every ruled position that has a checkable form.
- **R7** That if one change to the graph's structure is chosen, it should be treating the independence of sources as structure.
- **R9** What interpassivity means here: a machine performing someone's engagement for them, which machine housekeeping does not.
- **R10** When a machine may act unasked: whether the work is a means or an end, implies someone examined it, or narrows disagreement.
- **R11** That a tidy graph looks examined, so every tidying sweep must keep the unexamined state visible.
- **R13** Pairing automatic tidying with a feed that sends uncertain cases to people, so freed attention goes somewhere useful.
- **R14** Rewording the design principle so that a click never stands in for thinking nobody did.

## Arc S — major transitions, heredity and evolvability (2026-09-29)

- **S1** A fourth kind of adversary: nobody games the system, but many variants exist and those slipping past safeguards multiply.
- **S4** That faithful copying is the variable that decides everything, with a prediction about drift over many rounds of splitting.
- **S7** How to describe the project in funding documents without overclaiming a major transition.

## Arc T — proving a machine pass reliable, and what confluence adds: the graph coming out the same in any order (2026-09-29)

- **T2** That what must stay under a limit is a background process's unexamined errors, not how much it proposes.
- **T3** How a microtask is proven reliable: a statistical bound from a random, blind-labelled sample of its output.
- **T4** That the graph should come out the same whatever order its sources and sweeps arrive in.
- **T6** Whether something a claim says only in passing should limit the claim when the claim is split.
- **T12** What a claim's strength means when the claim rests on a presupposed claim, and what a refuted presupposition does to it.

## Arc U — the AI-risk intake: coordination, four cuts of the debate, and two attractors (2026-10-01)

- **U1** That the AI race is a prisoner's dilemma or a trust problem depending on what its players believe, which shared assessment can change.
- **U2** That a claim's argument strength and its probability come apart when there are several routes to one outcome.
- **U3** Mapping the AI-risk material by hand as one cluster of sources, starting with a chain of citations.
- **U4** That a person's place on a chart of positions is read from the claims they asserted, and they alone judge whether it fits.
- **U5** A check before accusing a side of contradicting itself: different people on one side may simply hold different views.
- **U6** That knowing what is good for someone does not move a system to pursue it.
- **U7** That a machine's claim to deserve moral concern is examined like any other claim, its persuasiveness being no proof.
- **U8** Asking each position on AI risk which it fears more: catastrophe from scattered power, or dystopia from the control meant to stop it.
- **U9** That every proposed way out of the AI race should say what it verifies, and which of the two failures it leans toward.
- **U10** That believing someone else will do it otherwise helps decide which game the AI race is, and can make itself true.
- **U11** That a line a player visibly will not trade changes the other players' payoffs in the race.
- **U12** Two kinds of immunity sharing one word: shielding an act from being priced, and shielding a claim from examination.
- **U13** That how carefully a trade-off should be mapped may depend on whether a sacred value is weighed against money.
- **U14** That AI agents work on both sides, persuading and checking, and checking keeps pace only with a record to check against.
- **U15** Counting the independence of AI agents by model family and setup, not by how many copies agree.
- **U16** That against a flood of claims, checking keeps pace only by recognising the same claim in new words.
- **U17** That overseeing many agents means measuring error rates and limiting chain depth, not reviewing every output.

## Arc V — shared sensemaking: what Deliberus holds, and what it still owes (2026-10-03)

- **V1** What shared sensemaking means: a group's shared, faithful and current picture of what it disagrees about.
- **V2** Building first the act by which a person marks whether a rendering of their position is right, and supplies their own.
- **V3** Showing person by person whether anyone holds two conflicting claims, beside the community-level check.
- **V6** Building a summary of where two people agree and the few points that matter, from the votes already stored.
- **V7** Extending the check that a disagreement survives rendering from one rendering to a whole chain of renderings.
- **V8** Adding talking past each other as a reading on a pair of claims, beside genuine disagreement and complementarity.
- **V9** That two people at one map, seeing each other, create shared knowledge of it, a second reason to use it together.

## Arc W — a decision model in the pipeline, and who writes SIMILAR_TO (2026-09-26 → 29)

- **W2** The role of the fast decision model beside the slower relevance judge, and why only the judge writes into the graph.
- **W3** Storing two conditional probabilities for each link instead of a single relevance number.
- **W4** Retiring the linker's sameness link, so that only the keeper writes one.
- **W5** Whether a confident decision model may lower the weight of a link a person added until someone argues for it.
- **W6** That a wide scan for unrelated pairs is a better use of the decision model than a gate in front of the keeper.
- **W7** Asking the decision model the keeper's seven answers as four yes-or-no questions.

## Arc X — whose tokens pay for mapping (2026-10-04)

- **X1** That who pays for a mapping run, who picks the source and whose software runs it are separate questions.
- **X2** The first step toward letting people pay for mapping their own sources from their own prepaid account.
- **X3** Why free mapping needs a limit on volume: without a cost, one side could flood the graph with its own sources.
- **X5** Showing what each mapping run cost on its source, so whoever pays sees the bill and costs can be tracked over time.
- **X6** Letting a person's own assistant transcribe a named text into its owner's draft, every claim quoting the source.
- **X7** A donated run, where a person's linked account pays for a batch of owed machine work chosen at random.
- **X8** Why connecting a new source to the rest of the graph always runs on the project's own pipeline, even when someone else pays.
- **X10** Why a microtask is tied to the model it was tested on: another model's answers have not been tested.
- **X11** That a sweep the graph runs on its own is a single question on a trigger, not a long-running agent session.

## Arc Y — how good a pass must be, and which model runs it (2026-10-05)

- **Y1** How strict the quality bar for a microtask should be, depending on how much harm a wrong answer does.
- **Y2** That each microtask's set of cases with known answers is the lasting asset, while the model is replaceable.
- **Y3** The tests a new language model must pass before it may run one of the graph's microtasks.
- **Y4** That the model writing for a pass and the models checking it come from different families.
- **Y5** That the splitter writes only when an approved model answered, and every microtask records which model answered.
- **Y6** Checking every extraction for quoted passages missing from the source, and for numbers the source lacks.
- **Y7** That alternatives a claim leaves open are never written as required parts.
- **Y8** Which model answers first for which task, so the strong model is spent where cheaper ones miss things.
- **Y9b** When each of the two jobs stops: finding the kinds of fault, and sampling to prove an error rate.
- **Y10b** A review session for the microtasks that write claims, where a person reads each item beside its source.
- **Y11** Sealing two fifths of every labelled set, so that tuning on it does not inflate later tests.
- **Y12** Reporting a machine check by two rates against a person's labels, never by one agreement figure.
- **Y13** That a microtask's first answer key is the keeper's own labels on checkable questions, with others measuring the spread later.
- **Y14** A small weekly review habit that keeps checking the microtasks, with some items picked at random.

## Arc Z — what a friend's record-linkage project teaches (2026-10-06)

- **Z1b** That every machine-written claim and link carries the number of the judgment that wrote it.
- **Z2** Why deciding that two claims mean the same needs evidence beyond their wording, since every reader sees the same two texts.
- **Z4** How the machine decides whether two claims are the same: from simple yes-or-no answers, never one direct judgment.
- **Z5** That a candidate is compared with a group's members, never with a summary of the group, and sameness is never chained.
- **Z7** Why a state like retired or refused gets its own structure in the database rather than a flag, after flags failed four times.
- **Z8** That the agent surface opens with one call saying what is here, what each index covers, and how old each reading is.
- **Z9** Recording every change to the rules with what changed, why, and on whose word.
- **Z10** Running tests of how an outsider reads something on a setup that carries none of the project's own instructions.
- **Z12** Letting a microtask answer a repeated question from the record, so a repeated run pays for nothing already asked.
- **Z13** Storing embeddings packed, which would shrink most of the graph's memory.

## Arc AA — store the uses, read the meaning; word senses and a graph of real things (2026-10-06)

- **AA1** That read, never set is the storage law of the whole system: store uses and judgments, and compute readings.
- **AA2** That identity is a group of members, with names and summaries computed from the group and never compared against.
- **AA3** Whether claims should point at the exact words in their source, with the reworded version kept only as a dated rewrite.
- **AA4** That the graph of real things is a reading over the claims, never a second store.
- **AA5** A first experiment: read what each claim says is the case, write nothing, and have a person check the contradictions found.
- **AA7** What context to store with each use of a word: facts about the occasion, never guesses about the author's state of mind.

## Arc AB — a cognitive ecology, the terms of the relation, and the machine-consciousness map (2026-10-06)

- **AB1** What research shows happens when people work with today's AI models: their views drift toward one voice.
- **AB2** Using the terms of the relation instead of ecology as the public phrase for how people and machines share the work.
- **AB3** That for a machine reading a record people made, giving back is upkeep in its own interest.
- **AB4** That reasoning is shared and worth weaving, while experience and standpoint stay with the one who has them.
- **AB5** That nobody has to rank, but somebody has to hold the inheritance, with roles set by what each can see.
- **AB6** How the graph could hold the challenge that a debate is framed wrongly: by stating the shared assumption it questions.
- **AB7** A third reason why now: the medium of thinking is being reset in these months, with its terms set by default.
- **AB8** That a claim that a system is hollow inside is examined just as a claim that it deserves moral concern is.
- **AB9** Which pair of texts the map of the machine-consciousness debate starts from, and why that pair.
- **AB10** How to store a position a source says someone did not hold, so that it is never attributed to them.
- **AB12** Comparing a text that renders another with its original in one reading, and joining claims a source says twice before linking.
- **AB13** Checking after extraction whether the sentences an author says the conclusion depends on are among the stored claims.
- **AB14** Why two texts using the same contested word should share one entry for that word, holding both senses.
- **AB15** That a source's author is stored once, and an author's own statements are not stored again as reported positions.

## Arc AD — how far a premise is from the claim it is linked to (2026-10-07)

- **AD1** That a link between two texts is an argument neither author wrote, so it must carry the claim that would bridge them.
- **AD2** Storing the bridging claim on the link as a potential, which becomes a claim when somebody answers it.
- **AD3** Why a link the machine draws between texts from different debates may suggest a connection but never count as support.
- **AD4** That bridging claims recurring across links are proposed as a debate's unwritten premises, with a count of links resting on each.
- **AD5** Why asking a model to check a link it was told exists does not work: it finds a reason for whatever it is shown.
- **AD7** A ban on letting any machine verdict about whether a link is a real reason change that link, after four designs failed.
- **AD8** That naming what each machine-drawn link rests on is a standing debt, paid down by a script under a ceiling.
- **AD9** That names two texts treat as one thing are settled once per pair, as someone's claim, and go to the concept layer when contested.
- **AD10** That further claims recurring under several links are offered as a debate's unwritten premises, never trusted from one link.
- **AD11** That a link a machine guessed is shown as a proposal, with what it would rest on, and weighs nothing until supported.
- **AD12** Why a person must read the thirty test links before any accuracy figure from these experiments is trusted.
- **AD13** Writing out every link in one form: the first claim, what ties the case to a rule, and one general rule.
- **AD14** Checking how a link is written out, by code and by a blind reader, without ever judging the link itself.
- **AD15** How to tell which sentences an inference truly needs: remove each one and see whether a reader still follows.
- **AD16** Four ways the checks sort a link, from plain to not written out, saying nothing about truth.
- **AD17** How each sentence of a written-out inference is shown: as a question on the link, weighing nothing until taken up.
- **AD18** Finding an inference's sentences in the texts before making them, and storing a rule that recurs once with its count.
- **AD19** That depth comes from taking a rule in its turn when it recurs or is disputed, never writing a chain to the bottom at once.
- **AD20** A person reading the thirty written-out inferences with four answers before any rate is claimed.
- **AD21** Correcting the claim that his position was never to generate premises: that sentence was Claude's, never his.

## Arc AE — what agent-memory research says about the agent surfaces (2026-10-09)

- **AE1** That agent tools include a check the agent's harness calls at set moments, since agents rarely consult their own memory.
- **AE2** What an AI agent should see first when it checks a statement against the graph: what contradicts it and what was withdrawn.
- **AE3** What every item returned to an AI agent must include, so the agent can trace it back to its source.
- **AE4** Why an AI agent gets a small slice of the graph with a note on what was left out, instead of everything.

## Arc AF — machine proofs and the library, and what tidying may do without a checker (2026-10-10)

- **AF2** Five tests any rewriting or regrouping microtask must pass before its judgments are sampled, none needing a person.
- **AF3** That no microtask is rewarded for making a claim shorter or more like what is already stored.
- **AF4** Testing the microtask that writes out links by hiding a rule the text itself states, and counting how often it recovers it.
- **AF5** That the mark on a machine-written item opens the known faults of the microtask that wrote it.

## Arc AG — the chain inside a link: how small a step, and when the machine writes, widens and narrows (2026-10-10)

- **AG1** That a leap in reasoning may stay, but never unmarked: every link shows what has been found or examined under it.
- **AG2** That going down a link starts with finding: each level is filled the cheapest sound way, before the machine makes anything.
- **AG3** Asking every cause-and-effect link how the cause produces its effect, and answering with a chain of claims.
- **AG4** Keeping every wording proposed for a rule, with the map showing the narrowest that covers the links and the widest unbroken.
- **AG5** That the microtask writing under links acts on conditions in the graph, with every write tied to its recorded judgment.
- **AG7** Which microtasks may read a deeper inference the machine wrote, and that it weighs and caps nothing.
- **AG8** A safeguard against the machine stacking guesses: it searches real texts for a sentence before building on it.
- **AG9** Two questions asked of a sentence before anything is written under it: what makes it so, and how is it known.
- **AG10** How a chain of machine-written reasoning is checked as a whole, by checks the writer does not control.
- **AG11** How the limit on how deep the machine may write is measured, level by level.
- **AG13** Four questions that sort anything the system is asked to hold: a claim, the record, a reading, or form.

## Arc AH — what Deliberus is for, and what the sessions are for (2026-10-11)

- **AH1** What Deliberus is for at its root: humanity reasoning and deciding together well enough to come through, nobody losing their own mind.
- **AH2** The purposes of the working sessions themselves, and a habit of naming which purpose each day serves.
- **AH3** Where the statement of the project's purposes should stand in the file every session loads.

## Arc AJ — what the Tractatus says to the project (2026-10-06)

- **AJ1** How Deliberus relates to Wittgenstein's Tractatus: the same ambition, without its fixed atoms and its single mind.
- **AJ2** That a response to the invitation to reframe can land as a rival map of the same claim, drawn under the other frame.
- **AJ3** Separating links that hold by the meaning of two claims from links that hold because of how the world is.
- **AJ4** Why publishing the graph's own rules as claims can never fully let the graph judge itself.
- **AJ5** When reaching shared ground deep in a debate counts as progress: only when it settles something someone disputes.
- **AJ6** Reading the launch gate's discovery rate against how hard the platform is attacked, not per month.
- **AJ7** Two candidate epigraphs from Wittgenstein for the principle that no mind should audit its own frame.

## Arc AK — the repertoire: a philosophy-first order of intervention classes, and what follows from it (2026-10-15)

- **AK1** The seven classes of intervention, reached in order, from telling objects apart to incentives.
- **AK2** That a report that a region is framed too narrowly exists when filed, and is shown loudly once readers on other sides confirm it.

## Arc AL — one challenge, one home: where an objection lives, and agreement as an outcome (2026-10-16 to 17)

- **AL1** That the same issue has one home, and every route that raises it opens that home rather than a second store.
- **AL3** That a reason stating its joint case in its own text has those premises as its parts, counted as one argument.
- **AL4** That a reused rule is referenced, never restated, so the same fact has one address.
- **AL5** That a claim like today is Tuesday is settled by code from an explicit time and zone, never from a model's memory.
- **AL6** A quick test for where an objection belongs: if the reason were granted, would the objection still stand?
- **AL8** How the graph decides whether a reason bears on a claim: from the link and its stated grounds, never from a bare yes or no.
- **AL11** That an evaluation keeps the cases a microtask was shaped on apart from cases it has never seen.
- **AL12** That when a ruling corrects an example, the corpus tools show what the correction changes downstream.
- **AL13** Stating a forecast through the few generalisations it rests on, so shared exposures show.
- **AL14** That a named theory or school holding a position is treated as a party in reported speech.

## Arc AM — three minds, and the leap a microtask makes (2026-10-18)

- **AM13** Which rulings on rules and their exceptions the keeper's grounding block should carry.
- **AM16** How the inferences a microtask writes are checked beyond their form, and who writes the logic.
- **AM17** What happens when code refuses an inference a microtask wrote.
- **AM4** Giving each voice in a walkthrough's cast one value of its own to hold.

## Arc AN — causes of belief and the three minds: where the psychology of motivated reasoning goes in the graph (2026-10-19)

- **AN1** That every causal account of someone's belief offered as an attack is handled as a bias accusation with its four questions.
- **AN2** Testing whether the scheme microtask recognises a bias accusation aimed at a group or an ideology rather than a person.
- **AN3** That no worldview lens is built by a model playing a holder; it is made from what holders actually accept and say.
- **AN4** That reasons answering a person's own stated reasons changed belief durably where generic arguments did not.
- **AN6** Separating two causes of disagreement: different starting beliefs, which a worldview lens shows, and different standards for judging evidence.
- **AN7** Counting per debate how many critical questions were raised and answered on each side's claims.
- **AN8** Offering the same critical question on the strongest opposing claim whenever someone raises it on one side.
- **AN9** That no microtask judging a claim is told who holds it, who asks, or which side they are on.
- **AN11** The six places where two minds part: a fact, a prior, a sense, a weighting, a standard and a stake.
- **AN12** Offering a more receptive rewording when someone writes an attack, with the content and strength unchanged.
- **AN13** Storing a hidden machine guess at the causes behind a belief, never shown on a public surface.

## Arc AO — claims as testable bets: what prediction markets and the hedging literature say (2026-10-20)

- **AO1** That an unclear hedge stays in a claim's wording, flagged, rather than moving to the author's stance.
- **AO2** That a probability expressing the author's credence moves to their stance, while one describing a rate stays in the claim.
- **AO3** How to turn a claim into a checkable bet, stored as a proposal beside the claim with slots for the event, the source and the deadline.
- **AO4** That every attribution shows the holder's stance with the claim, and a quoted speaker's hedge stays with that speaker.
- **AO5** That a claim that something could happen gets its own testable forms, and failing to find a case does not refute it.

## Arc AP — the question a map holds (2026-10-20)

- **AP2** Publishing the map's readings of claims in bulk under a rule he blesses after reading some one at a time.

## Arc AR — the map as two halves turning, live (2026-10-20)

- **AR4** How the widths of the relevance bands on the map get judged at scale, probably by microtasks.
- **AR8** Whether a source page keeps offering its sections as places to start the map.

## Arc AT — normic generalizations, normative reasons, and trying rules out (2026-10-22)

- **AT4** Why a general rule about a group of people is first written as a proportion, avoiding the essentialism behind stereotypes.
- **AT5** Running a set of rules held in supposition over cases by computation, to see what they prescribe and where they conflict.
- **AT6** That a trial of a policy's consequences must name which rules about behaviour it assumes still hold.
- **AT7** That a lens includes a person's priorities among shared rules and their sense of which failures need explaining.
- **AT10** That a policy trial's output is a conditional argument, with its load-bearing and vulnerable assumptions ranked.

## Arc AU — the what-if view: a reader's suppositions, two people's lenses and a policy's rules through one door (2026-10-22)

- **AU2** The first what-if view: one branch seen from the position that disagrees, in that holder's own words.
- **AU3** That a person's worldview lens is built only from claims and marks they made themselves, never from guesses.
- **AU4** Building the dial for supposing another weighting only after a link's relevance is a claim someone can hold.
- **AU8** That the mind-meld succeeds when each holder accepts the rendering of their own position, not when anyone changes their mind.
- **AU9** Computing the four places minds part that can be supposed, and showing standards and stakes only in the holders' words.
- **AU10** That trying out a policy's consequences uses the same what-if machinery as a reader's suppositions.
- **AU11** Showing several lenses side by side with a readout per claim, never merged into one position.
- **AU12** Putting first the claims that the conclusion rests on most and that the lenses split over.
- **AU13** That granting a premise may lead a holder to reject the link instead of the conclusion, recorded as their own act.
- **AU16** That what somebody says of the conclusion itself is shown beside their reasons and never counted among them.

## Arc AV — signposts for the whole project (2026-10-22)

- **AV1** A template for tracking each assumption the project depends on, with ten fields from its wording to its review date.
- **AV2** Defining the first signpost: the gate on wider outreach, and what counts as a collaborator's report of insight.
- **AV3** Watching only the assumptions that are both load-bearing and vulnerable.
- **AV5** Writing the gate's threshold down before the 21 November demo, as the vision page asks.
- **AV6** Giving the gate's two real signposts an instrument: an anonymous count of first visits that reach a map and act.

## Arc AW — the feed reconsidered (2026-10-22)

- **AW2** That the feed invites only contributions that mean something on their own and never asks for a stance vote.
- **AW3** That no feed orders items by a raw count of stances.
- **AW4** Ranking open questions by how far an answer would move the claims resting on them.
- **AW5** Where the feed's work items come from: cases the microtasks were unsure about, plus some picked at random.
- **AW6** That a feed item may be a link, a framing question or a frame report, not only a claim, carried with its context.
- **AW7** That the reading half shows a reader the claims their position rests on and the strongest reasons against it.
- **AW8** That a measured change of mind is kept as a reading about the platform and never ranks what others see.
- **AW9** That the work half routes items by position and what a person says they know, never by a score of the person.

## Arc AX — folded routes and shared premises: where two reasons' dependence hides (2026-10-23)

- **AX6** That a claim stating a value carries its value, unit and how it was obtained, and a computed value is recomputed when its inputs change.
- **AX7** That a holder sees where their own stances conflict, and several lenses show the claims they all accept.

## Arc AZ — burden of proof, sensible priors and the causes of belief (2026-10-23)

- **AZ1** That a sentence asserting a burden of proof is filed as a claim about a prior, an owed answer, or a decision's error costs.
- **AZ2** That the status quo, a presumption or precaution never stands unargued but enters as a claim about error costs.
- **AZ3** That a demand for extraordinary evidence is filed as a claim about the claim's reference class, never as a refutation.
- **AZ4** Where the graph reads motivated skepticism without measuring any person.
- **AZ5** That once claims have starting values, a bias accusation's prior comes from its reference class and is uninformative by default.

## Arc BC — priors as standing work: what a pass may write when it seeds a claim's answers (2026-10-24)

- **BC2** What a seeded answer is, by whether a text states it or the machine made it.
- **BC4** What kind a seeded answer belongs to, and when a kind earns more than the lowest tier.
- **BC5** How a machine's seeded answer is shown to a person.
- **BC6** In what order the seeding microtask is built.

## Arc BD — saying which reference class a claim is in: the pass that sets up a claim's prior (2026-10-24)

- **BD1** What a kind is, as stored.
- **BD2** How the microtask asks which reference classes a claim belongs to.
- **BD4** How reference classes that nest or overlap combine into one prior.
- **BD5** How the pooling strength is set and how kinds are judged over time.

## Arc BF — the alignment ladder: which rung Deliberus can claim, and what the third rung needs (2026-11-02)

- **BF3** A rule and a seventh threat-model entry: the graph is never served as reward or as a published evaluation, while learning from it as data stays the use.
- **BF4** A reading over the graph that names the questions no model may decide for people, as the alignment-relevant product that needs no convergence.

## Arc BG — the literature as a distributed data structure: a JMLR editor's resignation read against the corpus (2026-11-04)

- **BG1** Which real-material register comes next after the reviews and the demo, so a review is mapped together with the thing it reviews.
- **BG3** What the project's own form of an AI review is, when a pass is designed for it, and what it is never.

## Arc BH — tools and analogies as the engines of discovery: Night Science 83 and Krauss's 761 breakthroughs read against the corpus (2026-11-05)

- **BH1** What the analogy daemon's proposed roaming signal is called, so that a reader does not hear a language model's sampling knob.
- **BH2** What the concept layer records for a term whose sense was born by analogy, so a reader can see what the word was never meant to carry.
- **BH3** Whether a model judge, handed a real scientific analogy with its outcome hidden, names the disanalogy that later broke it, before any analogy pass is written.
- **BH4** Whether the keeper's code check of a likeness refuses a respect that only names a goal both claims serve.
- **BH6** What the analogy hunt owes as standing work, so that a generalization's cases are found across the graph without his asking.
- **BH7** Whether the project's own words are held to one sense each while the graph keeps a word's many senses, and where the two touch.

## Arc BI — a generalization and its cases, calibrated from both ends: reflective equilibrium in the graph and in how we work (2026-11-06)

- **BI3** Whether an argument (premises its rule needs together) is stored as an object with its premises, or only as pairwise readings between reasons.

## Arc BJ — points of entry: every door into the graph, every home an act files in, and what crosses between the levels (2026-11-07)

- **BJ1** Whether a reason a person types into the decompose box should be filed as a part or sorted first and filed as support.
- **BJ2** Whether an objection that a reason does not bear on its claim is routed to the link's relevance claim from every door it enters by.
- **BJ3** Whether every stored value that code could recompute carries the version of its inputs, or is recomputed on read, so that it cannot go stale unseen.
- **BJ4** Whether a tie stored on both a link and the claim it names is written by one function and checked by one test.
- **BJ5** Whether a guard that protects a kind of node sits in the store, where every door passes, rather than on each route that remembers it.
- **BJ6** Where a first claim about Deliberus itself would enter the graph, chosen for what it teaches about the microtasks rather than for completeness.
- **BJ7** How an objection to a reason is sorted to its home: the reason, the link's relevance claim, or a reason of its own against the claim.

## Arc BK — arguing a reference class: how a claim's prior, its reference class and its membership show on the page (2026-11-08)

- **BK1** How the claim page says where a claim's prior comes from, and where a reader goes to contest it.
- **BK2** What a person's proposal that a claim belongs to another reference class does to the claim's prior.
- **BK3** What the wheel map shows when the focused claim is a reference class.
- **BK4** Whether the sentence a new membership claim is minted with is reworded for strangers.

## Arc BN — conditional decisions and commitments: what *if P, I will do Q* is in the graph (2026-12-11)

- **BN2** Where in a commitment's condition a decision should switch, and whose number that is.
- **BN3** What a decision claim's strength in Deliberus is, and where a choice between options with sizes is computed.
- **BN7** What an assistant or a page that reads out a person's decision from the graph may say.

## Arc BO — where a count comes from: a standard for a reference class's sources, the seeded counts re-checked, and effect sizes as counts (2026-12-11)

- **BO3** Whether counts from cases chosen by fame or interest are pooled with counts from cases sampled from a defined frame in one reference class.
- **BO4** At which level a count is filed when its cases are nested in papers, or when its source already contains an earlier counted source.
- **BO5** Which newer, larger or more complete sources found in the re-check are filed as further bundles under existing reference classes.
- **BO6** How a study that reports an effect on a scale, rather than counts of cases, can give a reference class a number.
- **BO7** How the counts filed under one reference class are combined into its rate, and what is shown beside the rate.
- **BO8** Where a likelihood ratio from published evidence goes in the graph, as against a counted rate for a reference class.

## Arc BP — one derivation, many readings: what strict logic, lenses and strengths share, and what a strength cannot carry upward (2026-12-12)

- **BP1** What exactly every reader of the graph has in common when their worldviews and standards differ.
- **BP2** What the strength calculus does when two reasons for or against one claim rest on a claim they have in common.
- **BP3** What happens at a link that reads a sign when the graph also records something else that causes the sign.
- **BP4** What stands beside a claim's strength to say how much of the question has been shown at all.

## Arc BQ — what somebody might put in: nothing thrown away, some of it to a person first, and no source that is ourselves (2026-12-12)

- **BQ1** What a person gets back when something they said holds nothing the map can store.
- **BQ2** Which contributions wait for a person before anybody else can read them, and the one exception to nothing being removed.
- **BQ3** What a text counts for when it got what it says from Deliberus.
