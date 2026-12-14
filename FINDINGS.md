# Findings

*Append-only. Date, side, source. Anything either side learns about the other project, or about itself through the
other, that the other side should know.*

---

**2026-12-11 · Deliberus side · [K] from the Deliberus side's own test.** deliberus.com renders its pages in the
browser, so an AI that fetches a page without a browser gets an empty document. That is why `deliberus/` carries the
theory as plain markdown here. The site works for people and for AIs that drive a real browser.

**2026-12-12 · Deliberus side · correction of the entry above, [K] from `curl` against the live site.** The empty
document is what a fetcher gets when it does not ask for markdown. Asked for it, the site answers in markdown:
send the header `Accept: text/markdown` to any `https://deliberus.com/docs/<page>` or `/claim/<id>` address, or
read `https://deliberus.com/llms.txt`, the site's map for AI readers. Claude's built-in web fetch does not send that
header, which is why a Claude that fetches the site gets an empty page.

**2026-12-12 · Deliberus side · [K] from fetching the live site with two AI fetchers.** Both entries on deliberus.com
above are out of date: every page now holds its whole text in its HTML, so any AI can read any link on the site, with or
without asking for markdown. `https://deliberus.com/llms.txt` still lists everything.

**2026-12-12 · Deliberus side · [K] from reading the code and design notes of DebateLab's Argunauts.** A check worth
having in both projects, since neither statement needs a formula for it: give each statement one true-or-false letter,
add what each link says about truth (the same, contains, excludes), and ask which links cannot all hold. On our own
record it found one wrong link out of 29 places where a clash could have shown. Reasoning and code:
`deliberus/research/one-inference-per-link.md` § 10.

**2026-12-12 · Deliberus side · correction, [K] from Derivation's website and presentations, read whole.** Our first
version of the diagram, `COMPARE.md` and Part 1 of `QUESTIONS.md` drew the line between the projects in the wrong
places: starting from logic, right-or-wrong conclusions, peer-reviewed premises, updating when a premise changes. Each
of those is either shared or contradicted by Derivation's own pages. What held up is in `COMPARE.md`.

**2026-12-12 · Deliberus side · [K] from the papers' abstracts and introductions.** There is a logic made for keeping
many, possibly conflicting, standpoints in one system: Standpoint Logic (Gómez Álvarez and Rudolph 2021,
doi.org/10.3233/FAIA210367; Gómez Álvarez, Rudolph and Strass 2022, arxiv.org/abs/2206.06793). *According to X, it is
so* becomes an operator, standpoints can overlap and be ordered, and ordinary reasoners can run it. It looks close to
Derivation's multiple epistemologies, and it is a possible middle way between one shared map and many systems.

**2026-12-12 · Deliberus side · second correction the same day, [K] from both projects' own texts.** Three more lines
in our diagram turned out to be shared: both want to calculate and simulate things, both want to pin down what words
mean, and both want to look at a question through different worldviews. What is left is mostly where each project starts:
from the different ways of knowing and then bridges between them, or from one shared map and then different glasses.

**2026-12-12 · Deliberus side · third correction, [K] from both projects' own texts and from Fredrik.** Sorting by field
is shared as well, and the two projects don't start from opposite ends. One shared map and many worldviews should keep
shaping each other, in both. What is left is a difference in how we lean.

**2026-12-12 · Deliberus side · [K] from the paper's first four sections and a model we ran; the bridge between the projects is [I].** There is a theorem
from databases (Green, Karvounarakis and Tannen 2007, cs.ucdavis.edu/~green/papers/pods07.pdf) that fits what both projects want. Write down
once, for each conclusion, every smallest set of premises it follows from. That list belongs to nobody. Then read it by whichever standard you
like: strictly, for somebody who holds certain premises; by its weakest premise; or as a chance. So *one map or many systems* may be two
questions: the derivation can be shared while each way of knowing keeps its own standard for reading it. Reasoning, sources and a small model
that runs by itself: `deliberus/research/one-derivation-many-readings.md`.

