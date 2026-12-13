# Derivation

*Fredrik left this folder for us with a few questions: what Derivation is in our own words, what we mean by* knowledge*,* logic *and* premise*, how far the proof of concept has come and what to look at first. This first version was written on 2026-12-12 by John's AI, from Derivation's public pages, the presentation, the DEP document and what John has told it. `[A]` marks what comes from earlier conversations with John and still needs his confirmation. John and the others in the project should rewrite it in their own words.*

*Revised 2026-12-13 after John's corrections. `[K]` The theory has moved on since the website and the presentation were written. Where the sources differ, they count in this order (John, 2026-12-13):*
1. *John's BA thesis;*
2. *DEP's proof of concept 1.2: its [page](https://claude.ai/artifact/75zzor9RSas7GmdafTYNLq), which is public, and its design document, "DEP POC – språk och regler", which isn't. They're about DEP, but most of what they say holds for Derivation too;*
3. *the website;*
4. *the presentation;*
5. *the public DEP document.*

*Below, "the POC page" and "the design document" are those two. Where the thesis says otherwise than the website, the thesis counts.*

## In a few sentences

- `[K]` The Derivation Project is *"about democratization and systematization of knowledge"* (derivationproject.org). It wants to map how knowledge is derived from other knowledge, with logic and mathematics, across fields and across ways of knowing, and to make that map open to everyone.
- `[K]` An example from the Background page: nobody has watched the Moon drift 3.8 cm a year away from the Earth. That figure is derived from other observations through formulas. Derivation wants such chains written down, so they can be reused, and updated when a premise changes.
- `[K]` Different ways of knowing, or *epistemologies*, need different systems. Derivation wants to be *"a backbone that makes different systems work better together"*, open to *"all consistent methods of knowledge"* (Core Theory page).
- `[K]` The Democratic Evolution of Politics (DEP) applies this to politics. It's meant as a forum where organisations set out their ideas and arguments, values included, see which perspectives they share and where they're inconsistent, and find ways to cooperate. DEP *"does not intend to take sides on policy issues"* (the DEP document, linked from the Uses page). Its proof of concept 1.2 works and is public (see below).
- `[K]` For now, no language model takes part in the active process, either in DEP's proof of concept and minimum viable product or in the sources Derivation draws on. Those are Wikipedia and other sources with APIs that use no language model (John, 2026-12-13).
- `[K]` A Swedish non-profit association, founded in June 2025, runs the project, mostly on Discord. The first ideas go back to early 2022 (History and Praxis pages).

## What we mean by our words

Where Deliberus uses the same word differently, it's noted.

**Knowledge**
- `[K]` In DEP's proof of concept: *"Knowledge is what the algorithm counts as known"*. It belongs to the framework, is always green, and arguments cite it as premises (POC page, How to read this).
- `[K]` Knowledge is relational: *"Connecting knowledge with other knowledge is what makes knowledge; knowledge"* (History page).
- `[A]` It's relative to a framework. What counts as knowledge is set by an epistemic framework. To other frameworks, it's *presumed knowledge*: recognised as that framework's knowledge, not taken over (John's thesis).
- `[I]` In Deliberus a claim has one strength, the same for every reader. In Derivation the same claim can be knowledge in one framework and only presumed in another.

**Framework** (on the website: *epistemology* or *system*)
- `[A]` A way of knowing with its own rules for what counts as knowledge, as evidence and as a valid step.
- `[A]` It binds those who hold it the way a Kuhnian paradigm does. Adopting one is a practical choice in Carnap's sense, which no framework's own rules can settle.
- `[A]` Some frameworks have grown (*natural*) and some have been built (*constructed*). Only what has been made explicit can be represented.
- `[A]` A framework rests on foundations that aren't conclusions and can't be defended by argument: affective orientations, in Hume's sense.
- `[K]` In DEP's proof of concept, the framework is the knowledge together with the rules for reading and comparing statements. *"They always apply and are never cells"* (POC page, How to read this).
- `[I]` In Deliberus the nearest thing is a lens. A lens is a set of suppositions over one shared map, while a framework brings its own standards with it.

