<!-- Copied 2026-12-12 from https://deliberus.com/docs/academic-foundations by scripts/sync_deliberus.py. The site is the source. -->

# Academic Foundations for Deliberus

A synthesis of research papers informing the design of a collaborative deliberation platform. Compiled March 2026.

**A newer synthesis integrating non-zero-sum coordination and civilizational cooperation is available in [research/non-zero-sum-economics-and-civilizational-cooperation.md](https://deliberus.com/docs/research/non-zero-sum-economics-and-civilizational-cooperation).**

---

## Paper Summaries

### 1. Scheuer et al. -- "Computer-Supported Argumentation" (Springer, ~2010)

**Source:** the project's own library, `Computer-supported argumentation.pdf`

A comprehensive survey of computer-supported argumentation systems across educational and collaborative contexts.

**Key findings:**
- Five major argument representation formats exist: linear (chat), threaded (forums), graph-based (node-and-link), container, and matrix. Each has distinct tradeoffs between expressiveness and usability.
- Graph representations are the most expressive and widely used, but suffer from scalability problems -- large argument maps become "spaghetti images" that overwhelm users.
- Ontology design is critical: too fine-grained (Rationale's 30 types) confuses users; too coarse (Athena's unclassified links) limits analysis. The sweet spot is ~10 extensible types with labeling via titles rather than palette selection.
- Three scales of collaborative argumentation: single-user, small group (2-5, synchronous), and community (hundreds+, asynchronous). Community systems need threaded organization over graphs.
- Automated analysis can check argument quality via domain-specific patterns, problem-specific patterns, and simulated reasoning (acceptability scoring).

**Relevance to Deliberus:** This is the most directly applicable survey. It maps the entire design space Deliberus must navigate: representation format, ontology granularity, collaboration scale, and automated analysis. The scalability problem of graph representations is the central UI challenge.

---

### 2. Monk & van Gelder -- "Enhancing Our Grasp of Complex Arguments" (Austhink, 2009)

**Source:** the project's own library, `enhancing-our-grasp-of-complex-arguments.pdf`

A keynote address making the case that argument mapping is a cognitive necessity, not a luxury.

**Key findings:**
- Human working memory is severely limited (~4 items), yet deliberative processes demand holding entire argument structures in mind simultaneously. This is like playing tic-tac-toe on a 4x4 grid without a board -- the cognitive load is unsustainable.
- Three compounding factors degrade deliberation: (1) cognitive biases (confirmation bias, belief preservation), (2) prose as a medium obscures argument structure, (3) disciplinary jargon creates communication silos.
- Argument maps provide seven cognitive advantages over prose: explicit logical relationships, instant structural scanning, easy detail-to-overview movement, visual significance cues, visible debate boundaries, reduced cognitive load, and integrated claims.
- The analogy to geographic maps is precise: just as maps replaced prose descriptions for navigation (enabling the first atlas in 1570), argument maps replace prose for reasoning. Both are technologies for externalizing information that exceeds working memory.
- The difficulty of creating an argument map is a direct measure of how unclear your thinking is. Prose lets vagueness masquerade as profundity.

**Relevance to Deliberus:** Provides the core philosophical justification for why a deliberation platform must go beyond threaded discussion. The working memory argument is the strongest pitch for visualization-first design. The "difficulty = unclear thinking" insight suggests the platform should make argument mapping feel natural, not academic.

---

### 3. van Gelder -- "What Is Decision Mapping?" (Austhink, 2010)

**Source:** the project's own library, `What is DecisionMapping.pdf`

A practitioner-oriented brief explaining decision mapping as an extension of argument mapping for deliberative choices.

**Key findings:**
- Decision mapping has three components: (1) making explicit the questions, options, pros/cons, arguments, and evidence; (2) producing a visual map using diagramming conventions; (3) using the map to evaluate and decide.
- Decision mapping is designed specifically for "deliberative decisions" -- choices made by weighing arguments -- as opposed to intuitive (snap) or technical (quantitative) decisions. Most important decisions are deliberative.
- The map acts as "external RAM" -- offloading cognitive complexity to a visual artifact, freeing mental resources for evaluation rather than information retention.
- Decision mapping reduces decision anxiety, creates clear records of reasoning, improves communication among teams, and keeps collaborators "on the same page."
- Distinct from mind mapping: decision mapping has unique rules, conventions, and procedures tailored to decision-making, and is more rigorous.

**Relevance to Deliberus:** Decision mapping is the applied cousin of argument mapping. Deliberus should support both pure argumentation (exploring a topic) and decision mapping (choosing between options). The distinction between deliberative, intuitive, and technical decisions helps scope what the platform is for.

---

### 4. Interview with Tim van Gelder (The Reasoner, Vol. 4 No. 2, February 2010)

**Source:** the project's own library, `Interview with Tim van Gelder - TheReasoner-4(2).pdf`

An interview covering van Gelder's intellectual journey from AI to intelligence augmentation (IA), and the practical state of argument mapping.

**Key findings:**
- Argument maps are "semi-formal" -- blending formal graph structure with natural language. This is a design challenge: maximize transparency and comprehensibility while keeping reasoning explicit.
- Maps compensate for limited short-term memory by providing a stable external representation of complex inferential webs, exploiting human visual scanning capacities. "Our eyes constitute the high-capacity bus connecting the argument map to our brains as the CPU."
- Van Gelder achieved 2-3x improvement on California Critical Thinking Skills Test using the "Deliberate Practice Hypothesis" (Ericsson) -- lots of structured practice with argument mapping tools.
- Key limitation: argument maps blend formal structure with natural language, so they are not amenable to computation (can't automatically infer or update truth values). For that, you need Bayesian networks.
- The shift from AI to IA is pivotal: rather than building artificial reasoners, augment human reasoning capacity. Argument mapping is the simplest and most impactful tool for this.

**Relevance to Deliberus:** The IA framing is exactly Deliberus's mission. The limitation about computational amenability is crucial -- pure argument maps support human cognition but resist automation. Deliberus should explore hybrid approaches: human-readable argument maps backed by computational structures (Bayesian networks, knowledge graphs) for AI-assisted analysis.

---

### 5. Yang -- "Visualizing Argumentation: Software Tools for Collaborative and Educational Sense-Making" (Book Review, 2003)

**Source:** the project's own library, `tools for collaborative sense-making, argument visualization.pdf`

A review of the edited volume by Kirschner, Buckingham-Shum, and Carr (Springer, 2003).

**Key findings:**
- The book traces a lineage from Vannevar Bush (1945) and Douglas Engelbart (1962) through IBIS and Toulmin to modern CSAV (Computer-Supported Argumentation Visualization) tools.
- "Wicked problems" (design, policy, collaborative) resist standard computational approaches; CSAV tools help groups construct shared understanding through externalized argument structures.
- Empirical evidence: groups using planning tools (Diagram, Advisor, Outline) produced more structured dialogue than control groups.
- CSAV enhances deliberation in three ways: defines deliberation as deciding where we stand on claims in light of arguments; enhances critical thinking; and improves group decision support system quality.
- Dialog Mapping (IBIS) was used for 10 years by ~50 users at Southern California Edison for planning and policy design.
- The social-technical gap remains the central challenge: technology offers communicative suppleness but lacks support for sharing information, roles, and social policies.

**Relevance to Deliberus:** Validates the core hypothesis that visualization tools improve group deliberation quality. The 10-year SCE case study is rare evidence of sustained institutional adoption. The social-technical gap warning is critical: Deliberus needs social design (roles, moderation, contribution norms) alongside technical design.

---

### 6. Chesnevar et al. -- "Towards an Argument Interchange Format" (Knowledge Engineering Review, 2007)

**Source:** the project's own library, `towards argument interchange format.pdf`

A consensus specification for an Argument Interchange Format (AIF) enabling interoperability between argumentation tools and multi-agent systems.

**Key findings:**
- The AIF core ontology defines three groups: Argument Networks (arguments and relations), Communication (locutions and protocols), and Context (participants and theory).
- Two kinds of nodes: I-nodes (information/claims) and S-nodes (scheme applications -- inferences, preferences, conflicts). I-nodes cannot connect directly to I-nodes; there must always be a reasoning scheme mediating the connection.
- Three types of schemes: inference schemes (RA-nodes), preference schemes (PA-nodes), and conflict schemes (CA-nodes). This captures support, attack, and preference relations in a unified graph.
- Node attributes include title, text, creator, type, creation date, evaluation (strength), acceptability, and polarity (pro/con).
- The AIF supports Toulmin's scheme as a special case: data, warrant, backing, qualifier, rebuttal, and claim all map to I-nodes and S-nodes.
- Three concrete reifications demonstrated: ASPIC inference engine (XML), Araucaria (AML, supporting Toulmin and Wigmore styles), and RDF/RDFS (Semantic Web).

**Relevance to Deliberus:** The AIF is the most important technical reference for Deliberus's data model. The I-node/S-node distinction -- where every connection between claims must be mediated by an explicit reasoning scheme -- enforces argument quality at the structural level. When this was written, in March 2026, the advice was to adopt AIF as the internal representation. The project decided against it: Deliberus has one kind of node for what people assert, the claim, and where the inference between two claims is written out, it is written as claims too. An export to AIF stays possible.

---

### 7. Mercier & Sperber -- "Why Do Humans Reason? Arguments for an Argumentative Theory" (~2011)

**Source:** the project's own library, `MercierSperberWhydohumansreason.pdf`

A landmark paper in evolutionary cognitive science proposing that the primary function of human reasoning is argumentative -- to produce and evaluate arguments in social communication.

**Key findings:**
- The function of reasoning is NOT to improve individual knowledge or decisions. It is to devise arguments to persuade others and to evaluate arguments received from others. Reasoning evolved for social argumentation.
- Confirmation bias is not a bug but a feature: when reasoning's function is producing persuasive arguments for your position, seeking only confirming evidence is adaptive.
- People are skilled arguers in natural contexts: they can evaluate argument strength, spot fallacies (with appropriate sensitivity to context), and produce sophisticated argumentative structures -- but only when the context is genuinely argumentative and personally relevant.
- Group reasoning dramatically outperforms individual reasoning. On the Wason selection task, individual success is ~6.25% (chance level); groups achieve ~80%. This is because groups enable the exchange and critical evaluation of arguments.
- "Truth wins" in groups: as soon as one person has the correct answer and can argue for it, the group converges. Groups can also achieve "assembly bonus" -- collectively arriving at correct answers that no individual member had.
- Group polarization occurs when all members already agree (no genuine debate); depolarization occurs when members genuinely disagree and exchange arguments.

**Relevance to Deliberus:** This is the theoretical foundation for why Deliberus should work. Reasoning is inherently social and argumentative. Individual reasoning is biased and weak; group deliberation with genuine disagreement is powerful. The platform should be designed to maximize genuine argument exchange and minimize echo-chamber dynamics. The group polarization finding is a critical design constraint: the platform must ensure diverse viewpoints are represented, not just aggregate agreement.

---

### 8. Shneiderman -- "Managing the Social Dynamics of Collective Intelligence" (Slide Deck, 2012)

**Source:** the project's own library, `collectiveintelligence-2012-shneiderman-v2.pdf`

A presentation on technology-mediated social participation for national priorities (health, education, government, environment).

**Key findings:**
- Vision for social participation technology spans three areas: national priorities (disaster response, health, education, governance), deep science (understanding social network evolution), and extreme technology (scalable, reliable, privacy-preserving systems).
- Participation follows a progression: Reader -> Contributor -> Collaborator -> Leader. Systems should design pathways through these stages.
- Key challenges: malicious attacks, privacy violations, lack of trust, failure to be universal, unreliability, and misuse by bad actors.
- Tools like NodeXL enable network visualization and analysis of social dynamics (e.g., mapping US Senate voting patterns).
- Community Response Grids (911.gov concept) show how professionals can work with empowered residents -- blending expert authority with crowd participation.

**Relevance to Deliberus:** The Reader-to-Leader framework is directly applicable for designing participation tiers. The challenges listed (trust, privacy, misuse) are the governance problems Deliberus must solve. The professional-resident collaboration model (911.gov) suggests Deliberus might blend expert moderators with crowd participants.

---

### 9. Predictive Liquid Democracy

**Source:** in the project's old library, `PredictiveLiquidDemocracy.pdf`, and not yet read for this page.

From its title it covers mechanisms for delegating voting power transitively in democratic systems, with predictive elements. Nothing in Deliberus rests on it.

---

## Interrelationship Map

```
                    THEORETICAL FOUNDATION
                    =====================

    Mercier & Sperber (7)          Monk & van Gelder (2)
    "Reasoning is social"          "Working memory is the bottleneck"
           |                              |
           |  WHY deliberation works      |  WHY visualization is needed
           v                              v
    +--------------------------------------------------+
    |            DELIBERUS CORE THESIS                  |
    |  Group argumentation + visual externalization     |
    |  = better collective decisions                    |
    +--------------------------------------------------+
           |                              |
           |                              |
    SYSTEM DESIGN                  DATA MODEL
    ============                   ==========

    Scheuer et al. (1)            AIF / Chesnevar et al. (6)
    "Design space survey"          "I-nodes, S-nodes, schemes"
           |                              |
    van Gelder (3,4)              van Gelder (3)
    "Decision mapping"            "Decision mapping ontology"
           |                              |
    Yang/Kirschner (5)
    "CSAV + social design"
           |
    Shneiderman (8)
    "Participation tiers"
```

### Cross-Paper Connections

| Connection | Papers | Insight |
|---|---|---|
| Cognitive bottleneck + social reasoning | 2 + 7 | Working memory limits explain why individuals reason poorly; social exchange of arguments compensates by distributing cognitive load |
| Ontology design + AIF | 1 + 6 | Scheuer's survey of ontology tradeoffs (granularity, domain-specificity) is resolved by AIF's core+extension architecture |
| Visualization + deliberation quality | 2 + 5 | Monk/van Gelder's theoretical argument for maps is empirically validated by the CSAV case studies |
| Group dynamics + participation design | 7 + 8 | Mercier/Sperber explain why groups outperform individuals; Shneiderman provides the Reader-to-Leader framework for nurturing that participation |
| Decision vs. argument mapping | 3 + 1 | Decision mapping (van Gelder) is a specific mode within the broader design space (Scheuer). Deliberus needs both general argumentation and decision-focused views |
| Computational limits of maps | 4 + 6 | Van Gelder notes argument maps resist computation (natural language); AIF provides the formal structure needed for machine processing. These are complementary layers |
| Confirmation bias as design constraint | 7 + 2 | Mercier/Sperber show confirmation bias is inherent to reasoning; Monk/van Gelder argue maps help counteract it by making the full argument structure visible |

---

## Most Actionable Ideas for Deliberus

*Written in March 2026, from the nine papers above and before anything was built. Where the project later went another way, the item says so.*

### Tier 1: Core Architecture Decisions

1. **Adopt AIF as the data model** (Paper 6). The I-node/S-node distinction with explicit reasoning schemes enforces argument quality structurally and enables interoperability with future tools. *Not adopted: see paper 6 above.*

2. **Dual-layer representation** (Papers 4, 6). Human-readable argument maps on top of machine-processable AIF structures underneath. This resolves van Gelder's observation that maps resist computation -- the visualization is for humans, the graph is for AI.

3. **Support both argument mapping and decision mapping modes** (Papers 1, 3). Arguments explore what is true; decisions choose what to do. Different views of the same underlying data.

### Tier 2: Interaction Design

4. **Graph representation with aggressive scalability solutions** (Papers 1, 2). Graphs are the right default, but Deliberus must solve the spaghetti problem. Techniques from the survey: filtering by acceptability threshold, local views (DebateGraph-style focus+context), mini overview maps, and semantic zoom.

5. **Reader-to-Leader participation tiers** (Paper 8). Design for passive reading, active contributing (adding claims/evidence), collaborative structuring (organizing argument maps), and leadership (moderating, synthesizing).

6. **Moderate ontology granularity** (Papers 1, 6). Start with ~8-10 extensible types. Use AIF's core+extension model: claims, evidence, inference, conflict, preference as core; domain-specific types as extensions. *What was built: claims of a few kinds, questions, and nine kinds of link between claims.*

7. **Design for genuine disagreement** (Paper 7). The platform must surface opposing viewpoints and counterarguments. If all participants agree, reasoning degrades (group polarization). Consider adversarial pairing, mandatory counterargument prompts, or devil's advocate features. *Later evidence narrows this: a month of following the other side's opinions made people more polarized, and what helped was meeting the other side's reasons from a person. So: their reasons, never their flags.*

### Tier 3: AI-Assisted Features

8. **Automated argument analysis** (Paper 1). Use pattern detection for: circular arguments, missing rebuttals, unsupported claims, and argument strength assessment. Scheuer's taxonomy (domain-specific patterns, problem-specific patterns, simulated reasoning) provides the roadmap.

9. **AI-assisted argument extraction** (Papers 2, 4). Natural language arguments in prose are hard to parse. Use LLMs to help users extract argument structure from existing documents, discussions, or meeting transcripts into the structured AIF format.

10. **Epistemic vigilance support** (Paper 7). Mercier/Sperber's concept of "epistemic vigilance" -- evaluating both source reliability and argument coherence -- can be operationalized: source credibility indicators, coherence checking, and fallacy detection.

---

## Tensions and Open Questions

### Formality vs. Accessibility
Papers 1 and 4 identify a fundamental tension: formal argument structures enable analysis and computation, but informal natural language is how people actually think and communicate. Deliberus must find the right level of structure that improves reasoning without creating adoption barriers. The AIF's I-node/S-node model may be too formal for casual users.

### Individual Bias vs. Group Wisdom
Mercier & Sperber (7) show individuals are hopelessly biased but groups are remarkably effective. However, groups only outperform when there is genuine disagreement. How does Deliberus ensure diverse participation without descending into unproductive conflict? The survey (1) notes that community-scale systems typically need more rigid structures (threads over graphs) to manage coordination -- but this may sacrifice the visual advantages that Monk/van Gelder (2) argue are essential.

### Scale vs. Depth
The systems in Paper 1 split into small-group (deep, synchronous, graph-based) and community (broad, asynchronous, threaded). Can Deliberus bridge these? Decision mapping (Paper 3) works best in small teams; collective intelligence (Paper 8) works best at scale. The platform may need distinct modes for different scales.

### Computational Argument Processing
Van Gelder (Paper 4) notes argument maps blend natural language and structure, resisting computation. The AIF (Paper 6) provides formal structure, but the natural language content of nodes still requires NLP/LLM processing. In 2026, LLMs make this tractable -- but the question of how much AI assistance is helpful vs. how much short-circuits the critical thinking benefits (Paper 4's Deliberate Practice Hypothesis) remains open.

### Motivation and Adoption
Shneiderman (Paper 8) identifies the participation challenge but the CSAV case studies (Paper 5) show most adoption has been in education or small organizational settings. Large-scale public argument mapping has rarely succeeded (DebateGraph being a notable exception). Deliberus needs a compelling "why should I use this?" answer that goes beyond "it's better for reasoning."

---

## Later Literature Touchpoints

### Procaccia, Konya, et al. -- "Using Collective Dialogues and AI to Find Common Ground Between Israeli and Palestinian Peacebuilders" (FAccT '25 / arXiv:2503.01769, 2025)

**Key findings:**
- Reports collective statements from an AI-assisted dialogue with Israeli and Palestinian peacebuilders: five demands to world leaders with **at least 90% agreement on every side**, and five messages to residents with at least 84%.
- Utilizes **bridging-based ranking** (Diverse Approval / group-aware scoring) to surface statements that resonate across deep divide lines.
- Shows that bridging between *statements* can be computed, and that it can find common ground the participants had not seen.
- The peacebuilders chose to take part, and there was no comparison group.

**Relevance to Deliberus:** Evidence that bridging works under the hardest conditions, at the level of statements. Bridging between *reasons* is the step Deliberus adds, and nothing here tests it. The paper is a template for ranking and for experiments in finding cooperation.

---

### Klingefjord, Lowe & Edelman -- "What are human values, and how do we align AI to them? (Moral Graph Elicitation)" (arXiv:2404.10636, 2024)

**Key findings:**
- Introduces **Moral Graph Elicitation (MGE)**: using LLMs to interview humans and map their values into directional graphs ("value A is wiser than value B in context C").
- Found that a representative sample of 500 Americans often felt well represented by the process and regarded the final moral graph as fair, even when their own value was not selected as wisest.

**Relevance to Deliberus:** Provides a close precedent for the convergence thesis: values that appear irreconcilable as abstractions can be elicited, compared, and reconciled in context-aware reasoning graphs.

---

### Twelve books from one video, read against the corpus

Read from reviews and critics, none from the books themselves; Claude's reading, nothing ruled. The
argument for each line is in [research/twelve-books-read-against-deliberus.md](https://deliberus.com/docs/research/twelve-books-read-against-deliberus); the first four were read first in
[research/four-books-the-corpus-had-not-read.md](https://deliberus.com/docs/research/four-books-the-corpus-had-not-read).
The same in plain words, with everyday cases and the minute in the video:
[research/twelve-books-in-plain-words.md](https://deliberus.com/docs/research/twelve-books-in-plain-words).

| Book | What it bears on here, in one line |
|---|---|
| Ziliak and McCloskey, *The Cult of Statistical Significance* | no critical question asks how large an effect is; a claim's strength says how well it has stood and not how much it matters |
| Woodward, *Making Things Happen* | the theory under how wide a rule may be; a likeness is a generalisation that survives a change of field |
| Lakatos, *Proofs and Refutations* | a step of an argument can be written into the claim as a condition; how a claim changed when attacked is not recorded |
| Hofstadter and Sander, *Surfaces and Essences* | placing a use under a sense and seeing a kinship are one act at two distances; the book gives no test for a wrong likeness |
| Lakoff, *Women, Fire, and Dangerous Things* | one word with several models that usually agree, a shape the concept layer cannot hold; edge cases as the probe |
| Toulmin, *The Uses of Argument*, with Hitchcock's defence | a step claims that some rule holds, so a rule that falls does not take its link with it |
| Ashby, *An Introduction to Cybernetics* | the law under the answer *does not fit*, under variety among contributors, and under reuse as the way checking keeps pace |
| Paul, *Transformative Experience* | an argument for mapping what surrounds an experience and not the experience; a report of a hard choice should say whether its author made it |
| Scott, *Seeing Like a State* | his remedy is largely how the graph is written; his four conditions are the clauses of the constitution nobody has written |
| Gigerenzer and Selten (eds.), *Bounded Rationality* | outside support for letting one argument stand as its weakest premise; every stop rule should say where it was measured |
| Jullien, *A Treatise on Efficacy* | how the project acts in the world, and, in his last chapters, the manipulation the product is built against |
| Mercier and Sperber, *The Enigma of Reason* (see also paper 7 above) | separate the one who builds a case from the one who judges it; the strong results are for problems with a showable answer |

---

### Analogy in working science, and tools as the engine of discovery

- **Dunbar, "How scientists think" (1997)** — four molecular biology labs coded for a year: 99 analogies in 16 meetings, 2 outside biology, both used to explain. Far kinship is rare and explanatory; the analogy daemon should expect that proportion.
- **Mitchell, Night Science 83 (2026) and "Abstraction and Analogy-Making in AI" (2021)** — analogy as the constant, mostly unconscious mapping of the new onto the known; the skill is judging a connection, not making one; models are not yet good judges. The daemon's two-pass reason, from Copycat's co-author.
- **Krauss, *The Engine of Scientific Discovery* (2026) and the HSSC 2026 dataset paper** — 761 major discoveries, almost all enabled by a recent tool or method; a third within four years of the tool, half within ten; multiples as the norm. A measured base rate under the success prior's condition (b), with the caveat that the coding is one author's and conditions on success.

Reading: [research/tools-and-analogies-as-engines-of-discovery.md](https://deliberus.com/docs/research/tools-and-analogies-as-engines-of-discovery).

## Every load-bearing reference, one line each

*Moved here from CLAUDE.md on 2026-11-15, word for word except two dated notes: one line per source,
stating what Deliberus does with it rather than the affinity. CLAUDE.md keeps only the lines a session
would otherwise get wrong. The papers analysed at length are the summaries above.*

**Argumentation theory — the ontology's direct ancestry**
- **Walton, argument schemes** — shipped in `schemes.py`: classifies every relationship edge, and its
  critical questions **are** the contribution mechanic. Corrected from closed table to **open curated
  set** (his own field test: 37% initial no-fit), with a `does_not_fit` confession value, Aug 2026.
- **Dung, abstract argumentation frameworks / ASPIC+** — the ancestry of the strength layer. We do
  **not** use Dung's in/out extensions; we use gradual semantics on a bipolar framework.
- **Potyka, QEM (KR 2018)** — the live strength computation for the general questions asked of a link. Reasons add in log-odds instead, Potyka's logistic semantics in offset form, over the reasons read as independent (`deliberus/graph/accrual.py`, `docs/research/how-independent-reasons-add.md` § 10). Each link feeds its supporter's own computed strength times the link's relevance, recursively, closing the
  old divergence of feeding one counted number per link. QEM itself has no link weights; the product
  with a link weight comes from later edge-weighted variants, closest to ours Yin, Potyka et al. 2025,
  who read the weight as relevance (`docs/research/strength-calculus-literature/`). Still ours: offsets rather than
  raw degrees (an unexamined claim adds nothing), and one iteration where his is a fixed point (the live
  argument links hold no two-cycles, measured 2026-09-28). ⚠ 2026-10-25 (ledger BD16): a part link carries no strength
  to its whole, so QEM's parts channel is switched off (`PARTS_CARRY_STRENGTH` in `deliberus/graph/badge_inputs.py`).
- **Nouioua & Risch, necessary support** — an attack on a required part induces an attack on the whole,
  and the correct behaviour is a **ceiling, not a sum**. It shipped as `support_semantics` and removed the
  reward for splitting a claim. A part passes no strength to its whole at all, so the
  ceiling no longer acts there. The idea survives inside an argument, where the premises are needed
  together: they combine as a conjunction, and where nobody has recorded how they depend on each other the
  result is a range, with the weakest premise as the figure shown.
- **arXiv:2603.06067 (2026)** — attackers and supporters aggregated in three independently
  constrainable stages; supplied a ready-made ontology constraint (no argument both supports and
  attacks one target — measured live at zero violations).
- **Hansen & Walton, and the Visser group's field test** — the empirical source for the open-set
  correction: **37.1% of real arguments fit none of the 14 schemes**, and Appeal to Fairness was
  discovered by *tripping over it in a corpus*, not by noticing an empty cell. Nothing in the taxonomy
  predicts a missing scheme, which is why `does_not_fit` is a confession channel rather than a
  catch-all.
- **Katzav & Reed · Wagemans' periodic table** — the generative-basis attempts: reduce
  scheme-completeness to enumerating relations of conveyance, or derive a closed factorial space
  (2 × 2 × 9). Measured on the same corpus, the a priori exhaustive system covered **less** (17%
  residue vs 3%), which is why we run a curated open set rather than a derived one.
- **Scheuer et al., computer-supported argumentation review** — two findings we are inside: a
  **~30-type ontology confuses users while too coarse limits analysis, with the sweet spot around ten
  extensible types** (we run nine kinds of link from claim to claim), and **graphs are the most expressive representation but
  hit the spaghetti problem at scale** — the hairball, named by this field before we met it.
- **Yu (Informal Logic 2025)** — linked vs convergent support may be readable off scheme structure
  rather than hand-tagged; our usable proxy is same-target-same-scheme.
- **The words for a step, as used here**. **Inference**: any step from premises to a
  conclusion; the rule that licenses it is a *rule of inference* (modus ponens is one), Toulmin's
  *warrant*. A step at its floor is one inference, one stated rule applied once (AG14's third clause,
  ruled the same day). **Deduction**: an inference whose conclusion cannot be false if its premises
  are true. **Induction**: from instances to a generalisation; the conclusion can be false with every
  premise true (Pollock's case where a whole exceeds its parts, by the count of instances).
  **Abduction**: to the best explanation (Peirce). **Defeasible inference** (Pollock): reasonable, and
  withdrawable when more arrives; Walton's schemes are patterns of these, and most steps in the graph
  are this kind, not deductions. Whether a step at the floor is a deduction depends on its rule.
- **Pollock, "Defeasible Reasoning and Degrees of Justification" (2010) · Prakken, accrual (ICAIL
  2005, 2019)** — read in full: neither sums two reasons for one claim. Pollock gives a
  claim its best reason and writes any lift as a third reason about the pair, attackable; Prakken's
  first principle is that an accrual's strength cannot be calculated from its elements. Deliberus now
  starts where Pollock does, since the best argument stands alone until somebody has read the others as
  independent of it. Only then do they add, and that sum is the gradual-semantics tradition's
  (`docs/research/pollock-against-accrual-and-the-overlap-check.md`, `docs/research/how-independent-reasons-add.md`).

- **List & Pettit, the discursive dilemma** — shipped as `GET /claims/{id}/discursive-dilemma`:
  premise-votes and conclusion-votes can diverge, so a majority on every premise need not be a
  majority on the conclusion. Also the judgment-aggregation instance of the sheaf-gluing failure
  (overlapping decomposition subtrees that cannot be glued **are** contextuality).
- **AIF, the Argument Interchange Format (Reed, Visser et al.)** — recommended by our own academic
  analysis as a data-model foundation, and **deliberately not conformed to**: the agent-readable
  surface is markdown-primary and Deliberus-native, because the reader is a language model and content
  does the work. Interop offer, if wanted: nanopub export at the fact layer.

**Extraction and claim identity**
- **Claimify (Microsoft Research)** — the decompose/decontextualize split descends from it. Our
  divergence is documented: Deliberus needs opinions **plus their premises**, not only verifiable
  factual claims.
- **Wanner et al. (JHU, DnDScore line)** — decomposition quality comes from **theory in the prompt**
  (Russell's logical atomism + neo-Davidsonian event semantics); their pure-syntactic arm scored
  **worst**. Gave us coverage / coherence / atomicity as vocabulary. Built here as
  `decompose_claim.py`, which writes the parts it finds into the graph, marked as a machine's.
- **Bar-Haim et al., key point analysis (ACL 2020)** — the compression ceiling: seven key points
  written **blind** cover **72.5%** of 6,515 arguments (one covers 41.3%), saturating; **22.8%**
  human-ambiguous. So reuse is front-loaded and the residual quarter is where the crux lives.
- **van der Meer et al., diversity in argument summarization (2024)** — the ceiling's qualifier:
  key-point systems degrade specifically on LOW-frequency key points, and in several datasets more
  than half of noun phrases are unique to infrequent arguments — the tail holds the novel content.
  With Bar-Haim this gives the two-regime curve: the head saturates, the tail never closes
  (`docs/research/saturation-and-the-long-tail.md`).
- **Heaps' law · Chao estimation · Good-Turing** — the two mathematical families for
  distinct-content growth (unbounded-but-decelerating types vs bounded richness estimable from
  rare-item counts), and the source of the proposed **Good-Turing novelty rate**: P(next
  contribution is distinct) ≈ the singleton fraction, free from mint-time dedup.
- **Cross-document event coreference (ACCI 2025 et al.)** — the matching ceiling: **88.4% / 85.2%**
  clean, **~70–77%** messy. And a frontier model asked *directly* underperforms the collaborative
  architecture by ~10 F1 — so normalise-then-match, never ask-the-model.
- **SemEval-2025 claim matching** — production-scale, 206k claims / 27 languages, and it calls
  decontextualisation **normalization**: the enabling preprocessing, not an obstacle.
- **Biological taxonomy (Franz & Peet)** — `sec.`-indexed identity, five graded articulations
  (congruent / includes / overlaps / excludes) instead of binary sameness, and lump/split reconciled
  through the **children** — the one-step invariant discovered independently.
- **Entity resolution (Gruenheid et al., VLDB 2014)** — merge/split/move as incremental repair;
  arriving evidence fixes old linkage errors, which makes new contributions the natural split trigger.
- **Semantic Web `owl:sameAs`** — the dark twin: 3–20% erroneous links, one closure falsely unifying
  **177,000 names**. Identity propagates errors as efficiently as benefits, hence no silent transitive
  chaining.
- **WordNet / OntoNotes sense granularity** — human agreement **56% fine vs 91% coarse**, and for 96
  of 191 words no reliable middle exists. OntoNotes *chose* granularity to hit agreement; our better
  dial is **demand-driven** — split a sense when claims using it diverge downstream.

**Formal methods**
- **Lean / mathlib** — the sorry model (a gap is a first-class contribution point), the `@[simp]`
  reuse flywheel, deprecation over deletion, and the case that names the flywheel's condition:
  matching is decidable there **because Lean has types**.

**Reasoning psychology — what humans actually do**
- **Mercier & Sperber** — the argumentative theory: reasoning is largely post-hoc, so auto-generated
  premise chains find the rider's story rather than the elephant's motivation. This is why Claude's
  March 2026 research argued against full recursive auto-decomposition. That was never the founder's
  position, and the project went the other way: the machine may and should write out the deeper steps, as
  the smallest inferences it can, each marked as the machine's and open to attack, with the writing
  quality-controlled (`docs/research/the-chain-inside-a-link.md`).
- **Kahan** — in his studies, people who scored higher on reasoning were **more** polarized on contested
  questions. (Others found the same; one large replication, Persson et al. 2021, did not.) The exception was
  **curiosity**: science-curious partisans chose to read the article that went against them, by 20 to 44
  percentage points. That measures reading, not changed minds. Deliberus is comprehension capacity
  industrialised, so curiosity is a precondition on the wager, not a growth topic.
- **PACE (Gruber & Ranganath)** — a gap yields curiosity only when appraised **closable**, and
  anxiety-inhibition when not. The mechanism under *no gap displayed without a move offered*.
- **Zurn & Bassett, *Curious Minds*** — curiosity as a practice of CONNECTION, not acquisition
  (knowledge-network building, measured as Wikipedia walk signatures: busybody · hunter · dancer);
  the contribution act IS the curious act, and the dancer — joining two structures so both change —
  is bridging's cognitive-style name (`docs/research/curiosity-as-connection-zurn-bassett.md`).
- **The animal uncertainty test (dolphins, macaques, rats)** — the "not sure" lever gets pressed
  only because it pays smaller-but-positive: a confession channel exists only if confessing pays,
  which is the incentive half the confession principle lacked
  (`docs/research/reflection-and-the-graph.md` § 4).
- **Stanovich, West & Toplak** — myside bias is **independent of cognitive ability**: no expert gate.
  And there is **no general bias-proneness factor**, which kills contributor-rationality scoring
  empirically rather than on values.
- **Belief bias, and its ROC refinement** — people endorse believable conclusions as valid, more
  strongly on **invalid** arguments: the named mechanism by which **two-axis separability** (our
  most-novel-least-tested assumption) would fail. Believability shifts the *threshold*, not
  discrimination, so it is calibratable — measurable per rater with no new instrument.
- **Bail · Kalla & Broockman · Wood & Porter** — the durable-change variable is neither dose nor
  duration but **flag versus reasons**: a month of opposing conclusions increased polarization;
  arguments alone were null; arguments plus non-judgmental narrative held at four months; backfire is
  far weaker than folklore.
- **Feinberg & Willer, moral reframing** — conservatives support environmental policy far more when
  it is framed around *purity* rather than *harm*, and people **recognise** a reframed argument as
  more persuasive once shown it, while rarely producing one themselves. That asymmetry is the
  worldview-lens mechanism's empirical warrant: the work is in the translation, and the audience can
  tell it worked.
- **Ginges & Atran** — on sacred values, material and argumentative pressure produces outrage while
  **symbolic recognition** produces flexibility. Makes the sacred re-scope empirically correct, and
  impact testimony the concession channel.
- **Fernbach et al. (contested)** — mechanistic explanation moderates while enumerating reasons does
  not; three preregistered replications nulled the attitude effect and one large study reversed it.
  Held as the **entrenchment hazard**, invisible to our whole instrument suite by construction.

**Collective deliberation**
- **DeliData (2023)** — 64% of groups found better solutions than individuals.
- **Sunstein** — the four failures of deliberating groups (amplification, cascades, polarization,
  hidden profiles). Minted claims are anti-hidden-profile; *nobody has said X* is anti-cascade;
  polarization has no structural answer.
- **Parisi et al., DeepMind facilitation (FAccT '26)** — LLM facilitation did **not** improve consensus
  (N=879, real money) yet participants **preferred** it while it shifted allocations up to 5.5pp. Two
  consequences: **preference is worthless as an evidence proxy**, and the culprit is *summarising*
  specifically, while their question-asking arm was clean.
- **"Argument collapse" (arXiv:2606.01736, 2026)** — LLMs summarizing long-form public debate
  flatten it toward the consensus middle, with tail arguments vanishing entirely — the
  convergence-illusion hazard measured at the summary layer, and the reason every summary door
  Deliberus itself serves needs the inspectable-synthesis machinery (threat-model entry 3d).
- **Hennink, Kaiser & Marconi (2017), code vs meaning saturation** — themes saturate at ~9–12
  interviews, *understanding* them needs 16–24+: independent numbers for claim-level saturation
  arriving early while edge-, evidence- and meaning-level growth continues — the nodes-to-edges
  shift, measured in another field.
- **Blair, de Raaij & Procaccia (2025)** — improved Polis-style bridging of **statements**, and
  explicitly not of **arguments**. The clearest statement of the gap our bridging signal claims, from
  the people who pushed the statement version furthest.
- **Community Notes** — the ideological-Turing-test incentive in production: publication is the
  reward, cross-tribal agreement the gate.
- **Pol.is** — bridging measured on statements; we extend it to reasoning.

**AI safety and the checking layer**
- **Bengio / LawZero, *Safety from Honesty*** — independent convergence on a statement/provenance
  substrate, and its own text documents the normative punt our human-side layer fills.
- **Jagged Judges (arXiv:2608.12645)** — every frontier judge flips under pressure (25–71% scripted,
  62–91% adaptive) and flips are **net-corrupting**. Our architecture blocks it: verdicts are records,
  challenges become objects, response is deterministic.
- **Hackenburg et al.** — AI out-persuades expert human persuaders (n≈19,000), mechanism is
  **information throughput**. Hence *checking that keeps pace with persuasion*, not faster decisions.
- **Irving et al., AI safety via debate** — the ancestor of the checking-layer thesis: two systems
  arguing before a weaker judge. Our divergence is the judge — theirs is a human at the end, ours is a
  persistent record with deterministic aggregation, which is why judge wiggle does not reach us.
- **Barnes & Christiano, obfuscated arguments** — decomposition is itself an attack surface: error can
  be spread thin across many barely-checkable subclaims. Standing threat-model entry, mitigated by
  stability-under-redecomposition and explicit `undecided`, never closed.
- **Tessler et al., the Habermas Machine** — the same lab's earlier work and the lineage of the
  facilitation study above; it writes the *group's* statement, which Deliberus declines to do. What Deliberus
  does write is an answer to one reader's question, with its sources attached and what it left out counted.
  Whether that avoids the steering effect is open and testable.
- **Correlated Errors (ICML 2025)** — models agree on wrong answers more than chance, and correlation
  **rises with accuracy**: cross-model consensus is weakest exactly where it matters.
- **Cognitive commons (arXiv:2607.29380)** — the validation tether, and detect-but-defer (80.7%
  detected, followed anyway) — the missing link is **articulation**, which is what addressability buys.
- **SciencePedia / LCoT (arXiv:2510.26854)** — same diagnosis as ours verbatim (*"prioritizes
  conclusions but omits the reasoning chains"* — the **dark matter of knowledge**), but its filter
  retains **only verifiable endpoints**, the mechanism our domain lacks. Diagnosis transfers, pipeline
  does not.

**Philosophy — the traditions the ontology answers to**
- **Frege (sense vs reference) · Kripke (identity as discovery) · Wittgenstein (family resemblance,
  use-relativity)** — the sameness fork: embedding similarity gestures at *reference* while the
  contested distinctions live in *sense*, and merging **stipulates** what should be **discovered**.
  Wittgenstein supplies the operative test — two claims are the same iff used the same way — which is
  our demand-driven granularity dial.
- **James, the pragmatist maxim** — *a difference that makes no difference is no difference*: the
  downstream-divergence split alarm is this, and it is why the alarm is the granularity-**setting**
  mechanism rather than only a safety net.
- **Gadamer** — understanding is a fusion of horizons happening *in* the encounter, so pre-clustering
  does not merely risk error, it can **prevent the event from occurring**. The reuse flywheel's own
  cost, stated from the hermeneutic side.
- **Merleau-Ponty (radical reflection) · Marcel (two reflections)** — reflective analysis
  *"substitutes a reconstruction of experience for a description of it"*: the extraction hazard
  named in 1945, with the remedy (reflection that confesses its ground) being the confession
  principle; Marcel's primary/secondary reflection is the analysis–attunement dialectic from a
  third tradition (`docs/research/reflection-and-the-graph.md`).
- **Haraway, *A Cyborg Manifesto*** — human–machine hybridity with *responsibility for the
  construction of boundaries*: the harness conviction's humanities-side statement, plus her
  dissertation thesis (metaphors determine which experiments get run) as the analogy workshop's
  warrant; her irony aesthetic rejected as selective legibility
  (`docs/research/cyborg-manifesto-and-the-harness.md`).
- **Lyotard, the *différend*** — a wrong that cannot be expressed in the idiom of the tribunal judging
  it. Any clustering policy that does not mark its own idiom commits these at scale; the standing
  argument that must be answered before soft clustering ships.
- **Deutsch, constructor theory and *The Beginning of Infinity*** — source of the graph-daemon
  **enzyme constraint** (a daemon may change the *rate* of a move a human would have made, never the
  *equilibrium*), and of the objection that "scaffold" imports justificationism, which is wrong for a
  graph built on attack edges.
- **Fogelin, deep disagreement** — where the recoverable-enthymeme gradient and the unsayable-hinge
  gradient meet; a principled **ceiling** on the wager that counts against it rather than as work
  remaining.
- **Chang, parity** — incommensurable options can be *on a par*, and the permissive zone's **interior
  is mapped rather than abandoned**: attributed traversals become a library for later travelers, while
  commitment stays the individual's move.
- **Berridge (wanting vs liking) · Pearce (hedonic monism)** — value's palette: the double
  dissociation shows a one-axis affect model cannot render a state that is strongly pleasant with no
  pursuit pressure, and hedonic monism is the live claim that the phenomenal and normative floors are
  one — already a typed-open node in the graph.
- **Simon, near-decomposability · Kuhn, normal science** — the first is the best support any conviction
  in the corpus has (complex systems are hierarchies of nearly-independent parts, so decomposition is
  how such systems are understood at all); the second names **frame lock-in**, the reuse flywheel's
  shadow, rebuilt in software.

**Convergence and values**
- **Schwartz value circle · Haidt's moral foundations · Curry's seven cooperative rules** — all three
  show **shared structure, divergent weighting**, which is the sharpened wager. Curry stated
  precisely: *most* of the seven in *most* societies, with uniformly positive valence — not ubiquity.
- **Heylighen** — autopoietic valence: value grounded in self-maintenance, the naturalistic reason to
  expect something shared at the bottom of every descent.
- **MGE** — the one experimental run of the wager's own mechanism: structured elicitation converged.
- **Parfit** — the triple theory, kept at its honest weight as expert testimony rather than consensus.
- **Reverse mathematics** — different axiom systems recover the same core theorems: different
  bedrocks, shared load-bearing middle, and its method *is* the descent.

**Economics and infrastructure**
- **Coase** — transaction costs decide which cooperation is possible at all; the founding conviction's
  formal shape.
- **Romer nonrivalry · Wright's law** — value scales with corpus coverage rather than user count, and
  unit cost falls per doubling of cumulative volume. The cost curve's formalism.
- **Fisher & Ury, *expanding the pie*** — decompose positions into interests and the apparent conflict
  often dissolves. Deliberus's own operation stated in negotiation's vocabulary, and one of the eight
  frameworks (with Wright, Axelrod, mechanism design, supermodular games, Ostrom, Coase, Romer) that
  converge on the same bottleneck: **not human selfishness, but the cost of mutual understanding**.
- **Ostrom** — participation in rule-making as the commons condition; the named gap our epistemic
  constitution would fill.
- **Star & Ruhleder · Borgman** — invisible labour and perpetually re-argued funding are how
  infrastructure of exactly this class dies. **Maintenance is the most-predicted killer.**
- **Suh et al. (2009), Wikipedia's slowing growth** — the largest knowledge commons grew logistic,
  not exponential: slowdown from *limited opportunities for novel contribution*, rising
  coordination overhead, and newcomer rejection. The warning taken: post-saturation duplicates must
  land as agreement-with-attribution, never as reverts.
- **Bloom et al., *Are Ideas Getting Harder to Find?* · Uzzi et al., atypical combinations** — new
  distinct ideas cost ever more while the highest-impact work runs on atypical RECOMBINATION of
  existing knowledge: external support for mature growth living in edges, not nodes (magnitudes
  contested — hold loosely).
- **Porter, *Trust in Numbers*** — impersonal explicit rules substitute for trust between strangers
  (the *show the work* tile), **and** the rider: legibility technologies that win get captured.
