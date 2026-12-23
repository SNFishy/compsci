---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 20
page: "eqns"
tags: ["oc/ch20", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 20"]]})
```

> [!tabs]
> [[20 Source Notes|Source]] [[20 Simple Notes|Simple]] [[20 Derivations|Proofs]] [[20 Flashcards|Flashcards]] [[20 Practice Questions|Questions]] [[20 Exam Paper|Paper]] [[20 Definitions|Defs]] **Eqns** [[19 Equations|◀ 19]] [[21 Equations|21 ▶]]

# 20 · Equations

> [!hero] Chapter 20: Proof and induction for algorithms

> [!lede]
> Chapter 20: Proof and induction for algorithms

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### The principle of induction
$$ P(0) \land \forall k\, \big(P(k) \rightarrow P(k+1)\big) \implies \forall n\, P(n) $$
where $P(n)$ = the statement about the natural number n
Use for claims about every natural number. Start from another base value if needed.

### Sum of the first n integers
$$ \sum_{i=1}^{n} i = \frac{n(n+1)}{2} $$
where $n$ = the last integer in the sum
Use for counting the work of nested loops in which the inner loop grows by one each time.

### Geometric sum
$$ \sum_{i=0}^{n} r^i = \frac{r^{n+1} - 1}{r - 1} $$
where $r$ = the common ratio (not equal to 1), $n$ = the largest power
Use for recursion trees and for doubling. With r = 2 the sum is $2^{n+1} - 1$.

### Using an invariant at the end of a loop
$$ \text{Inv} \land \neg \text{Cond} \implies \text{Post} $$
where $\text{Inv}$ = the loop invariant, $\text{Cond}$ = the loop condition, $\text{Post}$ = the postcondition
Use for the last part of a loop correctness proof.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
