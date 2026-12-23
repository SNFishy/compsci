---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 35
page: "derivations"
tags: ["oc/ch35", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 35"]]})
```

> [!tabs]
> [[35 Source Notes|Source]] [[35 Simple Notes|Simple]] **Proofs** [[35 Flashcards|Flashcards]] [[35 Practice Questions|Questions]] [[35 Exam Paper|Paper]] [[35 Definitions|Defs]] [[35 Equations|Eqns]] [[34 Derivations|◀ 34]] [[36 Derivations|36 ▶]]

# 35 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 35, step by step. Practise putting the steps in order in [[Build the Proof]].

## Lock ordering prevents deadlock

> [!given] Start
> all locks have different numbers, and every thread acquires locks only in increasing order

1. Suppose that a deadlock exists. Then there is a cycle of threads $T_1, T_2, \dots, T_k$, where each waits for a lock held by the next one.
2. Let $T_i$ wait for lock number $n_i$, which $T_{i+1}$ holds.
3. Thread $T_{i+1}$ holds $n_i$ and waits for $n_{i+1}$, so by the rule $n_{i+1} > n_i$.
4. Going round the whole cycle gives $n_1 < n_2 < \dots < n_k < n_1$.
5. A number cannot be smaller than itself, so this is a contradiction.

> [!result] Result
> circular wait is impossible, so there is no deadlock

## How an update is lost

> [!given] Start
> `total` is 5, and threads A and B each run `total += 1` without a lock

1. A reads `total` and gets 5.
2. The scheduler switches to B.
3. B reads `total` and also gets 5.
4. B adds 1 and writes 6.
5. The scheduler switches back to A, which still has 5 in its register.
6. A adds 1 and writes 6.

> [!result] Result
> `total` is 6 and not 7, so one update has been lost

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
