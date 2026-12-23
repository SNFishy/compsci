---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 13
page: "derivations"
tags: ["oc/ch13", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 13"]]})
```

> [!tabs]
> [[13 Source Notes|Source]] [[13 Simple Notes|Simple]] **Proofs** [[13 Flashcards|Flashcards]] [[13 Practice Questions|Questions]] [[13 Exam Paper|Paper]] [[13 Definitions|Defs]] [[13 Equations|Eqns]] [[12 Derivations|◀ 12]] [[14 Derivations|14 ▶]]

# 13 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 13, step by step. Practise putting the steps in order in [[Build the Proof]].

## Why binary search needs about log n comparisons

> [!given] Start
> a sorted list of $n$ items, where $2^{k-1} \le n < 2^k$

1. One comparison with the middle item leaves at most $\lfloor n/2 \rfloor$ items.
2. After 2 comparisons at most $n/4$ items are left, and after $m$ comparisons at most $n/2^m$.
3. Since $n < 2^k$, after $k$ comparisons fewer than $1$ item is left, so the search has ended.
4. From $2^{k-1} \le n < 2^k$ we get $k - 1 = \lfloor \log_2 n \rfloor$.

> [!result] Result
> at most $k = \lfloor \log_2 n \rfloor + 1$ comparisons, which is $O(\log n)$

## Counting comparisons in a bubble sort

> [!given] Start
> a list of $n$ items, sorted without an early stop

1. Pass 1 compares every neighbouring pair: $n - 1$ comparisons.
2. The largest item is now in place, so pass 2 needs only $n - 2$ comparisons.
3. This continues until the last pass, which makes 1 comparison.
4. The total is $(n-1) + (n-2) + \dots + 1 = \frac{n(n-1)}{2}$.
5. Expanding gives $\frac{1}{2}n^2 - \frac{1}{2}n$. Keep the fastest growing term and drop the constant.

> [!result] Result
> bubble sort is $O(n^2)$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