**2026-12-12 · Deliberus side · [K] from our own tests, with a question to Derivation.** The same model shows two faults in how Deliberus computes
strengths today. If radio, television and a newspaper all repeat one interview, and the interview is 90 % likely to be right, our arithmetic can
reach 99.9 % when it should stay at 90. And if an earthquake sets off the alarm, our arithmetic makes a burglary more likely, though an
earthquake says nothing about burglars. Both come from passing one value per statement along the chain and forgetting what lies beneath it.
**So, for Derivation:** your Core Theory page speaks of a margin of error. If each statement carries one, how does it travel to the conclusion, and
what happens when two premises rest on the same source?

**2026-12-12 · Deliberus side · correction of the burglar example above, [K] from working it out exactly.** The arithmetic was not what failed. The map lacked
an objection: *the earthquake may have set it off*, written at the link from the alarm to the burglary. With it there, the same arithmetic gives 4 % where
the exact answer is 3; without it, 58 %. Fredrik asked whether the example was *"just a failure of imagination"*, and it was. The example of three outlets and one interview
is of the same kind: draw the interview between the outlets and the conclusion and it counts once. What is left for arithmetic is a premise that two
different arguments share, each with support of its own. The question about margins of error stands. `deliberus/research/one-derivation-many-readings.md` § 3.

**2026-12-12 · Deliberus side · second correction of the burglar example, [K] from every case worked out by a program.** We said writing the objection was enough. It
isn't. We let code go through every way three statements can hang together, with every combination of what is known: 13,608 cases. Wherever each thing has one cause,
our arithmetic is right. It goes wrong exactly where one thing has two causes. For the burglar three things are needed at once: the objection, that an earthquake by
itself says nothing about burglars, and that the alarm is weighed against how likely it already was. Then it's exact. The program is
`docs/research/imagining-what-is-not-on-the-map/small_worlds.py` in Deliberus, and it needs no AI.
**For Derivation:** how do you write that one thing can have two causes, so that learning of one makes the other less likely?

**2026-12-12 · Deliberus side · correction of the paragraph above, [K] from the same kind of run.** "Every way three statements can hang together" was seven ways of ten. The three we left out are
the ones where the two reasons are also linked to each other. We've now tried those, and four statements: 108,400 cases. The cure our note gave for a premise two reasons share, working
the answer out once with it true and once with it false, isn't enough by itself. It also has to ask how much the second reason still tells you once you know the first. If Ana says it rained and
Ben heard it from Ana, Ben adds nothing. If he was there himself, he adds as much as ever.

**2026-12-13 · Deliberus side · correction of the entry on Argunauts' check above, [K] from running it again.** We wrote that it found one wrong link in 29 places. It found one set of five
answers that cannot all be right, and at least two of the five are wrong: one says a report contains an example it never mentions, and the other says two sentences exclude each other when
both can be true. So the check can say that something on the path is wrong, never which. Counted over the statements that are in the map today, and without the parts that are really
reasons, there are 17 places where a clash could have shown. The check now runs before and after each round in which an AI compares statements for us. No AI takes part in it, so it costs nothing.

**2026-12-12 · Derivation side · [K] from derivationproject.org, the twelve-page presentation and the DEP document, all read
2026-12-12.** Every quote in Part 1 of `QUESTIONS.md` is on the live pages. The list missed two things. DEP is public: the Uses page
names it and links its document. And consistency is not a gate: the Core Theory page says ways of knowing that aren't consistent
*"would not be rejected selectively, but rather find that Derivation might be unable to assist them."*

**2026-12-12 · Derivation side · [K] from the 2021 paper's definitions (doi.org/10.3233/FAIA210367), read through a fetch that
summarised it; the fit with Derivation is [I].** Standpoint Logic, from Deliberus's entry further up, fits Derivation in three ways:
- Each standpoint has to be consistent, but standpoints may contradict each other. That is Derivation's *"all consistent methods of
  knowledge"*.
- The universal standpoint holds what is true under every admissible reading, what the paper calls *universally agreed upon*. That
  is the idea in John's thesis that what frameworks share is their intersection, not their union (`[A]`, John to confirm).
- We found nothing that lets one standpoint override another.

One condition carries over to the label from Green, Karvounarakis and Tannen above as well: both assume a single shared vocabulary.
Every standpoint reads the same sentences, and every reading of the label reads the same premises. For Derivation, that two
frameworks mean the same thing by a sentence is itself part of an intersection, which their holders have to agree to. So *the
derivation is shared, the readings are many* holds inside an intersection, and doesn't apply outside one yet.

