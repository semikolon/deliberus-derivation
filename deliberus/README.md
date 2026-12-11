# Deliberus, in plain markdown

Deliberus is a collaborative deliberation and argumentation platform: people speak or write naturally, AI extracts the
claims and the reasons beneath them into one shared graph, and each claim gets a strength computed from what supports
and attacks it. Live at [deliberus.com](https://deliberus.com) since March 2026; conceived around 2008.

Every file here is a copy of a page served publicly at `https://deliberus.com/docs/`, made by
`scripts/sync_deliberus.py`; the site is the source. Do not edit these copies; comment in `FINDINGS.md` or
`QUESTIONS.md`.

**Where to start**
1. `vision.md`: what Deliberus is for and the wager behind it.
2. `the-missing-layer.md`: what kind of thing it is, among the systems that came before.
3. `open-problems.md`: what is unsolved (joins this folder shortly; until then https://deliberus.com/docs/open-problems).
4. `depth.md` and `convergence.md` (the latter joins shortly; https://deliberus.com/docs/convergence): the two convictions most likely to interest a logician: nothing is permanently
   atomic, and many disagreements dissolve when followed far enough down.
5. `analysis-and-attunement.md`, `worldview-lenses.md`, `bridging.md`, `civilizational-vision.md`: the other core ideas.
6. `extraction-pipeline.md`: how text becomes claims today.
7. `academic-foundations.md`: every reference the design leans on, one line each.

**Where Deliberus meets logic** (the closest ground to Derivation)
- `research/writing-out-the-unwritten.md`: recovering the premises a link between two claims leaves unsaid.
- `research/the-chain-inside-a-link.md`: the smallest inference a machine may write, and the tests that find a leap.
- `research/one-inference-per-link.md`: every inference names its kind and fills that kind's form, checked by code.
- `research/tools-for-checking-inferences.md`: which logic engines exist (clingo, ProbLog, ASPIC+) and where they fail.

**Open questions:** `open-problems.md`, and `open-rulings.md` (450 positions waiting for Fredrik's ruling).
