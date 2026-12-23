---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 20
page: "simple"
tags: ["oc/ch20", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 20"]]})
```

> [!tabs]
> [[20 Source Notes|Source]] **Simple** [[20 Derivations|Proofs]] [[20 Flashcards|Flashcards]] [[20 Practice Questions|Questions]] [[20 Exam Paper|Paper]] [[20 Definitions|Defs]] [[20 Equations|Eqns]] [[19 Simple Notes|◀ 19]] [[21 Simple Notes|21 ▶]]

# 20 · Proof and induction for algorithms (simple)

> [!lede]
> Chapter 20 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 20, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 20})
```

> [!oneline] In one sentence
> A proof is an argument that covers every case at once, and induction does it by showing that each case leads to the next.

Imagine a long line of dominoes. You cannot check each one, but you can check two things: the first one will fall, and any domino that falls will knock over the next. Then you know that they all fall, even if the line never ends. That is induction.

A loop works the same way. If something is true before the loop starts, and each trip round the loop keeps it true, then it is still true when the loop ends. If you choose that "something" well, it tells you that the answer is right.

## Ways to prove things (20.1)
- [[20 Definitions#Direct proof|Direct]]: start from what is given and reason forwards.
- [[20 Definitions#Proof by contrapositive|Contrapositive]]: prove "not Q leads to not P".
- [[20 Definitions#Proof by contradiction|Contradiction]]: assume the opposite and find something impossible.

## Induction (20.2, 20.3)
- The [[20 Definitions#Base case|base case]] starts the chain and the [[20 Definitions#Inductive step|inductive step]] continues it.
- [[20 Definitions#Strong induction|Strong induction]] lets you use all the earlier cases.
- [[20 Definitions#Structural induction|Structural induction]] does the same for trees and lists.

## Programs (20.4, 20.5, 20.6)
- A [[20 Definitions#Loop invariant|loop invariant]] is true before and after every trip round the loop.
- A [[20 Definitions#Variant|variant]] is a natural number that keeps shrinking, so the loop must end.
- For recursion, trust the smaller calls and check how the answers are joined.

## Common mistakes
- Leaving out the base case.
- Assuming the result for k + 1 inside the inductive step.
- Proving that the answer is right if the loop stops, and forgetting to prove that it stops.

## Links to related chapters
- [[19 Simple Notes|19 · Logic, sets and relations]]: the statements that we prove.
- [[22 Simple Notes|22 · Asymptotic analysis and recurrences]]: induction is used to solve recurrences.
- [[30 Simple Notes|30 · Greedy algorithms]]: exchange arguments, another kind of correctness proof.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 20})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 20, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
