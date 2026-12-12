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
