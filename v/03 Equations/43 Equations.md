---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 43
page: "eqns"
tags: ["oc/ch43", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 43"]]})
```

> [!tabs]
> [[43 Source Notes|Source]] [[43 Simple Notes|Simple]] [[43 Derivations|Proofs]] [[43 Flashcards|Flashcards]] [[43 Practice Questions|Questions]] [[43 Exam Paper|Paper]] [[43 Definitions|Defs]] **Eqns** [[42 Equations|◀ 42]] [[44 Equations|44 ▶]]

# 43 · Equations

> [!hero] Chapter 43: Multicore and parallel performance

> [!lede]
> Chapter 43: Multicore and parallel performance

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Amdahl's law
$$ S_p = \frac{1}{s + \frac{1-s}{p}} $$
where $S_p$ = speedup on $p$ cores, $s$ = fraction of the serial running time that cannot be parallelised
Use when the problem size is fixed. The limit for many cores is $1/s$.

### Gustafson's law
$$ S_p = p - s'(p - 1) $$
where $s'$ = serial fraction of the time measured on the parallel machine, $p$ = number of cores
Use when the problem grows with the machine.

### Greedy scheduling bound
$$ \max\left(\frac{T_1}{p}, T_\infty\right) \le T_p \le \frac{T_1}{p} + T_\infty $$
where $T_1$ = work, $T_\infty$ = span, $T_p$ = time on $p$ cores with a greedy scheduler
Use for estimating the running time of a task graph.

### Dynamic power
$$ P = C V^2 f $$
where $C$ = switched capacitance, $V$ = supply voltage, $f$ = clock frequency
Use for explaining why several slower cores can use less power than one fast core.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
