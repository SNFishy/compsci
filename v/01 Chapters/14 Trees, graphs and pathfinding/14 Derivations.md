---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 14
page: "derivations"
tags: ["oc/ch14", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 14"]]})
```

> [!tabs]
> [[14 Source Notes|Source]] [[14 Simple Notes|Simple]] **Proofs** [[14 Flashcards|Flashcards]] [[14 Practice Questions|Questions]] [[14 Exam Paper|Paper]] [[14 Definitions|Defs]] [[14 Equations|Eqns]] [[13 Derivations|◀ 13]] [[15 Derivations|15 ▶]]

# 14 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 14, step by step. Practise putting the steps in order in [[Build the Proof]].

## Tracing Dijkstra's algorithm on a small graph

> [!given] Start
> undirected edges P-Q 2, P-R 6, Q-R 3, Q-S 8, R-S 1, starting at P

1. Set $d(P) = 0$ and every other distance to infinity.
2. Visit P: $d(Q) = 2$ and $d(R) = 6$.
3. Visit Q, the smallest unvisited: $d(R) = \min(6, 2 + 3) = 5$ and $d(S) = 2 + 8 = 10$.
4. Visit R at 5: $d(S) = \min(10, 5 + 1) = 6$.
5. Visit S at 6: no neighbours are left to improve.
6. Trace back from S: it was reached from R, which was reached from Q, which was reached from P.

> [!result] Result
> the shortest path from P to S is P, Q, R, S with length 6

## Why a visited vertex in Dijkstra's algorithm is final

> [!given] Start
> no weight is negative, and $u$ is the unvisited vertex with the smallest known distance $d(u)$

1. Suppose there is some other path from the start to $u$.
2. That path must leave the visited vertices at some point. Call the first unvisited vertex on it $x$.
3. The part of the path up to $x$ has length at least $d(x)$, because every edge out of a visited vertex has been considered.
4. $d(x) \ge d(u)$, because $u$ was chosen as the smallest.
5. The rest of the path, from $x$ to $u$, has length at least 0, because no weight is negative.

> [!result] Result
> every other path to $u$ has length at least $d(u)$, so $d(u)$ is the shortest distance

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
