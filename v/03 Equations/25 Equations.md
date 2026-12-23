---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 25
page: "eqns"
tags: ["oc/ch25", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 25"]]})
```

> [!tabs]
> [[25 Source Notes|Source]] [[25 Simple Notes|Simple]] [[25 Derivations|Proofs]] [[25 Flashcards|Flashcards]] [[25 Practice Questions|Questions]] [[25 Exam Paper|Paper]] [[25 Definitions|Defs]] **Eqns** [[24 Equations|◀ 24]] [[26 Equations|26 ▶]]

# 25 · Equations

> [!hero] Chapter 25: Sorting in depth

> [!lede]
> Chapter 25: Sorting in depth

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Merge sort recurrence
$$ T(n)=2T\!\left(\frac{n}{2}\right)+\Theta(n)=\Theta(n\log n) $$
where $T(n)$ = running time on $n$ items, $n$ = number of items
Use for merge sort in every case and for quicksort when every split is even.

### Quicksort worst case
$$ T(n)=T(n-1)+\Theta(n)=\Theta(n^2) $$
where $T(n)$ = running time on $n$ items
Use when each pivot is the smallest or largest item of its sublist. The exact number of comparisons is $n(n-1)/2$.

### Comparison lower bound
$$ h \ge \lceil \log_2(n!) \rceil = \Omega(n\log n) $$
where $h$ = comparisons needed in the worst case, $n$ = number of distinct items
Use for proving that no comparison sort can have a better worst case than $n\log n$.

### Cost of radix sort
$$ T = \Theta\big(d\,(n+b)\big) $$
where $d$ = number of digits per key, $n$ = number of keys, $b$ = base of the digits
Use when choosing a base: a larger base means fewer passes but a larger count table.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
