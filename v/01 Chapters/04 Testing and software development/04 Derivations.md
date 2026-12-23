---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 4
page: "derivations"
tags: ["oc/ch04", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 4"]]})
```

> [!tabs]
> [[04 Source Notes|Source]] [[04 Simple Notes|Simple]] **Proofs** [[04 Flashcards|Flashcards]] [[04 Practice Questions|Questions]] [[04 Exam Paper|Paper]] [[04 Definitions|Defs]] [[04 Equations|Eqns]] [[03 Derivations|◀ 3]] [[05 Derivations|5 ▶]]

# 4 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 4, step by step. Practise putting the steps in order in [[Build the Proof]].

## A trace table for a doubling loop

> [!given] Start
> `x = 1`, `n = 0`, then `while x < 20:` repeat `x = x * 2` and `n = n + 1`, then output `n`.

1. Start: $x = 1$, $n = 0$, and $1 < 20$ is true.
2. Pass 1 gives $x = 2$, $n = 1$. Pass 2 gives $x = 4$, $n = 2$.
3. Pass 3 gives $x = 8$, $n = 3$. Pass 4 gives $x = 16$, $n = 4$, and $16 < 20$ is still true.
4. Pass 5 gives $x = 32$, $n = 5$.
5. $32 < 20$ is false, so the loop ends and 5 is output.

> [!result] Result
> The output is 5, the smallest whole number $k$ for which $2^k \geq 20$.

## Choosing tests to cover every branch

> [!given] Start
> `if a > 0: x = 1` with `else: x = 2`, followed by `if b > 0: y = 1` with `else: y = 2`.

1. There are 2 independent decisions, so there are $2^2 = 4$ paths.
2. Test A uses $a = 5$, $b = 5$ and takes the true branch of both.
3. Test B uses $a = -5$, $b = -5$ and takes the false branch of both.
4. Every branch has now been run once, using only 2 tests.
5. The paths true-false and false-true have not been run, so a fault that depends on the mixture could remain.

> [!result] Result
> 2 tests cover every branch, but 4 tests are needed to cover every path.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
