---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 22
page: "simple"
tags: ["oc/ch22", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 22"]]})
```

> [!tabs]
> [[22 Source Notes|Source]] **Simple** [[22 Derivations|Proofs]] [[22 Flashcards|Flashcards]] [[22 Practice Questions|Questions]] [[22 Exam Paper|Paper]] [[22 Definitions|Defs]] [[22 Equations|Eqns]] [[21 Simple Notes|◀ 21]] [[23 Simple Notes|23 ▶]]

# 22 · Asymptotic analysis and recurrences (simple)

> [!lede]
> Chapter 22 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 22, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 22})
```

> [!oneline] In one sentence
> Asymptotic notation compares how fast costs grow, and a recurrence describes the cost of a program that calls itself.

Imagine two ways to deliver leaflets. One takes an hour to organise and then one second per house. The other needs no organising but takes ten seconds per house. For three houses the second is better. For ten thousand houses the first wins easily, and the hour of setting up hardly matters. Asymptotic analysis asks who wins in the end, for big jobs.

For recursive programs, picture a manager who splits a job between helpers, who split it between their own helpers, and so on. Add up the work done on each level of this family tree and you have the total cost. Sometimes the boss does most of it, sometimes the people at the bottom do, and sometimes every level does the same.

## The three symbols (22.1, 22.2)
- [[22 Definitions#Big-O|Big-O]]: grows no faster than. [[22 Definitions#Big-Omega|Big-Omega]]: grows no slower than. [[22 Definitions#Big-Theta|Big-Theta]]: grows at the same rate.
- Constants and smaller terms do not matter.
- Logs grow more slowly than any power of n, and powers grow more slowly than exponentials.

## Loops (22.3)
- Write the cost as a sum, then add it up.
- 1 + 2 + 4 + ... + n is less than 2n, because the last term dominates.
- 1 + 1/2 + 1/3 + ... + 1/n grows like log n.

## Recursion (22.4, 22.5, 22.6)
- A [[22 Definitions#Recurrence|recurrence]] describes the cost in terms of smaller inputs.
- Draw a [[22 Definitions#Recursion tree|recursion tree]] and add up each level.
- The [[22 Definitions#Master theorem|master theorem]] gives the answer directly for equal splits.

## Common mistakes
- Saying that Big-O means worst case. It is an upper bound on any function.
- Using the master theorem on a recurrence with n - 1 in it.
- Letting the constant change during a proof by substitution.

## Links to related chapters
- [[13 Simple Notes|13 · Searching, sorting and Big-O]]: the informal version of these ideas.
- [[20 Simple Notes|20 · Proof and induction for algorithms]]: substitution is a proof by induction.
- [[25 Simple Notes|25 · Sorting in depth]]: applies recurrences to quicksort and proves a lower bound.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 22})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 22, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
