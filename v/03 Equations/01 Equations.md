---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 1
page: "eqns"
tags: ["oc/ch01", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 1"]]})
```

> [!tabs]
> [[01 Source Notes|Source]] [[01 Simple Notes|Simple]] [[01 Derivations|Proofs]] [[01 Flashcards|Flashcards]] [[01 Practice Questions|Questions]] [[01 Exam Paper|Paper]] [[01 Definitions|Defs]] **Eqns** [[02 Equations|2 ▶]]

# 1 · Equations

> [!hero] Chapter 1: Programming fundamentals

> [!lede]
> Chapter 1: Programming fundamentals

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Quotient and remainder
$$ a = (a \operatorname{DIV} b) \times b + (a \operatorname{MOD} b) $$
where $a$ = number being divided, $b$ = positive whole number you divide by
Use when splitting an amount into units, or to check a DIV and MOD answer.

### Values in a range
$$ N = \left\lceil \frac{b - a}{s} \right\rceil $$
where $N$ = number of values in `range(a, b, s)`, $a$ = start, $b$ = stop (not included), $s$ = positive step
Use when counting how many times a loop runs, provided the stop is at least the start.

### Passes of nested loops
$$ T = r \times c $$
where $T$ = times the inner body runs, $r$ = passes of the outer loop, $c$ = passes of the inner loop each time
Use for loops where the inner count does not depend on the outer variable.

### A triangular nested loop
$$ \sum_{i=0}^{n-1} i = \frac{n(n-1)}{2} $$
where $n$ = passes of the outer loop, $i$ = outer loop variable and also the number of inner passes
Use when the inner loop is `for j in range(i)`.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
