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
