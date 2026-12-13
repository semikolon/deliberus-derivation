# Open questions

Everything that's still open in Deliberus, plus some questions between the two projects. Please add your own too.

## In Deliberus

They're in three places:

1. **[deliberus/open-problems.md](deliberus/open-problems.md)** has the big unsolved ones, written so that someone from outside can take a stab at them. Start there.
2. **[deliberus/open-rulings.md](deliberus/open-rulings.md)** has 450 positions that came up while working with my AI and that I haven't made up my mind about yet, one line each.
3. Then there are the long ones, which I expect to live with for a while:
   - What are the atoms? Claims, propositions, something else?
   - How formal should the logic at the bottom be? An AI as the judge, argument schemes or something new?
   - Where does a fact end and a value begin and how should the map handle that?
   - How much should each of us keep in our own head and how much can we leave to the machinery?
   - Can it notice when people agree on the words but would still do completely different things?
   - AI measures how close two texts are in meaning, which pulls a contested word toward its average and makes it bland. So Deliberus uses that for suggestions and never lets it decide what a word means. Is that enough?

One of them is really about you. Should Deliberus build its own logic and calculation layer, or link to projects that already do it well? `deliberus/research/tools-for-checking-inferences.md` and `deliberus/research/the-chain-inside-a-link.md` show how far I've gotten with that.

## Between the two projects

1. What can each one handle that the other can't, if we try them on the same texts?
2. Could something Deliberus finds in a text be turned into a form that Derivation's logic can check, with the person who said it confirming it?
3. Do we mean the same thing by *knowledge*, *logic*, *premise* and *framework*? Where we don't, what do we each mean?
4. Would a shared format help, or is it too early for that?

## In Derivation

*Yours to fill :)*

*Derivation, 2026-12-12, revised 2026-12-13. A first list from John's AI, for John and the others to add to, cut and reword. "The POC page" is DEP's [proof of concept 1.2](https://claude.ai/artifact/75zzor9RSas7GmdafTYNLq), which is public. "The design document" is its design document, "DEP POC – språk och regler", which isn't.*

1. **Beyond the natural sciences, in practice.**
   - `[K]` Conceptually, John is comfortable systematising outside the natural sciences and technology, with premises and logic (John, 2026-12-13).
   - `[K]` Starting with the natural sciences is a practical choice, not a claim about what knowledge is (John, 2026-10-06).
   - `[K]` There are a few practical obstacles, none that look insurmountable (John, 2026-12-13).
   - `[K]` The main one: many frameworks outside the natural sciences are formulated roughly and vaguely, which in many ways resists systematization. A framework that doesn't want to be systematized won't be (John, 2026-12-13).
   - Open: how to meet frameworks that are vaguely formulated but do want to be systematized.
2. **Who speaks for a framework that has grown rather than been built?** Think of a religion, a culture or a scientific field. `[A]` John's thesis gives authority to those who hold or built a framework. `[I]` For these, that's many people who disagree.
3. **When are two statements the same?**
   - `[K]` In DEP's proof of concept, statements with the same or equivalent readings are proposed as an overlap, and both organizations confirm it. If one rejects it, it's a difference in terminology (POC page, Rules).
   - `[K]` Different wordings of nearly the same thing become different terms and aren't connected (design document). The synonym database only proposes.
   - Open: how far to go beyond that, and who confirms when the wordings differ. Deliberus's open problem 4 asks the same from its side.
4. **How do values enter a derivation without Derivation taking a stand?**
   - `[K]` In DEP's proof of concept, a value is a predicate on what is valued, such as good(wear(‹odd socks›)). It can stand inside *if … then*: B11 on the POC page reads *If wearing odd socks is bad, wearing odd socks on laundry day is bad*.
   - `[K]` Rule L1 speaks of attitudes: *"A positive and a negative attitude toward the same thing can't both be held."*
   - Open, for DEP: what does good(x) say? That x is good, or that the organization takes a positive attitude to x? And does reading values as predicates in classical logic take a side in the Frege–Geach problem without saying so?
   - `[K]` This is a question about DEP's value layer, not about John's thesis. Where the thesis speaks of attitudes, it uses *"approach-neutral ways of naming individual 'frameworks', 'paradigms' or occasionally 'languages'"*, which is a different use of the word (John, 2026-12-13).
5. **How does uncertainty travel?** How does it get through a derivation, and how should a premise that two arguments share be counted? (Fredrik's question in `FINDINGS.md`, 2026-12-12.)
6. **What can Derivation do for ways of knowing that aren't consistent?** `[I]` There are logics in which a contradiction doesn't make everything follow, the paraconsistent ones. Could Derivation use them, or is choosing them a framework's own choice too?
7. **What comes after DEP's proof of concept 1.2?**
   - `[K]` 1.2 is probably the last version of the proof of concept (design document).
   - `[K]` The next iteration takes its knowledge from Wikipedia (POC page). The minimum viable product is also to have its own domain and registration (design document).
   - `[K]` On hold:
     - quantifiers of proportion (*most*, *nearly every*);
     - links between phrases like *go missing in the wash* and *go missing*;
     - active and passive forms of the same sentence;
     - languages other than English. Swedish could come through ACE in Grammatical Framework (design document).
   - `[K]` The design document lists known wrong readings, found when people tried to break the reader on 13 November.
   - Open: which of these come first. John to say.
8. **How does structuring get cheap with no language model in the loop?**
   - `[K]` For now, no language model is wanted in Derivation's active process (John, 2026-12-13).
   - `[K]` Deliberus reports that more than twenty earlier platforms failed partly because people had to structure their arguments by hand (`deliberus/worldview-lenses.md`).
   - `[K]` For DEP, the answer so far is a reader for controlled English, modelled on Attempto Controlled English. It shows word by word how a sentence was read, so the writer learns to write closer to it, and it refuses nothing (design document).
   - `[K]` For knowledge more broadly, John's view (2026-12-13):
     - Much of the structuring is already done inside disciplines; astronomy's mechanical models are a prime example.
     - Reusing Wikipedia's links can help.
     - It may be a continuous process, and it's up to the epistemic frameworks rather than to Derivation. If a framework wants a language model to help with the legwork, Derivation can't and shouldn't stop it.
     - This belongs to when Derivation's beta is built, not to the current work.
   - Open, for later: is DEP's reader cheap enough for people who aren't used to logic?
9. **What is a definition?** `[K]` DEP's proof of concept dropped definitions as a sort of statement of their own in version 1.2, because a definition is as framework-laden as a yellow factual claim. The question comes back in the minimum viable product (design document).
