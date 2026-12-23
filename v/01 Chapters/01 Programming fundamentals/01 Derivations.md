---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 1
page: "derivations"
tags: ["oc/ch01", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 1"]]})
```

> [!tabs]
> [[01 Source Notes|Source]] [[01 Simple Notes|Simple]] **Proofs** [[01 Flashcards|Flashcards]] [[01 Practice Questions|Questions]] [[01 Exam Paper|Paper]] [[01 Definitions|Defs]] [[01 Equations|Eqns]] [[02 Derivations|2 ▶]]

# 1 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 1, step by step. Practise putting the steps in order in [[Build the Proof]].

## Extracting the digits of a number

> [!given] Start
> $n = 582$, and the digits are wanted from right to left using DIV and MOD.

1. $582 \operatorname{MOD} 10 = 2$, so the units digit is 2.
2. $582 \operatorname{DIV} 10 = 58$ removes the units digit.
3. $58 \operatorname{MOD} 10 = 8$, so the tens digit is 8.
4. $58 \operatorname{DIV} 10 = 5$, and $5 \operatorname{MOD} 10 = 5$ is the hundreds digit.
5. $5 \operatorname{DIV} 10 = 0$, so the loop stops.

> [!result] Result
> The digits are 2, 8, 5, found with a loop `while n > 0`.

## Tracing a loop that builds a total

> [!given] Start
> `total = 0`, then `for i in range(1, 8, 2): total = total + i * i`

1. The range gives the values 1, 3, 5, 7.
2. After $i = 1$ the total is $0 + 1 = 1$.
3. After $i = 3$ the total is $1 + 9 = 10$.
4. After $i = 5$ the total is $10 + 25 = 35$.
5. After $i = 7$ the total is $35 + 49 = 84$.

> [!result] Result
> The final value of `total` is 84.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
