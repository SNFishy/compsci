---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 25
page: "simple"
tags: ["oc/ch25", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 25"]]})
```

> [!tabs]
> [[25 Source Notes|Source]] **Simple** [[25 Derivations|Proofs]] [[25 Flashcards|Flashcards]] [[25 Practice Questions|Questions]] [[25 Exam Paper|Paper]] [[25 Definitions|Defs]] [[25 Equations|Eqns]] [[24 Simple Notes|◀ 24]] [[26 Simple Notes|26 ▶]]

# 25 · Sorting in depth (simple)

> [!lede]
> Chapter 25 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 25, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 25})
```

> [!oneline] In one sentence
> The best general sorting methods take about n log n steps, nothing based only on comparing items can do better, and whole numbers can be sorted faster by dealing them into piles digit by digit.

Imagine sorting a pile of exam papers. Merge sort gives half to a friend, waits for two sorted piles and then merges them by looking at the top paper of each. Quicksort picks one paper, makes a pile of lower marks and a pile of higher marks, and repeats on each pile. Heap sort keeps the highest mark on top and takes it off each time.

If the marks are whole numbers from 0 to 100, you need not compare papers at all. Lay out 101 trays, drop each paper in its tray, then collect the trays in order. That is counting sort.

## Divide and conquer sorts (25.1-25.2)
- [[25 Definitions#Merge sort|Merge sort]] splits first and does its work when it joins the halves.
- [[25 Definitions#Quicksort|Quicksort]] does its work first, when it splits around a [[25 Definitions#Pivot|pivot]].
- Merge sort is always n log n. Quicksort can be quadratic if the pivots are bad, and a random pivot makes that very unlikely.

## Heap sort (25.3)
- Build a max-heap, then swap the largest item to the end again and again.
- It needs almost no extra memory and never becomes quadratic.

## The speed limit (25.4)
- Each comparison gives one yes or no answer, so it can at best halve the number of possible orders.
- There are n! possible orders, so about n log n comparisons are needed in the worst case.
- This limit covers only a [[25 Definitions#Comparison sort|comparison sort]].

## Sorting without comparing (25.5-25.6)
- [[25 Definitions#Counting sort|Counting sort]] counts how often each key occurs.
- [[25 Definitions#Radix sort|Radix sort]] sorts by the last digit first and works towards the first digit.
- A [[25 Definitions#Stable sort|stable sort]] keeps ties in their original order, and radix sort depends on this.

## Common mistakes
- Saying that no sort can be faster than n log n. The limit is only for sorts that compare items.
- Doing radix sort from the most significant digit without keeping the groups apart.
- Forgetting that a sorted list is the worst case for quicksort with a last-item pivot.

## Links to related chapters
- [[13 Simple Notes|13 · Searching, sorting and Big-O]]: the A-level sorts and the idea of Big-O.
- [[22 Simple Notes|22 · Asymptotic analysis and recurrences]]: how to solve the recurrences used here.
- [[24 Simple Notes|24 · Balanced trees and heaps]]: the heap that heap sort needs.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 25})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 25, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
