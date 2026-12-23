---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 43
page: "derivations"
tags: ["oc/ch43", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 43"]]})
```

> [!tabs]
> [[43 Source Notes|Source]] [[43 Simple Notes|Simple]] **Proofs** [[43 Flashcards|Flashcards]] [[43 Practice Questions|Questions]] [[43 Exam Paper|Paper]] [[43 Definitions|Defs]] [[43 Equations|Eqns]] [[42 Derivations|◀ 42]] [[44 Derivations|44 ▶]]

# 43 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 43, step by step. Practise putting the steps in order in [[Build the Proof]].

## Deriving Amdahl's law

> [!given] Start
> serial time $T_1$, serial fraction $s$, and $p$ cores that share the rest perfectly.

1. The serial part takes $sT_1$ on any number of cores.
2. The parallel part takes $(1-s)T_1$ on one core and $(1-s)T_1/p$ on $p$ cores.
3. So $T_p = sT_1 + (1-s)T_1/p$.
4. The speedup is $S_p = T_1/T_p$, and $T_1$ cancels.
5. As $p \to \infty$ the term $(1-s)/p$ goes to 0.

> [!result] Result
> $S_p = \dfrac{1}{s + (1-s)/p}$, with limit $1/s$

## Deriving Brent's bound

> [!given] Start
> a task graph of unit tasks with work $T_1$ and span $T_\infty$, run by a greedy scheduler on $p$ cores.

1. Call a time step complete if all $p$ cores are busy, and incomplete otherwise.
2. Each complete step does $p$ units of work, so there are at most $T_1/p$ of them.
3. In an incomplete step every ready task is being run, since the scheduler is greedy.
4. So an incomplete step shortens the longest remaining chain by 1.
5. There are therefore at most $T_\infty$ incomplete steps.

> [!result] Result
> $T_p \le T_1/p + T_\infty$

## Why both registers cannot be 0 under sequential consistency

> [!given] Start
> thread 1 runs `x = 1; r1 = y`, thread 2 runs `y = 1; r2 = x`, and both variables start at 0.

1. Suppose that `r1 = 0`. Then the read of `y` came before the write `y = 1`.
2. Program order puts `x = 1` before the read of `y`.
3. Program order puts `y = 1` before the read of `x`.
4. Chain these together: `x = 1`, read of `y`, `y = 1`, read of `x`.
5. So the read of `x` sees 1, and `r2 = 1`.

> [!result] Result
> at least one of `r1` and `r2` is 1

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
