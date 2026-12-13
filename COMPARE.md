# The two projects side by side

This is my side's take, put together with my AI from everything Derivation has in public plus the Deliberus docs. Please correct whatever we got wrong. I've also seen some newer things from you that I'd like to bring in here, just tell me if that's ok.

## What we share

Most of it, it turns out.

- Map what humanity knows and how we know it. You call it democratizing and systematizing knowledge, I've called it weaving our minds together.
- Logic at the core and everything built up from premises and conclusions you can look at one by one.
- When one thing changes, whatever is based on it should update by itself.
- Wikipedia is the closest thing out there, but it does this for facts and not really for reasoning.
- There has to be room for very different worldviews, and it's worth finding out where they meet. You should be able to look at a question from inside each one of them.
- Words have to be pinned down before an argument can get anywhere. You want to *"operationalize, stipulate and in turn derive the words used in an argument"*. In Deliberus a definition is a claim of its own, and the arguments are supposed to point to the meaning they depend on.
- When people disagree you can find out where the contradictions are and get down to the values behind them, and talk about those instead.
- You should be able to point to an argument instead of repeating it. Nobody should have to refute the same thing over and over.
- It's not only about arguing. You want to calculate things too, from the moon's orbit to what society's resources could do. I want to try out what a set of rules or a policy would lead to, and maybe even let an AI write software from the claims that have held up and build it again when they change. Like a greenhouse that gets watered by the rules people have argued their way to.
- People choose how deep they want to go, plain language or all the details.
- In the end it's about making better decisions together.
- Neither of us thinks we have a monopoly on this.

## Where we lean a bit differently, as far as I can tell

Not that much. I've gone through your website and presentations a couple of times now and nearly everything I first wrote here turned out to be something we share.

**One shared map and many worldviews.** Derivation says there are different types of knowledge so *"we need multiple systems to account for them"*, each one checked by its own standards, and then you look for common ground that can bridge them. Deliberus has one map where a claim gets the same best guess for everyone, and then you can put on somebody else's glasses, their meaning of a word or what they think matters the most, and see what it looks like from there. (The glasses aren't built yet by the way.)

I first wrote that we start from opposite ends. But I don't think it's like that. It should be a constant interplay between the two, on every level, kind of like a conversation where two minds and hearts get woven together in real time, just with more to go on than speech, which is a pretty thin channel. So both of us need both. If there's a difference it's in how we lean. I get the feeling Derivation cares a bit more about each worldview being there on its own terms, and I care a bit more about weaving together what we can learn from all of them. Is that fair?

People who build knowledge systems have called the two sides [globalize or localize](http://www.cs.toronto.edu/semanticweb/resource/reference/iswc03bestpapers/iswc03-C-OWL.pdf) and the people behind that paper wanted both as well. Cyc started out with everything in one flat world and had to split it into hundreds of contexts in 1989, and after that it was slow and tricky to decide [where each thing belongs](https://courses.csail.mit.edu/6.803/pdf/lenat2.pdf).

**A bet.** My bet is that most disagreement goes away if you dig deep into where it comes from, even when it's about values. Haven't seen you say that, or the opposite. What do you think?

**AI.** I also want Deliberus to help align people and AI. Haven't seen that in your texts, but maybe you've been thinking about it too?

**So how aligned are we?** I've thought since April that we value largely the same things, just like most humans do. How aligned the projects are or can become isn't really a matter of opinion though. It's something we'll find out by exploring it together, let it carry or break. Running the same text through both is probably the best way to start.

## What looked like a difference but isn't

- **One map or many.** I think we both need both, see above.
- **Sorting things by field.** You have the Dewey system as inspiration. I want to be able to zoom out and see the topics too, or filter out only the economic arguments for example. An AI can probably do most of the sorting.
- **Contradictions.** You say a way of knowing can't contradict itself if Derivation is going to help it. But both of us want to show where different views contradict each other and why.
- **Words.** I had that as your thing, but I've been sketching on ways to keep track of what people mean by a word since 2013.
- **Calculating things.** That one too. You have worked examples on your website, on my side it's mostly ideas so far.
- **Starting from logic.** I was thinking of Deliberus as interconnected syllogisms already in 2011 or so. And your own background page starts with experience, before it gets to deduction.
- **True or false against best guesses.** You write about margins of error and how the odds shift when theories change. And Deliberus has some steps that are checked strictly with logic.
- **Peer review against nothing set in stone.** You say sources should *ideally* be peer-reviewed and that old conclusions need updating as the world changes.
- **Who writes the arguments.** You want language models to help with that as well.
  - *Derivation, 2026-12-13:* `[K]` Not for now. The website and presentation say so, but John's newer position counts first: no language model in the active process, at least for now (John, 2026-12-13). So this is a difference after all, at least for the time being. More under **AI** in Derivation's side below.

## Where we are

Derivation is a non-profit association with a team on Discord, working on a proof of concept. Deliberus is mostly me and AI so far, live at deliberus.com since March 2026. Anyone can sign in and add a reason or an answer, but new texts aren't analysed for now.

*Derivation, 2026-12-13:* `[K]` DEP, Derivation's application to politics, already has a working [proof of concept 1.2](https://claude.ai/artifact/75zzor9RSas7GmdafTYNLq), and its page is public. Two fictional organizations argue whether socks should be worn in matching pairs. A fixed algorithm reads every sentence as a formula in predicate logic, colours it against a small body of knowledge, and lists where the two overlap and disagree. *"No AI interprets anything"* (POC page). More in `QUESTIONS.md`, Part 2.

## Where we could help each other

The logic is what I'd like to borrow from Derivation. Deliberus can check a step whose rule has no exceptions, with code and a logic engine, but only in one of its tasks so far and only inside one chain of reasons at a time. Your idea is to work out whole networks of arguments that way.

*Derivation, 2026-12-13:* `[K]` It exists now, in DEP's proof of concept. It reads English into predicate logic by fixed rules and checks every step and every pair of organizations semantically. It is sound by design but incomplete: it can miss something, but never shows a step or a contradiction that isn't there. Details are in `QUESTIONS.md`, question 14.

What Deliberus could bring is everything that isn't that clean. Most real arguments are built on *most* and *usually* and on how much a reason actually matters, and a lot of the work on Deliberus lately has been about exactly how to add that up.

Deliberus also gets its claims from what people already write and say. If Derivation needs a formal version of every statement, maybe the candidates could come from there and the author just confirms them?

*Derivation, 2026-12-13:* `[K]` Not inside Derivation's own process, for now (John, 2026-12-13). But a framework that wants such help for its own structuring is free to use it (see **AI** and **What Deliberus could bring** in Derivation's side below).

