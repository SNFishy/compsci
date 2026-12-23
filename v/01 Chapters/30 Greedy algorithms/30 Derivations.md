---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 30
page: "derivations"
tags: ["oc/ch30", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 30"]]})
```

> [!tabs]
> [[30 Source Notes|Source]] [[30 Simple Notes|Simple]] **Proofs** [[30 Flashcards|Flashcards]] [[30 Practice Questions|Questions]] [[30 Exam Paper|Paper]] [[30 Definitions|Defs]] [[30 Equations|Eqns]] [[29 Derivations|◀ 29]] [[31 Derivations|31 ▶]]

# 30 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 30, step by step. Practise putting the steps in order in [[Build the Proof]].

## Earliest finish time first is optimal

> [!given] Start
> greedy accepts $g_1,\dots,g_k$, and an optimal set is $o_1,\dots,o_m$, both in time order

1. Greedy takes the earliest finish of all requests, so $f(g_1)\le f(o_1)$.
2. Assume that $f(g_{r-1})\le f(o_{r-1})$ for some $r\le k$.
3. Then $o_r$ starts after $o_{r-1}$ finishes, so it also starts after $g_{r-1}$ finishes and was available to greedy.
4. Greedy chose the earliest finish among the available requests, so $f(g_r)\le f(o_r)$.
5. By induction $f(g_k)\le f(o_k)$.
6. If $m>k$, then $o_{k+1}$ would be compatible with $g_k$, and greedy would have accepted another request. This is a contradiction.

> [!result] Result
> $m=k$, so greedy accepts as many requests as possible

## Swapping the rarest symbols downwards

> [!given] Start
> an optimal prefix-free tree where $x$ is the least frequent symbol and $a$ is a leaf at the greatest depth

1. Let the depths be $\ell_x \le \ell_a$ and the frequencies $f_x \le f_a$.
2. Before a swap the two symbols cost $f_x\ell_x + f_a\ell_a$.
3. After swapping their places they cost $f_x\ell_a + f_a\ell_x$.
4. The saving is $f_x\ell_x + f_a\ell_a - f_x\ell_a - f_a\ell_x = (f_a-f_x)(\ell_a-\ell_x)$.
5. Both brackets are at least 0, so the swap never raises the cost.

> [!result] Result
> some optimal tree has the least frequent symbol at the greatest depth, and the same argument places the second least frequent as its sibling

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
