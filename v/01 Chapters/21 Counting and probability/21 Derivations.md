---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 21
page: "derivations"
tags: ["oc/ch21", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 21"]]})
```

> [!tabs]
> [[21 Source Notes|Source]] [[21 Simple Notes|Simple]] **Proofs** [[21 Flashcards|Flashcards]] [[21 Practice Questions|Questions]] [[21 Exam Paper|Paper]] [[21 Definitions|Defs]] [[21 Equations|Eqns]] [[20 Derivations|◀ 20]] [[22 Derivations|22 ▶]]

# 21 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 21, step by step. Practise putting the steps in order in [[Build the Proof]].

## The formula for combinations

> [!given] Start
> a set of $n$ different items, from which $k$ are chosen

1. Choose them in order: $n$ options, then $n - 1$, down to $n - k + 1$.
2. By the product rule there are $n(n-1)\cdots(n-k+1) = \frac{n!}{(n-k)!}$ ordered choices.
3. Each unordered selection of $k$ items appears in $k!$ different orders.
4. So the number of ordered choices is $k!$ times the number of selections.
5. Divide by $k!$.

> [!result] Result
> $\binom{n}{k} = \frac{n!}{k!(n-k)!}$

## Expected number of trials until a success

> [!given] Start
> independent trials that succeed with probability $p > 0$, and $E$ is the expected number of trials up to and including the first success

1. One trial is always made, which contributes 1.
2. With probability $p$ it succeeds and no more trials are needed.
3. With probability $1 - p$ it fails, and the situation is the same as at the start, so $E$ more trials are expected.
4. So $E = 1 + (1-p)E$.
5. Rearrange: $pE = 1$ (the expected value is finite, since long runs of failures have geometrically small probability).

> [!result] Result
> $E = 1/p$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
