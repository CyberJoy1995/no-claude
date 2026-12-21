# Let the next researcher use these tools, too

21 December 2026 · No Claude Project · Draft open letter

A researcher shares a few lines of code so someone else can reproduce an experiment. A reader spots an error. Another tries a different approach. Many of us have been on both sides of that exchange. We worry that it could become a one-way street.

## Who gets to do the next experiment?

On December 18, Anthropic [announced plans](https://www.anthropic.com/news/expanding-safeguards-ai-research) to block external requests for large language model pretraining research starting with its next Opus. This includes small experiments on training data, tokenizers, architectures, optimizers and scaling. Its internal research models are exempt.

The announcement leaves ordinary programming and other kinds of machine learning outside the intended scope. Users can continue blocked tasks on an earlier model.

Anthropic argues that techniques that reduce training costs may spread rapidly. The company can test and control the release of internal discoveries. We take that concern seriously. We also want to know how an independent lab can study the same questions.

Consider a student trying to reproduce a result with less computing power. Comparing two tokenizers is precisely the kind of task where help designing an experiment or debugging code can matter. If the best tools for that work stay inside the companies building them, a small number of institutions may gain increasing control over which questions get answered.

## What we ask of Anthropic

We share our work as open source. That does not mean we accept one-sided terms. If Anthropic uses publicly shared work to train models, we want others to have the opportunity to pursue the same research.

1. **Explain the limits.** Publish examples of blocked work, mistakes, appeal options and review dates. Offer independent researchers a route to request access.
2. **Explain the uses.** Distinguish crawling, submissions, training, distillation and evaluation. Let creators register preferences and see what happened to their requests.
3. **Explain what happens after a task.** When a programmer asks Claude to debug a function, respect the choices of the programmer and author about further use. Explain mandatory retention, duration and deletion procedures.

This is a criticism of unequal research access. We make no finding of illegality or claim that a particular work has been used for training or distillation.

## Ways to participate

On December 19, The Shop published [MIT + NO CLAUDE](https://github.com/the-shop/mitnc). Section 2(c) preserves room for independent tool use. We build on that distinction between a user's request and a provider's own purposes.

A long-running project may have hundreds of contributors. Its maintainers might want to speak without changing the terms. Authors of a new release may be able to choose a restricted license. A publisher might only control its website. Our [library](../kit/README.md) separates these options. A party-specific restriction falls outside the OSI definition of open source.

We welcome people who use Claude. Someone took the time to share the work we learned from. We want the next researcher to have that opportunity, too.

[Announcement](https://www.anthropic.com/news/expanding-safeguards-ai-research) · [Original license](../upstream/LICENSE) · [Public discussion](../assets/SOURCES.md)