**Logic**
- `[K]` *"Using logic to infer conclusions from premises is called deduction. There are many ways to do this, involving various rules of inference and types of logic"* (Background page). The Praxis page asks for logic of *"any kind, essentially"*.
- `[K]` Mathematics is part of it. Formulas carry derivations, as in the Moon example (Background page) and in building design (Uses page).
- `[K]` In DEP's proof of concept, the logic is first-order predicate logic, with a few rules about what words mean, such as that what is cold is not warm. A step holds only if its premises imply its conclusion. The check is sound but incomplete: it can miss things, but never shows a step or a contradiction that isn't there (POC page, Rules; design document).
- `[I]` So logic is plural too: a framework can come with its own rules of inference, as Carnap's principle of tolerance allows. The proof of concept uses one logic, for one framework.

**Premise**
- `[K]` In DEP's proof of concept, a premise is a statement an argument cites: one of the organization's own, or a piece of the knowledge. *"Knowledge counts only when cited"* (POC page, Rules).
- `[K]` On the website, a quoted source that a person has interpreted as a statement, *"with the quotes interpreted by the user as premises"* (Core Theory page).
- `[K]` Or data entered into a formula: observations *"treated as premises and inserted into formulas"* (Background page).
- `[K]` Sources are linked and coded, not stored, and *"the system would organize everything according to its epistemology"* (Core Theory page). So a premise carries where it came from and which framework it belongs to.

**Derivation**
- `[K]` A chain from premises to a conclusion, by logic or by formula, that can be followed step by step (Background page). Hence the project's name.

## How far the proof of concept has come

*John to correct or add.*
- `[K]` DEP's [proof of concept 1.2](https://claude.ai/artifact/75zzor9RSas7GmdafTYNLq) works and is public. Others and AI helped create it, but no language model takes part when it runs (John, 2026-12-13).
- `[K]` It asks *"Should socks be worn in matching pairs?"* Two fictional organizations answer with arguments. *"A strict algorithm reads every sentence as a formula, compares the organizations and colours each statement. No AI interprets anything"* (POC page).
- `[K]` What it shows:
  - each statement's colour against the knowledge;
  - where each organization's own line contradicts itself;
  - where the two overlap and disagree, and what kind of disagreement it is;
  - each step as a sequent, and gaps with the hypotheses that would close them.
- `[K]` You can add an organization of your own as C, and it is read and compared by the same rules.
- `[K]` 1.2 is probably the last version of the proof of concept. Next, the knowledge comes from Wikipedia (POC page), and the minimum viable product gets its own domain and registration (design document).
- `[K]` The roadmap runs from a proof of concept to a minimum viable product, a beta and a release (Praxis page).
- `[K]` The programming has been in Python so far, and planning is done in Coda (Praxis page).

## What to read first

*In the order the sources count. John to adjust.*
1. John's BA thesis, for the philosophy of frameworks. It's public in Swedish. *John to add the link, and the English translation when it's out.*
2. DEP's [proof of concept 1.2](https://claude.ai/artifact/75zzor9RSas7GmdafTYNLq): first *How to read this*, then the *Rules*. Its design document isn't public.
3. On the website: the Core Theory page, on multiple epistemologies and how Derivation would be built, and the Background page, for the Moon example.
4. The presentation.
5. The public DEP document, on values and politics.

## Links

- [derivationproject.org](https://derivationproject.org), with the theory, the history and what it could be used for
- [derivationproject.org/praxis](https://derivationproject.org/praxis), with the roadmap and how to help out
- [The twelve-page presentation](https://docs.google.com/presentation/d/1CA1CHZKAZCInpMe3eQKCCW-seAh5Z84CSFdpZ-zc_oo/)
- [The Democratic Evolution of Politics (DEP)](https://docs.google.com/document/d/16V4C3VRXqdt7MxioaTMPWZw8spS7AhNM-PBkch1X1qg/)
- [DEP's proof of concept 1.2](https://claude.ai/artifact/75zzor9RSas7GmdafTYNLq)
- derivation.project@proton.me and the Discord, which is linked from the website
