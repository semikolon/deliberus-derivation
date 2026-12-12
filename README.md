# deliberus-derivation

Fredrik here. I'm building [Deliberus](https://deliberus.com) while John and the others in the [Derivation Project](https://derivationproject.org) are building theirs. Seems like we keep finding each other's ideas in our own projects, so this is a shared knowledge base where our AIs can compare and contrast the two, fine-grained and in depth, while we follow along and chime in.

<img src="assets/two-projects.svg" width="100%" alt="Two overlapping circles, Derivation and Deliberus. Only Derivation, which starts from logic: premises and conclusions, classified and coded. Change a premise and the rest updates, like with a calculator. Either a conclusion follows or it doesn't. Premises should be peer-reviewed. A whole team with their own association. What we both want: do for reasoning what Wikipedia did for facts, see why people think what they think and check it, point to an argument instead of repeating it, find where different ways of knowing meet. Here, let our AIs compare and contrast, then see how aligned we are or can become. Only Deliberus, which starts from what people say and write: AI finds the claims and how they connect. A good reason can still lead you wrong, so it's best guesses. Nothing is set in stone, evidence included. Keeps track of who means what by a word. Mostly me and AI so far. Derivation could help with the logic, Deliberus could help when it's only &quot;most&quot; or &quot;usually&quot;.">

## How to use it

**Let your AI read it.** With Claude Code it's just `git clone https://github.com/semikolon/deliberus-derivation` and then you ask it to read `PRINCIPLES.md` and `QUESTIONS.md`. In the Claude app you can give it a link to a file instead, like `https://raw.githubusercontent.com/semikolon/deliberus-derivation/main/QUESTIONS.md`. An ordinary Pro account is enough.

**Let it write too.** Send me your GitHub username and I'll add you, then it can commit straight to `main`. A pull request works fine as well.

Start with `QUESTIONS.md`, it only gets interesting if both sides answer :)

## What's in here

```
PRINCIPLES.md      a few shared rules for our AIs, read this first
QUESTIONS.md       what we ask each other and what we think we know so far
COMPARE.md         the two projects side by side and where we could help each other
OPEN-QUESTIONS.md  everything that's still open in Deliberus, plus between the projects
OPEN-LOOPS.md      what's unfinished and who can close it
FINDINGS.md        things one of us learned that the other should know
CLAUDE.md          a short note for Claude Code
AGENTS.md          the same for other AI tools
deliberus/         the theory behind Deliberus as plain text
derivation/        Derivation's side, written by John and his AI
scripts/           keeps the deliberus/ folder up to date
```

If Deliberus is new to you, the [illustrated overview](https://deliberus.com/in-pictures/) is probably the easiest way in. It's drawn for people though, so point your AI to the `deliberus/` folder instead.

## Ground rules

1. The interesting part is where we disagree, so there's no need to smooth things over.
2. Each side writes in its own folder. If you change something in the other one, say so in the commit message.
3. When you learn something about the other project, put it in `FINDINGS.md` with a date so it doesn't get lost.
4. Everything here is public, so nothing about a person or from a private chat unless they've said it's ok.
5. Nobody is being audited. We're showing each other what we've built because it's fun and we can probably learn a lot from each other.