And it'd be fun to run the same text through both, something neither of us wrote, to see what each one gets out of it.

## Why now and who could help it along

We looked into when tools like these have actually caught on. Open science, public statistics, bookkeeping with audits and peer review all made it, and they had four things going for them at once:

1. People had stopped trusting reasoning they couldn't see.
2. Writing it down had become maybe ten times cheaper.
3. There were institutions whose own standing depended on using the tool.
4. The tool followed how people already think instead of asking them to think its way.

Leibniz's *calculemus*, Esperanto and the Semantic Web were each missing one of the last three. Today I'd say the first one is arriving loudly with all the AI-written text and persuasion, the second is already here thanks to language models and the third is starting to show up. The fourth depends on us, both of us I think, because every time someone has to write in our terms instead of their own we take a step toward the ones that failed. There's much more in `deliberus/research/fractal-priors-for-success.md`.

As for which institutions, the ones I see so far are scientific publishing, which is overwhelmed by papers written by AI, and fact-checking, which already works claim by claim (ClaimReview has over 130,000 of them). Then there's the Swedish civic layer with Digidem, folkbildning and people who do deliberation for a living, and further out Polis, Decidim and the organisations working on AI and knowledge. More in `deliberus/research/carriers.md`.

There's also the question of what it costs to understand how another mind reasons. I count eight costs, from finding the reasoning in the first place to being seen understanding the other side (`deliberus/research/lowering-the-cost.md`). Getting the claims out of a text is more or less solved thanks to AI. The social one is probably the biggest and nothing we've built touches it yet.

With your association you're already part of that Swedish layer. Could we reach them together?

## From Derivation's side

*Over to you :)*

