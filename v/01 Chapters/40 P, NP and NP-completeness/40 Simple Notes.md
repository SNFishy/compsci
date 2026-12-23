---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 40
page: "simple"
tags: ["oc/ch40", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 40"]]})
```

> [!tabs]
> [[40 Source Notes|Source]] **Simple** [[40 Derivations|Proofs]] [[40 Flashcards|Flashcards]] [[40 Practice Questions|Questions]] [[40 Exam Paper|Paper]] [[40 Definitions|Defs]] [[40 Equations|Eqns]] [[39 Simple Notes|◀ 39]] [[41 Simple Notes|41 ▶]]

# 40 · P, NP and NP-completeness (simple)

> [!lede]
> Chapter 40 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 40, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 40})
```

> [!oneline] In one sentence
> P is the set of problems we can solve quickly, NP is the set whose answers we can check quickly, and nobody knows whether they are the same.

A completed sudoku takes a minute to check, but solving a large one may take hours. Many important problems are like this: timetables, routes, packing. If someone hands you an answer you can test it, but finding one seems to mean trying a huge number of possibilities.

The surprise is that the hardest of these problems are linked. Each can be disguised as any other. A fast method for one would give a fast method for all of them. After decades of trying nobody has found one, so when your problem belongs to this family, it is wise to change the question.

## Easy to solve, easy to check (40.1, 40.2)
- [[40 Definitions#P|P]] means solvable in polynomial time, such as $n^2$ steps.
- [[40 Definitions#NP|NP]] means that a yes answer has a short proof that can be checked quickly.
- Everything in P is also in NP.

## The hardest problems in NP (40.3, 40.4)
- A [[40 Definitions#Polynomial-time reduction|reduction]] turns one problem into another.
- To prove that a new problem is hard, turn a known hard problem into it.
- SAT was the first problem shown to be [[40 Definitions#NP-complete|NP-complete]].

## What to do about them (40.5, 40.6)
- Accept a nearly best answer with a guarantee.
- Look for a special case that is easy.
- Use clever search or a rule of thumb.

## Common mistakes
- Saying that NP means "not polynomial".
- Doing the reduction the wrong way round.
- Claiming that NP-complete problems have been proved to need exponential time. They have not.

## Links to related chapters
- [[17 Simple Notes|17 · Models of computation]]: tractable and intractable problems at A-level.
- [[41 Simple Notes|41 · Automata and computability]]: problems that no algorithm can solve at all.
- [[31 Simple Notes|31 · Dynamic programming]]: the knapsack method that is only pseudo-polynomial.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 40})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 40, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
