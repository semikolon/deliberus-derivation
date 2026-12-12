<!-- Copied 2026-12-12 from https://deliberus.com/docs/research/tools-for-checking-inferences by scripts/sync_deliberus.py. The site is the source. -->

# What software exists to check an inference, kind by kind

*2026-10-24. His question, after a reply had said "deterministic code can check" the shape of every kind of
inference when the code was a trial script: "Do massive online research on what these tasks require,
whether code or AI pass/harness/prompting design to optimize for what we want. If need be we'll use model
calls. I was just curious whether there was something like SpacY or whatever such code libraries out there,
maybe something in academic papers, or on GitHub these last few years, look around for a bit." Three
research helpers' reports, saved verbatim: `tools-for-checking-inferences/report-parsers-to-logic.md`,
`report-engines-per-kind.md`, `report-harness-design.md`. Trials run here on the project's own cases:
`tools-for-checking-inferences/trials.py`, output beside it. Proposals AM16 and AM17 in the ledger, open.*

## 0. The answer

*2026-12-11: the wider history (controlled languages from Montague and Attempto to Logical English), the hybrids since 2024 in which a model writes a controlled language and fixed code checks it, a measurement of a rule-based reader on our own claims (49% read, 6% finely enough to relate claims), and what would serve Deliberus: [controlled-english-and-logic-the-landscape.md](https://deliberus.com/docs/research/controlled-english-and-logic-the-landscape).*

**Nothing off the shelf checks that one sentence is a rule's condition said of a term, the way spaCy tags
parts of speech.** What exists falls into three parts, and they fit together:

1. **Engines that compute what an inference of each kind implies, once it is written in their language.**
   These exist, are maintained and are installable in Python: clingo (rules with exceptions, and listing
   the explanations of an observation), ProbLog (rules with a stated proportion), PyArg (the argumentation
   framework the strength layer descends from). All three ran here on our own cases (§ 3).
2. **Parsers that turn a sentence into a structure code can compare.** None does our check end to end; the
   nearest are a natural-logic prover (LangPro, English only) and a parser to logical boxes (UD-Boxer, not
   Swedish). A small matcher on spaCy that I wrote today scored the same as exact matching on nineteen cases
   (§ 2).
3. **Ways to make the writing model comply.** The best-supported one is a checker in code that sends the
   model a specific error and lets it revise (§ 4).

**The finding that matters most for our design is that the slots avoid the literature's main failure.**
Every published system that checks a model's reasoning with an engine has the model write the engine's
language, and that translation is where it fails: a verifier that has the model write first-order logic
could check only 15–45% of chains (VeriCoT), and a model writing ProbLog unaided produced no valid answer in
about three cases of four (QUITE). In our design the model never writes logic. It fills slots in its own
words, and plain code turns filled slots into clingo or ProbLog input. What remains is whether the slots
are filled with true sentences, and that is argued in the graph.

## 1. What the corpus already held

The corpus had read the systems that have a model translate text into logic for a solver (LINC, Logic-LM,
SymbCoT), the Natural Program format, the step metrics ROSCOE, EntailmentBank, the NLI near-miss problem
(HANS) and two reasoning benchmarks (FOLIO, LogicBench), most of them in `one-inference-per-link/` and
`writing-out-the-unwritten/`. Defeasible-logic engines (SPINdle, DeLP) and Carneades were named as theory.
**None of the engines or parsers below had been installed or run before today.**

## 2. Checking the form of one rule application

| What exists | What it does | Fit |
|---|---|---|
| LangPro | natural-logic tableau prover; does A entail B; on the SICK set precision about 97.7%, recall 58–62% (helper read the full paper; I checked the paper exists and its abstract gives precision above 94%) | English only, Prolog and a grammar parser to install; untried here |
| UD-Boxer | rule-based parser from a dependency parse to logical boxes that mark negation and quantifiers; about 82 on English | English, German, Italian, Dutch; Swedish would need four rules written; untried |
| Attempto Controlled English (APE, RACE) | an exact check of a universal rule applied to a case, if the sentences are written in its restricted English | forces the writer into that English; no Swedish; last release 2018 |
| Grammatical Framework | the one toolkit with English and Swedish grammars sharing one abstract form | a grammar to write; nothing recent |
| spaCy or Stanza dependency parses, WordNet | the parts for a matcher of one's own | the only route that covers Swedish |

**Trial (§ 4 of `trials.py`).** A matcher on spaCy compares each word's lemma, role and head, keeps
negations and quantifier words, refuses a change of tense, and treats WordNet synonyms as the same word. On
nineteen cases I wrote and labelled, it scored 15 right, and exact matching also scored 15. It gained
*decay* for *decomposition*, and lost a Swedish sentence that differed only by a capital letter and a full
stop. Both refused every near-miss in the set (another subject, a negation, a tense, a leap in the
conclusion, the wrong reference class), and both refused a correct reordering (*decomposition is what the
squirrel smells of*) and a correct synonym WordNet lacks (*deceased*). **So on this evidence a parser buys
paraphrase tolerance and costs new errors; it does not yet beat exact matching.** The set is mine and tiny,
so this is a first look, not a measurement.

**What follows for the design.** Exact matching refuses a paraphrase loudly, and the refusal goes back to the
writer, who can repeat the rule's own words. That is cheaper than a parser and fails in the safe direction.
The parser earns its place only if real writers keep failing on paraphrase, which is measurable once a
writer runs.

## 3. Checking what each kind implies

| Kind | Engine | What the trial showed |
|---|---|---|
| Normic | clingo, PyArg (ASPIC+) | With the Griess rule and its exception written as a claim, both conclude Hill handled nitroglycerine when no exception is stated, and withdraw it when the swab touched nitrocellulose. In PyArg the exception is an undercutter of the rule, which is how the graph already treats an attack on a link. |
| Abduction | clingo | Given Farr's two rival explanations and what each would explain, clingo lists every combination that explains the observations. With only the elevation pattern, air and water both explain it; adding the deaths around one pump leaves only explanations that include water. Two limits: it listed *both together* as an explanation too, so minimality must be asked for, and it can only choose among rivals someone wrote. |
| Statistical | ProbLog | One rule with its proportion gives that proportion (0.33). **Two rules from two reference classes for one case gave 0.732**, ProbLog's noisy-or, which assumes the two are independent. The engine answers the reference-class question by assumption and says nothing. So the reference class must be a claim, and combining two must be a decision the graph records (the independence reading, ledger Q40), never the engine's default. |
| Induction | FOLD-R++ / FOLD-RM (learn default rules with exceptions from tables), Popper | Untried. Our own case arithmetic (`what-a-case-counts-for/cases.py`) already does the band; these would find exceptions among filed cases. |
| Analogy | none needed | Written as our kind requires (the respect as a rule, the target stated to have it), an analogy is a rule application, which clingo or the form check handles. The structure-mapping engine (SME) exists only in Lisp and Clojure. |

**What no engine checks**: whether the rule is true, whether the exception is true of the case, whether the
rivals written are the right ones, whether the case belongs to the reference class. Those are claims, argued
in the graph. The engines check that the kind's logic is applied right to what was written.

## 4. Making the writer comply

The harness report's five moves, ranked by evidence (sources and read tags in the report):

1. **A checker in code sends the writer a specific error and lets it revise a few times.** Measured: a model
   writing for clingo averaged 54.6% without revision and 78.0% with the solver's feedback, at about two
   revisions (Ishay and Lee, ACL Findings 2026, Table 3, which I read in the paper myself). A model checking
   itself does not help; the signal has to come from outside (Huang et al. 2024).
2. **The writer reasons in prose first and fills the slots after, reasoning fields before the verdict.**
   Already a gotcha here (*reasoning goes before the verdict*); the effect of strict formats is contested,
   so it is tested on our own passes with the same task text in both arms.
3. **Each inference declares the claims it starts from, and is checked against only those.** Our form check
   already requires the case to be the first claim, an earlier conclusion or a declared premise.
4. **No model as the gate.** Sampled candidates are filtered by code; model judges called 75–85% of
   questions useful when 44% were (the 2025 shared task on generating critical questions).
5. **Short per-kind instructions with one or two worked examples each, and for a normic generalization an exceptions
   field and a separate application to the case.** A 2,600-token reference beat a 22,000-token manual;
   most models read *usually* as *always* (Kirkpatrick and Sterken 2025, abstract checked).

**What nobody has measured**: how often a model writes one inference per link against a checked form. Our own
figure, from published prompting, is a few in a hundred for fully atomic chains without feedback.

## 5. The design this points to, and its proposals

- **The writer never writes logic** (proposed as ledger AM16, *slots compile to the engines*). It reasons,
  then fills per-kind slots in its own words; code compiles the filled slots into clingo for normic generalizations
  and abduction, into ProbLog for a statistical generalization, and runs the form check on every rule application. A
  combination the engine would make by default (noisy-or) is never used; combining reasons follows the
  graph's own rulings.
- **Every refusal goes back to the writer in words, at most three times, then the link is stored refused**
  (proposed as ledger AM17, *the checker talks back*). AM14 already sends a refused link back once; the
  evidence is for a few rounds with errors that name the failing slot.
- **Exact matching stays the form check for now**; a parser is added only when real writers fail on
  paraphrase often enough to pay for one, measured on their output.

Unbuilt, all of it, except the guard for several rules on one case (§ 7). The first measurement, when his hold on keeper runs lifts, is how often the writer fills
the slots so they pass, before and after the checker talks back.

## 7. Several rules for one case: built, ruled 2026-10-24

The red-sky trial of § 3 showed the trap: two statistical generalizations with one conclusion make ProbLog combine
them by noisy-or (0.732, above both rules), an independence it never states. Both signs can come from one
passing front, and then the front counts twice. Four proposals followed, and he ruled them the same night
(*"Ruled. Build it please. Add it to the note also."*; ledger AM18, no engine combines two rules for one case):

1. **The narrowest counted reference class answers alone** (Reichenbach): a counted rate for *red-sky
   mornings with falling pressure* replaces both broader rates, and nothing is combined.
2. **Two rules for one case never reach an engine together.** `problog_program` refuses them; the
   combining is `accrual.combine`, adding in log-odds from the base rate only where the pair was read
   independent (Q40, Q46), else counting as the better rule.
3. **A pair read as one story owes a claim between** (Q42): the two support one middle claim, which supports
   the conclusion once. Here the middle is the cause both signs point to, *a weather front is approaching*, with
   the signs under it and *it rains today* above it; Q42 as ruled names a shared observation or a generalization,
   so a cause as the middle was proposed as AM19 (ruled 2026-10-25). The module returns the pair and writes nothing to the graph.
4. **A test proves the guard fires**: the red-sky pair with a shared front never comes out above the
   stronger rule's 0.6.

Built in `deliberus/rules_for_one_case.py` with nine tests (`tests/test_rules_for_one_case.py`); a rate
nobody counted is set aside, per BC1. What it does not do yet: nothing calls it, since no pass writes
statistical generalizations in slots (AM16, open), and clingo's side, two normic generalizations for one case, has no guard yet.
ProbLog is not a project dependency; the module emits ProbLog text and computes no engine itself. clingo became one
on 2026-10-26, for strict chains (§ 8).

## 8. Where else clingo, and which model calls it could spare (2026-10-26)

His question, after the strict check was built (`deliberus/inference_form.py`, ledger AX5): *"Should clingo be used in
other places in Deliberus perhaps also? Does it make any model calls, current or planned/proposed/ruled in the ledger,
unnecessary anywhere?"*

**What settles it before any trial.** clingo computes over symbols and reads no sentence. So it can spare a model call
only where the answer follows from structure already written in the graph. Of the 32 functions in the package that ask
a model (`tests/test_standing_registry.py` lists them), every one reads what a sentence means: extraction, splitting,
attribution, titles, dates, pairing, the keeper, critical questions, the independence reading, the relevance judge.
None of those becomes a computation by itself.

**Three places where written structure would decide, Claude's reading, unruled:**

1. **A link's relevance, where a rule with standing is written under it.** The rule under a link is a reason for the
   link's relevance claim (`what-relevance-is.md` § 3b), and an argued relevance claim outranks the judge
   (`deliberus/relevance.py`, ledger Q33). So for a strict rule that passes the form check, the relevance follows from
   the rule's own strength by code, and the relevance judge need not be asked for that link. A normic rule needs one
   more step that clingo does: whether a written exception covers this case (AM16). The saving is reuse: one rule
   written once serves every link that applies it, where the judge is asked link by link. A machine-written rule weighs
   nothing until examined (AG12), so the saving starts where a person wrote or examined the rule.
2. **A holder's own contradictions and the lenses** (AX7; a lens is a setting of the contested choices, BD26). With
   strict rules and negations written, clingo lists the consistent settings of the contested choices (each answer set
   is one) and the smallest sets of one holder's stances that cannot all be true. No model reads those; a model is
   needed only where the claims are not written in slots.
3. **The missing premise between two claims** (`extraction/cross_source_premises.py`,
   `extraction/implicit_premises.py`). Before a model proposes a bridging premise, clingo can list the written rules that
   would connect the two claims (abduction over what the graph holds); the model is asked only where none is written.
   It narrows those calls, never ends them, since the crux is often a premise nobody wrote.

**Already code, no engine needed:** shared ground between two reasons (AX2), two rules for one case (AM18), the strength
calculation, a prior from its reference class (BC1), a range where dependence is unrecorded (Q48).

**The catch for all three:** each needs rules written in slots, which no microtask does yet (AM14, AM16), and writing a
slot is itself a model call. So the saving is not fewer calls per claim but calls not repeated: a rule written once,
checked by code, serves every case it covers.

## 9. Does the filled form say what the claim said? The round trip, and ours

A checked form proves nothing about the claim unless the form says what the claim says. That is the open end of every formal
check. Two papers of 2026 measure it: on logic puzzles two leading models' proofs passed 87 to 99 % of the time, while one of the
two mistranslated premises so that nothing in the result showed it (Kim and others, arXiv 2604.19459, opening sections read). And a
**round trip** (put the sentence into logic, translate back to English, put that into logic again, and let a solver compare the
two) raised agreement from 45–61 % to 83–85 % on 150 traffic rules, once a failed comparison was used to find which translation had
gone wrong (Amrollahi, Lopez and Barrett, arXiv 2604.25031, opening sections read).

**What AX5 (a strict inference gets a formal check) already does about it**: no model writes logic. The writer fills slots in its
own words and code builds the sentences, so one of the two translations is gone. What is left is whether the sentence built
from the slots still says what the claim on the page says.

**Proposed, a session's, unbuilt**: that comparison is the sameness keeper's question. For each inference under a link, the case and
the conclusion as built from the slots are put beside the two claims as written, and the keeper reads the pair; any answer but *same*
sends the inference back to its writer. It needs no new instrument, only a use of one we have. Two cautions. Agreement is evidence and no
proof, as the paper says of its own. And where the same model wrote the slots and reads the pair, it can make one mistake
twice ([when-a-second-reader-adds-anything.md](https://deliberus.com/docs/research/when-a-second-reader-adds-anything)).

## 6. How far to trust this

The engines' behaviour in § 3 was run here. The parser and harness numbers are the helpers', read from the
papers as tagged in their reports; I opened the sources for the four that carry the argument (the clingo
self-correction paper's Table 3, VeriCoT, LangPro, Kirkpatrick and Sterken) and each exists and says what
was claimed where its abstract can show it. The matcher's cases are mine.

## From the Topic Index

*The `CLAUDE.md` Topic Index entry that pointed here, word for word as it stood on 2026-11-15, before the index was trimmed to the warnings only it carries. The index keeps a short entry; the full text lives here.*

- **"Is there a spaCy for logic?" / software that checks an inference by its kind / clingo, ProbLog, ASPIC+ / the checker talking back** → `docs/research/tools-for-checking-inferences.md` (2026-10-24; ledger AM16, AM17 open; three reports verbatim and `trials.py` beside it). No parser turns open English into logic reliably; engines exist per kind (clingo for rules with exceptions and for explanations, ProbLog for proportions, an ASPIC+ library for an exception as an undercutter). Proposed: the filled slots compile to them, so no model writes logic, and a refusal goes back to the writer. Ruled and built (AM18, no engine combines two rules for one case; `deliberus/rules_for_one_case.py`): two rules for one case never reach an engine together, the narrowest counted reference class answers alone, otherwise the graph's own rule combines them. **Do not say code checks every kind's form**: two trial scripts on cases written by hand.
