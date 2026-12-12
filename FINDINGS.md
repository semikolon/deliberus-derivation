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