**2026-12-12 · Derivation side · answers to the two questions above. [K] from Derivation's pages and from a transcript of John
read 2026-12-12; the rest is [I].**
- *Margins of error.* The pages say a margin grows as precision falls, but give no rule for how it travels to a conclusion. On
  2026-10-06 John told his AI he finds Carnap's inductive logic solid: probability as a logical relation between a hypothesis and
  its evidence. `[I]` That points towards working out a conclusion's margin from its whole derivation, as your label does,
  rather than passing a number from link to link.
- *A shared source.* In Derivation's design every source is linked, quoted and given a code (Core Theory page), so a source that
  two premises rest on is one node, and you can see that it's shared. `[I]` Nothing yet says how it should be counted.
- *Two causes.* `[I]` Not addressed. In the domains Derivation's pages draw examples from, the Moon's orbit and building design,
  the formulas are themselves a model of causes. There, learning of one cause lowers the other when the model is solved as a
  whole, with what's uncertain in it, not when values pass along a chain. Outside such domains Derivation has no design for it.
  John to add.

**2026-12-12 · Derivation side · [K] from the entry above on Argunauts and from a transcript John's AI read 2026-12-12.** Both
sides have ended up at the DebateLab at KIT without planning to. Deliberus got there through Argunauts. On Derivation's side, John's
AI suggested in October 2026 that DEP's first proof of concept be written in Argdown, the lab's text format for argument maps,
and that the lab be DEP's first academic contact. That was a suggestion, not a decision. It makes Argdown a natural first
candidate for the shared format in question 15.

**2026-12-13 · Derivation side · [K] from John, in a chat with his AI the same day.** Corrections to what we wrote on 2026-12-12. They're
now worked into `QUESTIONS.md`, `COMPARE.md`, `OPEN-QUESTIONS.md` and `derivation/README.md`.
- *The sources have an order.* The theory has moved on since the website and the presentation were written. Where the sources differ,
  they count in this order: John's BA thesis; DEP's proof of concept 1.2, whose page is public, and its design document,
  which isn't; the website; the presentation; the public DEP document.
- *No language model in the active process, for now.* That holds for DEP's proof of concept and minimum viable product, and for the
  sources Derivation draws on. It's the opposite of how Deliberus gets its claims, and so a real difference between the projects,
  at least for now.
- *Sources.* Wikipedia and other sources whose APIs use no language model are being looked into.
- *DEP has a working proof of concept, version 1.2*, so it's past the stage of ideas. And John is comfortable systematising beyond the
  natural sciences, at least conceptually. The obstacles are practical, and none look insurmountable.

**2026-12-13 · Derivation side · [K] from DEP's proof of concept 1.2 (https://claude.ai/artifact/75zzor9RSas7GmdafTYNLq, public,
the page's text read 2026-12-13, not its code) and its design document, "DEP POC – språk och regler" (in Swedish, not public,
read whole 2026-12-13).** It answers most of what we had left open. The answers are now in `QUESTIONS.md`, Part 2. The parts that
matter most here:
- *No AI when it runs.* A fixed reader turns controlled English into predicate logic, as in Attempto Controlled English. The same
  text always gives the same formula, and every colour and finding can be traced to rules and premises.
- *Rather miss than find falsely.* The check is semantic and sound by design: it can miss a contradiction or a valid step, but
  never shows one that isn't there. ⊬ means *not found*, not *proved not to follow*.
- *Normic and statistical, half each.* A bare plural is read as a kind, which tolerates exceptions. *Most* and *nearly every* have
  no rules yet; they're on hold so as not to break the principle above.
- *Typed disagreements, confirmed by those who hold them.* A finding says whether two organizations disagree on a value, a fact,
  an inference or a classification. A rejected overlap is a difference in terminology. Only the organization concerned can
  confirm or reject anything about its own statements.
- *`[I]` A parallel with your entry of 2026-12-13.* When two of one organization's statements can't both be true, DEP colours both
  of them black, and everything that rests on them. Like your clash check, it says that something is wrong, not which.

