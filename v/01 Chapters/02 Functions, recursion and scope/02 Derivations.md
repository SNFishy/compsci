---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 2
page: "derivations"
tags: ["oc/ch02", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 2"]]})
```

> [!tabs]
> [[02 Source Notes|Source]] [[02 Simple Notes|Simple]] **Proofs** [[02 Flashcards|Flashcards]] [[02 Practice Questions|Questions]] [[02 Exam Paper|Paper]] [[02 Definitions|Defs]] [[02 Equations|Eqns]] [[01 Derivations|◀ 1]] [[03 Derivations|3 ▶]]

# 2 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 2, step by step. Practise putting the steps in order in [[Build the Proof]].

## Tracing a recursive function with two parameters

> [!given] Start
> `def p(a, b): return 1 if b == 0 else a * p(a, b - 1)`, called as `p(3, 4)`

1. `p(3, 4)` needs $3 \times$ `p(3, 3)`.
2. `p(3, 3)` needs $3 \times$ `p(3, 2)`, which needs $3 \times$ `p(3, 1)`, which needs $3 \times$ `p(3, 0)`.
3. The base case `p(3, 0)` returns 1.
4. Unwinding: `p(3, 1)` is $3 \times 1 = 3$.
5. `p(3, 2)` is $3 \times 3 = 9$ and `p(3, 3)` is $3 \times 9 = 27$.
6. `p(3, 4)` is $3 \times 27 = 81$.

> [!result] Result
> The function finds $a^b$, so the result is $3^4 = 81$ using 5 calls.

## Counting the calls of recursive Fibonacci

> [!given] Start
> `fib(n)` returns `n` when $n < 2$ and otherwise calls `fib(n - 1)` and `fib(n - 2)`. Let $C(n)$ be the number of calls made.

1. $C(0) = 1$ and $C(1) = 1$, because a base case makes no more calls.
2. For $n \geq 2$ there is this call plus all the calls below it: $C(n) = 1 + C(n-1) + C(n-2)$.
3. $C(2) = 1 + 1 + 1 = 3$.
4. $C(3) = 1 + 3 + 1 = 5$ and $C(4) = 1 + 5 + 3 = 9$.
5. $C(5) = 1 + 9 + 5 = 15$ and $C(6) = 1 + 15 + 9 = 25$.

> [!result] Result
> Finding the 6th Fibonacci number, 8, takes 25 calls, and the count keeps growing exponentially.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