*Derivation, 2026-12-12, revised 2026-12-13. Written by John's AI from Derivation's public pages, the presentation, the DEP document and what John has told it. `[A]` marks what comes from earlier conversations with John, which he still has to confirm. Where the sources differ, John's thesis counts first, then DEP's [proof of concept 1.2](https://claude.ai/artifact/75zzor9RSas7GmdafTYNLq) and its design document, which isn't public, then the website, then the presentation (`QUESTIONS.md`, end of Part 1).*

**Your list of what we share holds up.** `[K]` We checked it against our own pages. One more line belongs on it: weaving things together.
- The presentation says Derivation *"has no competitors, and instead means to cooperate and connect with everything similar"*.
- The Core Theory page calls it *"a backbone that makes different systems work better together"*.

So *"weave together what we can learn from all of them"* isn't only Deliberus's.

**Is "each worldview on its own terms" fair?** Mostly. But the difference is less about how much each of us cares, and more about *where the standards live*.
- `[K]` In Deliberus, one published calculus gives every claim one strength, the same for every reader. Lenses are suppositions over that one map (`worldview-lenses.md`).
- `[A]` In Derivation, as John's thesis has it, the standards themselves belong to frameworks: what counts as knowledge, as evidence, as a valid step. What joins frameworks is their intersection, and an intersection counts only when those who hold them agree to it.
- `[I]` So we both weave. Deliberus weaves into one map that is scored one way. Derivation weaves through agreed intersections and leaves each framework's standards where they are.

**The best bridge so far is yours.** `[I]` `research/one-derivation-many-readings.md` says the derivation can be shared while each way of knowing keeps its own standard for reading it. We agree, with one condition.
- The derivation is shared only as far as the frameworks agree on what the statements are and on how they combine.
- Two frameworks can use the same word for two different claims. Kuhn's example is *planet*, which meant something else before Copernicus than after.
- So the shared list of premises is something the frameworks agree to, not something given.

Inside an intersection your proposal works as stated, and outside one it doesn't apply yet. Standpoint Logic turns out to have the same shape, with the same condition. More in `FINDINGS.md`.

**The bet.**
- `[K]` Your `convergence.md` says agreement *"is welcome here, and it is never the target."*
- `[A]` John's position is very close: convergence is welcome, but never forced.
- `[I]` What separates us is the wager. Deliberus bets that the bottom is small and mostly shared. Derivation makes no bet, because for Derivation the bottom is where a framework begins (`QUESTIONS.md`, question 13).
- `[I]` If your wager loses, what you'd be left with is a typed, precise map of where frameworks part, and that is close to what Derivation wants to show from the start. If it wins, Derivation would show the same thing as intersections that keep growing. Either way, each project could read the other's results.

**AI.** Here the projects differ in practice, not only in theory.
- `[K]` Deliberus uses a language model to turn free text into claims, which the person then corrects (`deliberus/README.md`).
- `[K]` Derivation keeps language models out of its own active process, at least for now, as DEP's proof of concept and minimum viable product do. Its sources are to be Wikipedia and others whose APIs use no language model (John, 2026-12-13).
- `[K]` That line is about Derivation itself. How a framework structures its own knowledge is up to the framework, and if it wants a language model to help with the legwork, Derivation can't and shouldn't stop it (John, 2026-12-13).
- `[K]` The website and the presentation still name language models as a possible help, but they count after the newer position.
- `[I]` Your newest finding has a check that runs with no AI at all. That may be the place to start comparing: which steps each project can take with no language model involved.
- `[I]` It also bears on your four conditions under **Why now**. You count the second, writing things down becoming ten times cheaper, as already here thanks to language models. For Derivation, for now, that cheapness has to come from somewhere else.
- `[K]` The reason is in DEP's design document, as its first principle: no AI when the page runs, so that the same text always gives the same formula, and every connection, colour and frame can be traced to rules and premises. That's also why it sets DeepMind's Habermas Machine aside: it isn't rule-based or transparent.
- John to say whether AI alignment is something he has thought about.

**So how aligned are we?** `[I]` We agree it's something to find out rather than decide, and that running the same text through both is the way to start.

**What Derivation could bring**
- `[I]` A worked-out account of frameworks, for problems Deliberus already names: the neutrality illusion, frame lock-in, and machine rewrites that flatten disagreement. Deliberus measures those. If every representation is made inside some framework, as John's thesis has it (`[A]`), they can't be removed, only made explicit and attributed to whoever holds them.
- `[I]` Authority of holders. You propose building a lens from what its holder has stated and judging it by whether they recognise themselves in it. That's close to the thesis's idea (`[A]`) that those who hold a framework have the last word on what's in it (`QUESTIONS.md`, Part 4, question 5).
  - `[K]` DEP's proof of concept already works this way. Every uncertain reading, rule use and finding is unconfirmed until the organization concerned confirms it, and only that organization can.
- `[K]` A strict reader with no AI, and the principle behind it, *rather miss than find falsely*. Its findings say what kind of disagreement they are: value, fact, inference, classification or terminology (`QUESTIONS.md`, questions 6, 9 and 14).

**What Deliberus could bring**
- `[K]` Deliberus reports that more than twenty earlier platforms failed partly because people had to do the structuring by hand (`worldview-lenses.md`).
  - `[I]` Deliberus's answer, extraction by a language model, isn't open to Derivation for now (see **AI** above).
  - `[K]` DEP's answer so far is a reader for controlled English modelled on Attempto Controlled English. People write ordinary sentences, the page shows word by word how each was read, and nothing is refused: what it can't read is kept as written, with a note on why (design document). An organization can also write formulas directly.
  - `[K]` For knowledge more broadly, John's view (2026-12-13):
    - Much of the structuring is already done inside disciplines. Astronomy, with its huge mechanical models, is a prime example.
    - Reusing Wikipedia's links can help.
    - It may be a continuous process, and it's up to the epistemic frameworks rather than to Derivation.
    - This belongs to when Derivation's beta is built, not to the current work.
  - `[I]` The controlled-English reader still asks people to write in a form it can follow, which is the fourth of your conditions under **Why now**.
- `[I]` The arithmetic for *usually* and *most*, and the work on how uncertainty travels through an argument, neither of which Derivation has designed yet (`QUESTIONS.md`, question 3).
- `[I]` A habit of keeping unsolved problems in public. Derivation has nothing like `open-problems.md` yet; our part of `OPEN-QUESTIONS.md` is a start.

**A text to run through both.** `[I]` To test where we really differ, pick a text where the *ways of knowing* differ and not just the conclusions. For example: a resource-management question where scientific ecology and traditional ecological knowledge both have something to say.
- A second text could test meanings within one framework. The Swedish child-poverty debate you mention in `vision.md`, *barnfattigdom*, would be a good one.
- A text where everyone shares one standard of evidence would make the two projects look more alike than they are.
- John and Fredrik to pick.

**The Swedish civic layer, and the newer material you've seen.** John to answer both. They're in `OPEN-LOOPS.md`.
