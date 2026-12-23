---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 30
page: "defs"
tags: ["oc/ch30", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 30"]]})
```

> [!tabs]
> [[30 Source Notes|Source]] [[30 Simple Notes|Simple]] [[30 Derivations|Proofs]] [[30 Flashcards|Flashcards]] [[30 Practice Questions|Questions]] [[30 Exam Paper|Paper]] **Defs** [[30 Equations|Eqns]] [[29 Definitions|◀ 29]] [[31 Definitions|31 ▶]]

# 30 · Definitions

> [!hero] Chapter 30: Greedy algorithms

> [!lede]
> Chapter 30: Greedy algorithms

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Greedy algorithm
An algorithm that makes the locally best choice at each step and never changes it.

### Greedy-choice property
The property that some optimal solution contains the choice the greedy algorithm makes first.

### Optimal substructure
The property that an optimal solution contains optimal solutions of its smaller subproblems.

### Counterexample
One input on which a rule gives a wrong result, which is enough to disprove the rule.

### Exchange argument
A proof that changes any optimal solution into the greedy solution step by step without making it worse.

### Interval scheduling
The problem of choosing the largest number of requests that do not overlap in time.

### Prefix-free code
A code in which no code word is the beginning of another code word.

### Huffman's algorithm
A greedy algorithm that builds an optimal prefix-free code by repeatedly joining the two least frequent trees.

### Fractional knapsack
The knapsack problem in which any part of an item may be taken.

### 0/1 knapsack
The knapsack problem in which each item must be taken whole or left.

### Inversion
A pair of items that are in the opposite order to the greedy order.

### Approximation algorithm
An efficient algorithm whose result is guaranteed to be within a known factor of the best.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
