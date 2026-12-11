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
header, which is why John's Claude saw an empty page on 7 April and 11 December.
