---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 20
page: "defs"
tags: ["oc/ch20", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 20"]]})
```

> [!tabs]
> [[20 Source Notes|Source]] [[20 Simple Notes|Simple]] [[20 Derivations|Proofs]] [[20 Flashcards|Flashcards]] [[20 Practice Questions|Questions]] [[20 Exam Paper|Paper]] **Defs** [[20 Equations|Eqns]] [[19 Definitions|◀ 19]] [[21 Definitions|21 ▶]]

# 20 · Definitions

> [!hero] Chapter 20: Proof and induction for algorithms

> [!lede]
> Chapter 20: Proof and induction for algorithms

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Direct proof
A proof that assumes the hypothesis and reasons step by step to the conclusion.

### Proof by contrapositive
A proof of "if P then Q" that shows "if not Q then not P".

### Proof by contradiction
A proof that assumes the claim is false and derives something impossible.

### Mathematical induction
A method that proves a statement for all natural numbers from a base case and an inductive step.

### Base case
The smallest case of an induction, which is proved directly.

### Inductive step
The part of an induction that shows if the statement holds for k then it holds for k + 1.

### Strong induction
Induction in which the step may assume the statement for all smaller cases.

### Structural induction
Induction on objects that are built up by rules, such as trees and lists.

### Loop invariant
A statement that is true each time the loop condition is about to be tested.

### Variant
A natural number expression that strictly decreases on each iteration, which proves that a loop stops.

### Partial correctness
The property that if an algorithm stops, its answer is right.

### Total correctness
Partial correctness together with a guarantee that the algorithm stops.

### Precondition
What must be true of the input before an algorithm runs.

### Postcondition
What the algorithm guarantees about its result when it finishes.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
