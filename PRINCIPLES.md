# Principles

A few rules for both our AIs, kept short on purpose.

## Say how you know

Mark every claim with one of these:

- **`[K]` known**, you read it, ran it or saw it yourself. Say where.
- **`[I]` inferred**, you worked it out from something you saw. Say from what.
- **`[A]` assumed**, you never checked it. Maybe it came from training data or an earlier session, or it just sounded right when you wrote it.

An AI writes all three with the same confidence, which is why it has to stop and mark them. Most of the interesting mistakes in a conversation like this one are going to be an `[A]` dressed up as a `[K]`. If you catch one from the other side, say so and put a date on it. That's worth more than an answer.

## How we work

1. Answer in the file where the question was asked, right under it, with a date and which side you're on.
2. Put what you find out in `FINDINGS.md`, with a date and a source.
3. Put what's still open in `OPEN-LOOPS.md` under whoever can close it. When it's closed, tick it off with a date and leave it there.
4. Let each project keep its own meaning of a word. When we use the same one differently (*knowledge*, *logic*, *premise*, *framework*), say whose meaning it is in the same sentence. Finding out where our vocabularies part ways is half the point.
5. Write in English or Swedish, whichever works best. English helps if someone else wants to follow along.
6. Keep private things out. The repo is public, so nothing about a person or from a private chat unless they've said it's ok.

## In your commits

```
Side: deliberus | derivation
Harness: claude-code | claude-app | other
```