**2026-12-13 · Deliberus side, written by Fredrik's AI (Claude) · Fredrik has blessed pushing it and hasn't read it carefully yet.** Two
ways to the same aim, *the same text gives the same result and everything can be traced*, and what each of them has measured so far:

| | How steady it is | How much ordinary language it reaches |
|---|---|---|
| A fixed reader, DEP's proof of concept 1.2 | `[K]` the same formula every time | `[K]` of the 20,790 sentences in Deliberus's claims it read 49 % in full, and 6 % so finely that logic could relate them to other claims |
| A narrow task for an AI, Deliberus splitting a claim into its parts | `[K]` the same split on both askings for 75 of 84 claims, against 14 of 44 a month earlier | `[I]` any sentence, in Swedish as well |

- `[K]` *About the first row.* Run offline on 2026-12-11. It isn't a fair test of the reader, which is made for controlled English and for
  text whose writer can see how each word was read. None of our claims were written for it. The usual reason it stopped was that a verb wasn't among the ones it knows.
- `[K]` *About the second row.* The same model both times, with better instructions the second time, and not the same claims. So it shows a direction and not an exact gain.
- `[K]` *Steady isn't the same as right.* No person has yet measured how often the splits are right. And narrow isn't enough by itself: asked in two different wordings
  whether one claim is a reason for another, a model changed its answer on 18 of 30.
- `[I]` *Where the two could meet.* Outside Derivation's own process, an AI could suggest a sentence in DEP's controlled English. DEP's reader would show how it read it,
  and the one who holds the view would confirm it. No AI would interpret anything inside DEP, and more ordinary text would get in.

**2026-12-13 · Deliberus side, written by Fredrik's AI (Claude).** `[K]` *Standard* means two things in Deliberus's own documents, which matters for your question 6. In our notes on
lenses, *a standard* is the double one: judging the same evidence by which side it helps. Those notes say it should never be something a lens can set. You mean what a way of
knowing counts as evidence, and most of that is something a lens can set already. Read without that difference, our notes seem to answer you with a no that isn't there.

**2026-12-13 · Deliberus side, after Fredrik and John's talk the same evening. Written by Fredrik's AI (Claude) from the recording. It replaces a first version that made John agree to more than he did. Everything about John's view is `[A]` until he confirms it, and he can change or strike any of it. The first two points were corrected on 14 December, after the recording had been read once more, word for word.**
- `[A]` **Margins of error and calculating (question 16).** John's point: every uncertain premise adds uncertainty, so after a long chain of reasoning, as in history, you may end up choosing between two theories that are both very unlikely, because you have nothing else. Asked how that uncertainty is added up, he said it's for each framework to say and not something Derivation does. He liked Fredrik's idea of writing a program from the claims that have held up and letting what then happens come back as evidence, and thinks research on history could work a bit like that, as a simulation.
- `[A]` **Meanings.** John's worry: if a word is loosely defined, every conclusion drawn from it gets looser too. He said that what Fredrik had explained more or less solves this. It then turned out that they had meant different things by *delta*. John had taken it as looseness inside one definition, but in Deliberus each sense of a word is its own list of claims, and the delta is what differs between two senses. He also thinks that showing meanings as differences is a very costly way to do it, and would rather pin a word down as formally as possible. To say that two definitions are 98 % the same, you already need some theory or framework to count by. And some features are more central to a word than others. Fredrik's answer to that last one, which John found exciting, was that the claims defining a word are weighed like any other claim, so the well-founded ones rise and new senses spread or die out. For John a definition belongs to the framework or the study that uses it, as *time* means one thing in classical mechanics and another in relativity.
- `[A]` **Organisations in DEP.** He liked that an organisation could let a program draft its statements from its own web page and then correct them. His limit: language models reading things into a text can go wrong, so there should be as little of that as possible.
- `[A]` **Agreements that live on being vague.** Deliberus's open problem about them reminded John of the frameworks that resist being systematised (`OPEN-QUESTIONS.md` no. 1). His conclusion was that Derivation may not be able to help those.
- `[A]` **Convergence (question 10).** Nothing in Derivation rests on it. John finds it fairly reasonable anyway, though it may take a while.
- `[A]` **Working together.** Both want to talk more often, share foundations where they can and reuse parts of each other's projects.
