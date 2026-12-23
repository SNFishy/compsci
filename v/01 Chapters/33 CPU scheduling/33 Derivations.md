---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 33
page: "derivations"
tags: ["oc/ch33", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 33"]]})
```

> [!tabs]
> [[33 Source Notes|Source]] [[33 Simple Notes|Simple]] **Proofs** [[33 Flashcards|Flashcards]] [[33 Practice Questions|Questions]] [[33 Exam Paper|Paper]] [[33 Definitions|Defs]] [[33 Equations|Eqns]] [[32 Derivations|◀ 32]] [[34 Derivations|34 ▶]]

# 33 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 33, step by step. Practise putting the steps in order in [[Build the Proof]].

## Shortest job first is optimal for average turnaround

> [!given] Start
> $n$ jobs that all arrive at time 0, one core and no pre-emption

1. Suppose that some order has a job of length $b$ directly before a job of length $a$, where $b>a$.
2. Let the first of the two start at time $t$. They finish at $t+b$ and $t+b+a$.
3. Swap them. They now finish at $t+a$ and $t+a+b$.
4. The sum of these two finish times changes from $2t+2b+a$ to $2t+2a+b$, so it falls by $b-a>0$.
5. All the other jobs finish at the same times as before.
6. So an order with such a pair is not optimal, and the only order without one is increasing length.

> [!result] Result
> running the jobs in increasing order of length minimises the average turnaround time

## Effect of repeated estimates in the exponential average

> [!given] Start
> $\tau_{n+1}=\alpha t_n+(1-\alpha)\tau_n$

1. Substitute $\tau_n=\alpha t_{n-1}+(1-\alpha)\tau_{n-1}$.
2. This gives $\tau_{n+1}=\alpha t_n+\alpha(1-\alpha)t_{n-1}+(1-\alpha)^2\tau_{n-1}$.
3. Repeating the substitution gives the weight $\alpha(1-\alpha)^k$ to the burst $k$ steps before the last one.
4. Since $0<1-\alpha<1$, these weights get smaller for older bursts.

> [!result] Result
> recent bursts count most, and old ones are gradually forgotten

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
