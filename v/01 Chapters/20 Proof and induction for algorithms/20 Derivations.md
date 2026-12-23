---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 20
page: "derivations"
tags: ["oc/ch20", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 20"]]})
```

> [!tabs]
> [[20 Source Notes|Source]] [[20 Simple Notes|Simple]] **Proofs** [[20 Flashcards|Flashcards]] [[20 Practice Questions|Questions]] [[20 Exam Paper|Paper]] [[20 Definitions|Defs]] [[20 Equations|Eqns]] [[19 Derivations|◀ 19]] [[21 Derivations|21 ▶]]

# 20 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 20, step by step. Practise putting the steps in order in [[Build the Proof]].

## Correctness of finding the maximum

> [!given] Start
> `m = a[0]`, then for `i` from 1 to $n - 1$: if `a[i] > m` then `m = a[i]`, with $n \ge 1$

1. Invariant: at the start of the iteration with index $i$, $m$ is the largest of $a_0, \dots, a_{i-1}$.
2. Initialisation: at $i = 1$, $m = a_0$, the largest of a single item.
3. Maintenance, $a_i > m$: $a_i$ is larger than all earlier items, so it is the new maximum and $m$ is set to it.
4. Maintenance, $a_i \le m$: the old maximum is still the largest of $a_0, \dots, a_i$.
5. Termination: the loop runs exactly $n - 1$ times and ends with $i = n$.

> [!result] Result
> $m$ is the largest of $a_0, \dots, a_{n-1}$

## A binary tree of height h has at most $2^{h+1} - 1$ nodes

> [!given] Start
> height is the number of edges on the longest path from the root to a leaf, and a single node has height 0

1. Base case: $h = 0$ gives one node, and $2^{1} - 1 = 1$.
2. Assume the claim for all heights less than $h$, where $h \ge 1$.
3. A tree of height $h$ has a root and at most two subtrees, each of height at most $h - 1$.
4. By the hypothesis each subtree has at most $2^{h} - 1$ nodes.
5. The total is at most $1 + 2(2^h - 1) = 2^{h+1} - 1$.

> [!result] Result
> the bound holds for every height, so a tree with $n$ nodes has height at least $\log_2(n+1) - 1$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
