---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 22
page: "defs"
tags: ["oc/ch22", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 22"]]})
```

> [!tabs]
> [[22 Source Notes|Source]] [[22 Simple Notes|Simple]] [[22 Derivations|Proofs]] [[22 Flashcards|Flashcards]] [[22 Practice Questions|Questions]] [[22 Exam Paper|Paper]] **Defs** [[22 Equations|Eqns]] [[21 Definitions|◀ 21]] [[23 Definitions|23 ▶]]

# 22 · Definitions

> [!hero] Chapter 22: Asymptotic analysis and recurrences

> [!lede]
> Chapter 22: Asymptotic analysis and recurrences

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Big-O
An asymptotic upper bound: f is at most a constant times g for all large enough n.

### Big-Omega
An asymptotic lower bound: f is at least a constant times g for all large enough n.

### Big-Theta
A tight bound: f is both Big-O and Big-Omega of g.

### Little-o
A strict upper bound: the ratio f(n)/g(n) tends to 0.

### Witness
A pair of constants c and n0 that shows an asymptotic bound holds.

### Worst-case cost
The largest cost of an algorithm over all inputs of size n.

### Harmonic sum
The sum of 1/i for i from 1 to n, which grows like the natural log of n.

### Recurrence
An equation that defines a function using its values on smaller inputs.

### Recursion tree
A tree with one node for each recursive call, labelled with the work done in that call alone.

### Master theorem
A result that solves recurrences of the form T(n) = aT(n/b) + f(n) by comparing f(n) with the number of leaves.

### Critical exponent
The value of log base b of a, which gives the growth in the number of leaves.

### Regularity condition
The requirement in case 3 of the master theorem that the work shrinks by a constant factor from each level to the next.

### Substitution method
Proving a guessed solution of a recurrence by induction.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
