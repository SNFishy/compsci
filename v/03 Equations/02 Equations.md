---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 2
page: "eqns"
tags: ["oc/ch02", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 2"]]})
```

> [!tabs]
> [[02 Source Notes|Source]] [[02 Simple Notes|Simple]] [[02 Derivations|Proofs]] [[02 Flashcards|Flashcards]] [[02 Practice Questions|Questions]] [[02 Exam Paper|Paper]] [[02 Definitions|Defs]] **Eqns** [[01 Equations|◀ 1]] [[03 Equations|3 ▶]]

# 2 · Equations

> [!hero] Chapter 2: Functions, recursion and scope

> [!lede]
> Chapter 2: Functions, recursion and scope

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Factorial
$$ n! = \begin{cases} 1 & n = 0 \\ n \times (n-1)! & n > 0 \end{cases} $$
where $n$ = non-negative whole number
Use when writing or tracing the standard recursive example.

### Fibonacci numbers
$$ F(n) = F(n-1) + F(n-2), \quad F(0) = 0, \ F(1) = 1 $$
where $n$ = position in the sequence, $F(n)$ = value at that position
Use when a recursive function has two base cases and two recursive calls.

### Calls made by simple recursion
$$ C = n + 1 $$
where $C$ = total number of calls, $n$ = starting argument that falls by 1 each time until it reaches a base case of 0
Use for the number of stack frames needed by a function such as factorial.

### Composition of functions
$$ (g \circ f)(x) = g(f(x)) $$
where $f$ = function applied first, $g$ = function applied second, $x$ = input
Use when combining two functions into one (AQA functional programming).

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
