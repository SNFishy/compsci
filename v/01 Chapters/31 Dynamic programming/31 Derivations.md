---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 31
page: "derivations"
tags: ["oc/ch31", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 31"]]})
```

> [!tabs]
> [[31 Source Notes|Source]] [[31 Simple Notes|Simple]] **Proofs** [[31 Flashcards|Flashcards]] [[31 Practice Questions|Questions]] [[31 Exam Paper|Paper]] [[31 Definitions|Defs]] [[31 Equations|Eqns]] [[30 Derivations|◀ 30]] [[32 Derivations|32 ▶]]

# 31 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 31, step by step. Practise putting the steps in order in [[Build the Proof]].

## The LCS recurrence is correct when the last characters match

> [!given] Start
> prefixes $X_i$ and $Y_j$ with $x_i = y_j$

1. Take any longest common subsequence $Z$ of $X_i$ and $Y_j$.
2. If $Z$ uses neither $x_i$ nor $y_j$, we could add this character to the end and get a longer one. That is impossible.
3. If $Z$ uses only one of them, its last character is matched to an earlier position in the other string. Moving that match to the last position keeps the length.
4. So some longest $Z$ matches $x_i$ with $y_j$.
5. The rest of $Z$ must be a longest common subsequence of $X_{i-1}$ and $Y_{j-1}$, or it could be replaced by a longer one.

> [!result] Result
> $L(i,j)=L(i-1,j-1)+1$

## Tracing the knapsack table

> [!given] Start
> items (value, weight) A (3, 2), B (4, 3), C (5, 4), capacity 5, table entries for capacities 0 to 5

1. With no items the row is 0, 0, 0, 0, 0, 0.
2. Item A adds 3 at every capacity from 2: 0, 0, 3, 3, 3, 3.
3. For item B, capacity 3 and 4 give $\max(3, 0+4)=4$, and capacity 5 gives $\max(3, 3+4)=7$.
4. The row is now 0, 0, 3, 4, 4, 7.
5. For item C, capacity 4 gives $\max(4, 0+5)=5$ and capacity 5 gives $\max(7, 0+5)=7$.
6. The last row is 0, 0, 3, 4, 5, 7.

> [!result] Result
> the best value is 7, using items A and B

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
