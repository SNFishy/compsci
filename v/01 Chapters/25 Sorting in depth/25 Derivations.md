---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 25
page: "derivations"
tags: ["oc/ch25", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 25"]]})
```

> [!tabs]
> [[25 Source Notes|Source]] [[25 Simple Notes|Simple]] **Proofs** [[25 Flashcards|Flashcards]] [[25 Practice Questions|Questions]] [[25 Exam Paper|Paper]] [[25 Definitions|Defs]] [[25 Equations|Eqns]] [[24 Derivations|◀ 24]] [[26 Derivations|26 ▶]]

# 25 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 25, step by step. Practise putting the steps in order in [[Build the Proof]].

## The comparison sorting lower bound

> [!given] Start
> any correct comparison sort and $n$ distinct items

1. Model the algorithm for size $n$ as a binary decision tree, where each internal node is one comparison.
2. Two different input orders need different rearrangements, so there are at least $n!$ leaves.
3. A binary tree of height $h$ has at most $2^h$ leaves, so $2^h \ge n!$.
4. Taking logarithms gives $h \ge \log_2(n!)$.
5. At least $n/2$ of the factors of $n!$ are $n/2$ or more, so $n! \ge (n/2)^{n/2}$.
6. Therefore $h \ge \frac{n}{2}\log_2\frac{n}{2}$, which is $\Omega(n\log n)$.

> [!result] Result
> every comparison sort needs $\Omega(n\log n)$ comparisons in the worst case

## The running time of merge sort

> [!given] Start
> $T(n)=2T(n/2)+cn$ with $T(1)=c$ and $n$ a power of 2

1. The top level of the recursion does $cn$ work to merge.
2. The next level has 2 sublists of size $n/2$, so it does $2\cdot c\,n/2 = cn$ work.
3. In general level $i$ has $2^i$ sublists of size $n/2^i$, which is again $cn$ in total.
4. The sublists reach size 1 at level $\log_2 n$, so there are $\log_2 n + 1$ levels.
5. The total is $cn(\log_2 n+1)$.

> [!result] Result
> $T(n)=\Theta(n\log n)$

## Radix sort is correct

> [!given] Start
> keys with $d$ digits, sorted by a stable sort on digit 1 (least significant), then digit 2, up to digit $d$

1. Claim: after pass $i$ the keys are in order of their last $i$ digits.
2. The claim holds after pass 1, because that pass sorts by the last digit.
3. Assume it holds after pass $i-1$ and consider two keys $x$ and $y$ after pass $i$.
4. If their $i$th digits differ, pass $i$ puts the one with the smaller digit first, which is correct.
5. If their $i$th digits are equal, stability keeps the order from pass $i-1$, which is correct by the assumption.

> [!result] Result
> after pass $d$ the keys are fully sorted

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
