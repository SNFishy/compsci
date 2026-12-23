---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 13
page: "source"
tags: ["oc/ch13", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 13"]]})
```

> [!tabs]
> **Source** [[13 Simple Notes|Simple]] [[13 Derivations|Proofs]] [[13 Flashcards|Flashcards]] [[13 Practice Questions|Questions]] [[13 Exam Paper|Paper]] [[13 Definitions|Defs]] [[13 Equations|Eqns]] [[12 Source Notes|◀ 12]] [[14 Source Notes|14 ▶]]

# 13 · Searching, sorting and Big-O

> [!lede]
> The full notes for chapter 13, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 13 · Source Notes
> Written for this site from the AQA and OCR A-level Computer Science specifications; read alongside *Algorithmic Problem Solving with Python* (Schneider, Broschat, Dahmen) and Isaac Computer Science, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 13, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 13})
```

## Contents
[[#13.1 Linear search|13.1]] · [[#13.2 Binary search|13.2]] · [[#13.3 Bubble sort and insertion sort|13.3]] · [[#13.4 Merge sort|13.4]] · [[#13.5 Quick sort|13.5]] · [[#13.6 Big-O notation|13.6]]

## 13.1 Linear search

> [!sec]- Read 13.1
> A **linear search** looks at each item in turn until it finds the target or runs out of items. It works on any list, sorted or not, and on structures such as linked lists that have no fast way to jump to the middle.
>
> ```python
> def linear_search(items, target):
>     for i in range(len(items)):
>         if items[i] == target:
>             return i
>     return -1
>
> print(linear_search([7, 3, 9, 4], 9))   # 2
> print(linear_search([7, 3, 9, 4], 5))   # -1
> ```
>
> The cost is counted in **comparisons with the target**. For a list of $n$ items:
>
> | Case | When | Comparisons |
> |---|---|---|
> | Best | target is first | 1 |
> | Average | target equally likely to be anywhere | (n + 1)/2 |
> | Worst | target is last or missing | n |
>
> The **worst case** is the input of a given size that makes the algorithm do the most work, and it is the case exam questions normally mean. Here it is $n$ comparisons, so doubling the list doubles the work. We say the **time complexity** of linear search is $O(n)$, which describes how the running time grows as the input grows.
>
> Linear search is the right choice when the list is short, unsorted and searched only once, or when items arrive one at a time. Sorting first just to search once costs more than it saves.


## 13.2 Binary search

> [!sec]- Read 13.2
> A **binary search** repeatedly compares the target with the middle item of a sorted list and discards the half that cannot contain it. The list must be sorted, and it must allow direct access to any position, as an array does.
>
> ```python
> def binary_search(a, target):
>     lo, hi = 0, len(a) - 1
>     while lo <= hi:
>         mid = (lo + hi) // 2
>         if a[mid] == target:
>             return mid
>         if a[mid] < target:
>             lo = mid + 1
>         else:
>             hi = mid - 1
>     return -1
>
> data = [4, 8, 15, 16, 23, 42, 57]
> print(binary_search(data, 42))   # 5
> print(binary_search(data, 9))    # -1
> ```
>
> Each comparison leaves at most half of the items, so $n$ items need at most $\lfloor \log_2 n \rfloor + 1$ comparisons. A million items need at most 20. The **search space** is the part of the list where the target could still be, and it is described by `lo` and `hi`.
>
> > [!example] Tracing a search for 42
> > List: 4, 8, 15, 16, 23, 42, 57 at positions 0 to 6.
> > `lo = 0`, `hi = 6`, `mid = 3`: the item is 16. 42 is larger, so `lo = 4`.
> > `lo = 4`, `hi = 6`, `mid = 5`: the item is 42. Found at position 5 after 2 comparisons.
>
> Two details cause most errors. The loop must run while `lo <= hi`, because one item is still left when they are equal. The new limits must be `mid + 1` and `mid - 1`: using `mid` itself can loop for ever. AQA also asks about searching a **binary search tree**, where each comparison moves you one level down. A balanced tree gives the same $O(\log n)$ cost.


## 13.3 Bubble sort and insertion sort

> [!sec]- Read 13.3
> A **bubble sort** makes repeated passes through a list, swapping neighbouring items that are in the wrong order. After pass 1 the largest item is at the end, after pass 2 the second largest is in place, and so on. A flag that records whether any swap happened lets the sort stop early.
>
> An **insertion sort** builds a sorted section at the front of the list and inserts each new item into its correct place by shifting larger items one position right.
>
> ```python
> def bubble(a):
>     a = a[:]
>     for end in range(len(a) - 1, 0, -1):
>         swapped = False
>         for i in range(end):
>             if a[i] > a[i + 1]:
>                 a[i], a[i + 1] = a[i + 1], a[i]
>                 swapped = True
>         if not swapped:
>             break
>     return a
>
> def insertion(a):
>     a = a[:]
>     for i in range(1, len(a)):
>         item, j = a[i], i - 1
>         while j >= 0 and a[j] > item:
>             a[j + 1] = a[j]
>             j -= 1
>         a[j + 1] = item
>     return a
>
> print(bubble([5, 2, 9, 1]))      # [1, 2, 5, 9]
> print(insertion([5, 2, 9, 1]))   # [1, 2, 5, 9]
> ```
>
> Both have a worst case of $n(n-1)/2$ comparisons, for a list in reverse order, which is $O(n^2)$. Both take about $n$ steps on a list that is already sorted (bubble sort only if it has the flag). Both are an **in-place sort**, which means the data is rearranged within the original list using only a constant amount of extra memory. Insertion sort is usually faster in practice and is a good choice for short or nearly sorted lists.
>
> > [!example] One pass of bubble sort on 6, 3, 8, 2
> > Compare 6 and 3: swap, giving 3, 6, 8, 2.
> > Compare 6 and 8: no swap.
> > Compare 8 and 2: swap, giving 3, 6, 2, 8.
> > The largest value, 8, is now in its final place.


## 13.4 Merge sort

> [!sec]- Read 13.4
> A **merge sort** splits a list in half, sorts each half recursively, and then merges the two sorted halves. It is a **divide and conquer** algorithm: it breaks a problem into smaller copies of itself, solves those, and combines the answers.
>
> Merging is easy because both halves are sorted: compare the two front items, take the smaller, and repeat. Merging lists with $n$ items in total takes at most $n - 1$ comparisons.
>
> ```python
> def merge_sort(a):
>     if len(a) <= 1:
>         return a
>     mid = len(a) // 2
>     left, right = merge_sort(a[:mid]), merge_sort(a[mid:])
>     out, i, j = [], 0, 0
>     while i < len(left) and j < len(right):
>         if left[i] <= right[j]:
>             out.append(left[i]); i += 1
>         else:
>             out.append(right[j]); j += 1
>     return out + left[i:] + right[j:]
>
> print(merge_sort([6, 3, 8, 2, 7]))   # [2, 3, 6, 7, 8]
> ```
>
> Halving $n$ items down to single items takes about $\log_2 n$ levels, and each level merges all $n$ items. The total is $O(n \log n)$ in the best, average and worst case. The price is memory: the merge needs a second list, so the **space complexity** is $O(n)$, which describes how the extra memory grows with the input. Using `<=` when comparing keeps equal items in their original order, which makes the sort stable.


## 13.5 Quick sort

> [!sec]- Read 13.5
> A **quick sort** chooses a pivot, partitions the other items into those smaller and those larger than the pivot, and then sorts each part in the same way. The **pivot** is the item that the others are compared with, and after partitioning it is in its final position.
>
> ```python
> def quick_sort(a):
>     if len(a) <= 1:
>         return a
>     pivot, rest = a[0], a[1:]
>     small = [x for x in rest if x < pivot]
>     large = [x for x in rest if x >= pivot]
>     return quick_sort(small) + [pivot] + quick_sort(large)
>
> print(quick_sort([5, 9, 1, 7, 3]))   # [1, 3, 5, 7, 9]
> ```
>
> If the pivot splits the data roughly in half each time, there are about $\log_2 n$ levels and the cost is $O(n \log n)$. If the pivot is always the smallest or largest item, each partition removes only one item. The cost is then $O(n^2)$. This happens with a first-item pivot on a list that is already sorted. Choosing a random pivot, or the median of three items, makes this very unlikely.
>
> | Sort | Best | Average | Worst | Extra memory |
> |---|---|---|---|---|
> | Bubble (with flag) | $O(n)$ | $O(n^2)$ | $O(n^2)$ | $O(1)$ |
> | Insertion | $O(n)$ | $O(n^2)$ | $O(n^2)$ | $O(1)$ |
> | Merge | $O(n \log n)$ | $O(n \log n)$ | $O(n \log n)$ | $O(n)$ |
> | Quick (in place) | $O(n \log n)$ | $O(n \log n)$ | $O(n^2)$ | $O(\log n)$ on average |
>
> **Where the boards differ:** both boards require linear, binary, bubble and merge. OCR H446 also names insertion and quick sort. AQA 7517 names binary tree search and does not require quick sort or insertion sort.


## 13.6 Big-O notation

> [!sec]- Read 13.6
> **Big-O notation** describes an upper limit on how fast the cost of an algorithm grows as the input size $n$ becomes large. To find it, count the steps as a formula in $n$, keep only the fastest growing term, and remove its constant multiplier. So $3n^2 + 10n + 4$ steps is $O(n^2)$.
>
> | Class | Name | Example |
> |---|---|---|
> | $O(1)$ | constant | read `a[i]` from an array |
> | $O(\log n)$ | logarithmic | binary search |
> | $O(n)$ | linear | linear search |
> | $O(n \log n)$ | linearithmic | merge sort |
> | $O(n^2)$ | polynomial | bubble sort |
> | $O(2^n)$ | exponential | try every subset of $n$ items |
> | $O(n!)$ | factorial | try every order of $n$ items |
>
> To read Big-O from code, multiply the counts of nested loops and add the counts of loops that follow each other. A loop that halves or doubles its variable runs about $\log_2 n$ times.
>
> ```python
> def pairs(n):
>     count = 0
>     for i in range(n):
>         for j in range(n):
>             count += 1
>     return count
>
> print(pairs(10), pairs(20))   # 100 400
> ```
>
> Doubling $n$ makes this take four times as long, the sign of a quadratic algorithm.
>
> A **tractable problem** is one that can be solved in polynomial time or better, such as sorting. An **intractable problem** can be solved in theory but has no known polynomial-time solution, so large inputs take far too long. For these we use a **heuristic**, a rule of thumb that finds a good enough answer in a reasonable time without a promise that it is the best.

## Key Terms

[[13 Definitions#Linear search|linear search]], [[13 Definitions#Binary search|binary search]], [[13 Definitions#Bubble sort|bubble sort]], [[13 Definitions#Insertion sort|insertion sort]], [[13 Definitions#Merge sort|merge sort]], [[13 Definitions#Quick sort|quick sort]], [[13 Definitions#Pivot|pivot]], [[13 Definitions#Big-O notation|big-o notation]], [[13 Definitions#Time complexity|time complexity]], [[13 Definitions#Space complexity|space complexity]], [[13 Definitions#Stable sort|stable sort]], [[13 Definitions#In-place sort|in-place sort]], [[13 Definitions#Tractable problem|tractable problem]], [[13 Definitions#Heuristic|heuristic]]

## Summary

How to find and order data, and how to measure the way an algorithm's work grows with the size of its input.

---
Worked problems are in [[13 Practice Questions]] and the chapter paper is [[13 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 13})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 13, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
