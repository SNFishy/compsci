---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 13
page: "defs"
tags: ["oc/ch13", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 13"]]})
```

> [!tabs]
> [[13 Source Notes|Source]] [[13 Simple Notes|Simple]] [[13 Derivations|Proofs]] [[13 Flashcards|Flashcards]] [[13 Practice Questions|Questions]] [[13 Exam Paper|Paper]] **Defs** [[13 Equations|Eqns]] [[12 Definitions|◀ 12]] [[14 Definitions|14 ▶]]

# 13 · Definitions

> [!hero] Chapter 13: Searching, sorting and Big-O

> [!lede]
> Chapter 13: Searching, sorting and Big-O

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Linear search
A search that checks each item in turn from the start until the target is found or the list ends.

### Binary search
A search on a sorted list that compares the target with the middle item and discards the half that cannot contain it.

### Bubble sort
A sort that makes repeated passes, swapping neighbouring items that are in the wrong order.

### Insertion sort
A sort that takes each item in turn and inserts it into its correct place in the sorted section before it.

### Merge sort
A divide and conquer sort that splits a list into halves, sorts them and merges the sorted halves.

### Quick sort
A divide and conquer sort that partitions the items around a pivot and then sorts each part.

### Pivot
The item in a quick sort that all the other items in the section are compared with.

### Big-O notation
A way to describe an upper limit on how the time or memory of an algorithm grows with input size.

### Time complexity
How the number of steps an algorithm takes grows with the size of its input.

### Space complexity
How the amount of memory an algorithm needs grows with the size of its input.

### Stable sort
A sort that keeps items with equal keys in their original order.

### In-place sort
A sort that rearranges the data within the original list, using very little extra memory.

### Tractable problem
A problem that can be solved by an algorithm that runs in polynomial time or better.

### Heuristic
A rule of thumb that gives a good enough answer in reasonable time but may not give the best answer.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
