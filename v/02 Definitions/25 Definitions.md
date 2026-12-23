---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 25
page: "defs"
tags: ["oc/ch25", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 25"]]})
```

> [!tabs]
> [[25 Source Notes|Source]] [[25 Simple Notes|Simple]] [[25 Derivations|Proofs]] [[25 Flashcards|Flashcards]] [[25 Practice Questions|Questions]] [[25 Exam Paper|Paper]] **Defs** [[25 Equations|Eqns]] [[24 Definitions|◀ 24]] [[26 Definitions|26 ▶]]

# 25 · Definitions

> [!hero] Chapter 25: Sorting in depth

> [!lede]
> Chapter 25: Sorting in depth

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Merge sort
A sort that recursively sorts two halves of a list and then merges them in linear time.

### Quicksort
A sort that partitions a list around a pivot and then recursively sorts the items on each side.

### Pivot
The item that quicksort uses to divide the other items into smaller and larger groups.

### Partition
The step of quicksort that rearranges a list so the pivot is in its final position with smaller items before it and larger items after it.

### Heap sort
A sort that builds a max-heap and repeatedly swaps the largest item to the end of the list.

### Comparison sort
A sort that gets information about its keys only by comparing pairs of them.

### Decision tree
A binary tree whose internal nodes are comparisons and whose leaves are the possible results of an algorithm.

### Stable sort
A sort that keeps items with equal keys in their original relative order.

### In-place sort
A sort that uses only a small amount of extra memory besides the list itself.

### Counting sort
A sort for small integer keys that counts how often each key occurs and uses running totals to place items.

### Radix sort
A sort that applies a stable sort to each digit of the keys, from least to most significant.

### Adaptive sort
A sort that runs faster when the input is already partly in order.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
