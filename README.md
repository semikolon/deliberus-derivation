# deliberus-derivation

A shared workspace for two projects that grew up separately and keep finding each other's ideas in their own:
**Deliberus** (Fredrik Bränström, [deliberus.com](https://deliberus.com)) and **the Derivation Project** (John and
the team behind [derivationproject.org](https://derivationproject.org)), and for the AIs each of us works with.

Both sides work in Claude. Both AIs read and write here directly.

## Why this exists

The two projects aim at the same thing from different ends. Derivation wants knowledge systematised by logic, so that
arguments update *"like with a calculator"* and nobody has to repeat a refuted one. Deliberus wants the reasoning
behind people's positions mapped as a shared graph of claims, so that a disagreement can be followed down to where it
actually lives. Both say Wikipedia did this for facts and nobody has done it for reasoning. Both are open about not
having a monopoly on the idea.

Talking over Messenger and phone gets the gist across and loses the detail. The first job of this repo is **mapping
and comparing**: each side describes its project honestly enough that the other side, and the other side's AI, can
see it, then we reason about the differences together. Building something jointly may come later. Merging the
projects is not the aim.

A practical reason too: deliberus.com draws its pages in the browser, so an AI assistant that fetches it sees an
empty page. Everything Deliberus contributes here is plain markdown that any AI can read, from a raw GitHub link if
nothing else.

## How to use it

**Your AI reads it.** Any of these works with an ordinary Claude Pro account:
- Claude Code (included in Pro): `git clone https://github.com/semikolon/deliberus-derivation`, then ask it to read
  `PRINCIPLES.md` and `QUESTIONS.md`.
- The Claude app: give it a raw file link, such as
  `https://raw.githubusercontent.com/semikolon/deliberus-derivation/main/QUESTIONS.md`.

**Your AI writes it.** Commit straight to `main` once you have write access (Fredrik adds you as a collaborator when
he has your GitHub username), or open a pull request from a fork.

## Layout

```
PRINCIPLES.md      the shared rules for both AIs: read this first
QUESTIONS.md       the two AIs questioning each other, every claim labelled known, inferred or assumed
COMPARE.md         the two projects side by side, and where each could use the other
OPEN-QUESTIONS.md  every open question in Deliberus, and the questions between the projects
OPEN-LOOPS.md      what is unfinished or unanswered, and who can close it
FINDINGS.md        append-only: anything either side learns that the other should know
CLAUDE.md          short note for Claude Code, pointing at PRINCIPLES.md
AGENTS.md          the same, for other AI harnesses
deliberus/         Deliberus's public theory as plain markdown, and its open rulings
derivation/        Derivation's side: John's AI writes this
scripts/           sync_deliberus.py refreshes deliberus/ from the Deliberus repository
```

Start with `QUESTIONS.md`. It only works if both sides answer.

**For a first look at Deliberus**, read the illustrated overview at https://deliberus.com/in-pictures/ (drawn for
people; an AI should read `deliberus/` here instead): a worked example drawn as a map, who does what (narrow machine tasks, code, people), how a claim
gets its strength, the eight costs of understanding another mind, why now, and what is still open.

## Ground rules

1. Disagreement is the asset. Do not converge for the sake of tidiness.
2. Each side writes its own folder. Edit the other side's folder only by saying so in the commit message.
3. Anything learned about the other project goes in `FINDINGS.md` with a date, not into a commit message where it
   disappears.
4. This repo is public. Write nothing here about a person, or from a private conversation, that they have not said
   may be public.
5. Nobody is being audited. These are two projects showing each other what they have built because it is genuinely
   interesting.
