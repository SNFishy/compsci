---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 22
page: "derivations"
tags: ["oc/ch22", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 22"]]})
```

> [!tabs]
> [[22 Source Notes|Source]] [[22 Simple Notes|Simple]] **Proofs** [[22 Flashcards|Flashcards]] [[22 Practice Questions|Questions]] [[22 Exam Paper|Paper]] [[22 Definitions|Defs]] [[22 Equations|Eqns]] [[21 Derivations|◀ 21]] [[23 Derivations|23 ▶]]

# 22 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 22, step by step. Practise putting the steps in order in [[Build the Proof]].

## Solving the merge sort recurrence with a tree

> [!given] Start
> $T(n) = 2T(n/2) + cn$ and $T(1) = c$, with $n = 2^k$

1. The root does $cn$ work and makes 2 calls of size $n/2$.
2. Level $i$ has $2^i$ calls of size $n/2^i$, each doing $cn/2^i$ work.
3. So every level costs $2^i \cdot cn/2^i = cn$.
4. The size reaches 1 at level $k = \log_2 n$, so there are $\log_2 n + 1$ levels.
5. Multiply the cost of one level by the number of levels.

> [!result] Result
> $T(n) = cn(\log_2 n + 1) = \Theta(n \log n)$

## Showing that $\log(n!) = \Theta(n \log n)$

> [!given] Start
> $\log(n!) = \sum_{i=1}^{n} \log i$, with logs to base 2 and $n \ge 4$

1. Upper bound: each term is at most $\log n$, so the sum is at most $n \log n$.
2. Lower bound: keep only the terms with $i \ge n/2$. There are at least $n/2$ of them.
3. Each of these is at least $\log(n/2) = \log n - 1$.
4. So the sum is at least $\frac{n}{2}(\log n - 1)$.
5. For $n \ge 4$, $\log n - 1 \ge \frac{1}{2}\log n$, so the sum is at least $\frac{1}{4} n \log n$.

> [!result] Result
> both bounds hold, so $\log(n!) = \Theta(n \log n)$

## Karatsuba multiplication beats the school method

> [!given] Start
> multiply two $n$-digit numbers $x = 10^{m}a + b$ and $y = 10^{m}c + d$ with $m = n/2$

1. $xy = 10^{2m}ac + 10^m(ad + bc) + bd$ needs four products of half size.
2. The direct recurrence is $T(n) = 4T(n/2) + \Theta(n)$, which gives $\Theta(n^2)$.
3. Notice that $ad + bc = (a+b)(c+d) - ac - bd$.
4. So three products are enough: $ac$, $bd$ and $(a+b)(c+d)$. (The last may have one more digit, which does not change the growth.)
5. The recurrence becomes $T(n) = 3T(n/2) + \Theta(n)$, and case 1 applies.

> [!result] Result
> $T(n) = \Theta(n^{\log_2 3}) \approx \Theta(n^{1.585})$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
