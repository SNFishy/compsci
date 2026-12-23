---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 31
page: "defs"
tags: ["oc/ch31", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 31"]]})
```

> [!tabs]
> [[31 Source Notes|Source]] [[31 Simple Notes|Simple]] [[31 Derivations|Proofs]] [[31 Flashcards|Flashcards]] [[31 Practice Questions|Questions]] [[31 Exam Paper|Paper]] **Defs** [[31 Equations|Eqns]] [[30 Definitions|◀ 30]] [[32 Definitions|32 ▶]]

# 31 · Definitions

> [!hero] Chapter 31: Dynamic programming

> [!lede]
> Chapter 31: Dynamic programming

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Dynamic programming
A method that solves a problem by solving each of its overlapping subproblems once and storing the results.

### Overlapping subproblems
The property that a recursive solution meets the same smaller problems many times.

### Memoisation
Storing the results of a recursive function so that each set of arguments is calculated only once.

### Tabulation
Filling a table of subproblem answers from the smallest upwards, without recursion.

### Recurrence relation
An equation that gives the answer to a problem in terms of answers to smaller ones.

### Base case
A subproblem small enough to be answered directly.

### Subsequence
The characters left after deleting zero or more characters of a string without changing the order.

### Longest common subsequence
The longest string that is a subsequence of both of two given strings.

### Edit distance
The fewest insertions, deletions and substitutions of single characters that turn one string into another.

### Trace back
Following the stored choices from the final table entry to recover an optimal solution.

### Pseudo-polynomial
Having a running time that is polynomial in the value of a number in the input but not in its number of bits.

### Interval DP
Dynamic programming in which each subproblem is a contiguous stretch of the input.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
