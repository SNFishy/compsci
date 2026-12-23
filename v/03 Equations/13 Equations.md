---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 13
page: "eqns"
tags: ["oc/ch13", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 13"]]})
```

> [!tabs]
> [[13 Source Notes|Source]] [[13 Simple Notes|Simple]] [[13 Derivations|Proofs]] [[13 Flashcards|Flashcards]] [[13 Practice Questions|Questions]] [[13 Exam Paper|Paper]] [[13 Definitions|Defs]] **Eqns** [[12 Equations|◀ 12]] [[14 Equations|14 ▶]]

# 13 · Equations

> [!hero] Chapter 13: Searching, sorting and Big-O

> [!lede]
> Chapter 13: Searching, sorting and Big-O

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Linear search, average comparisons
$$ \text{average} = \frac{n + 1}{2} $$
where $n$ = number of items in the list
Use when the target is in the list and equally likely to be at any position.

### Binary search, worst case
$$ C_{\max} = \lfloor \log_2 n \rfloor + 1 $$
where $C_{\max}$ = the largest number of items compared with the target, $n$ = number of items in the sorted list
Use for the greatest number of middle items a binary search can look at.

### Bubble and insertion sort, worst case
$$ \sum_{i=1}^{n-1} i = \frac{n(n-1)}{2} $$
where $n$ = number of items, $i$ = comparisons made in one pass
Use for a list in reverse order, which gives the most comparisons.

### Merge sort
$$ T(n) \approx n \log_2 n $$
where $T(n)$ = number of items merged over all levels, $n$ = number of items
Use when you need an estimate of the work in a merge sort.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
