---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 25
page: "questions"
tags: ["oc/ch25", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 25"]]})
```

> [!tabs]
> [[25 Source Notes|Source]] [[25 Simple Notes|Simple]] [[25 Derivations|Proofs]] [[25 Flashcards|Flashcards]] **Questions** [[25 Exam Paper|Paper]] [[25 Definitions|Defs]] [[25 Equations|Eqns]] [[24 Practice Questions|◀ 24]] [[26 Practice Questions|26 ▶]]

# 25 · Practice Questions

> [!lede]
> 30 questions for chapter 25

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 25})
```

> [!list]- Show all 30 questions as one long list (for searching or printing)
> ### Question 25-1
> Compare merge sort and quicksort. [4]
>
> > [!mine]- Mark scheme
> > - Both are divide and conquer comparison sorts ✓
> > - Merge sort is O(n log n) in the worst case but quicksort can be O(n^2) ✓
> > - Merge sort needs O(n) extra space but quicksort works in place apart from its stack ✓
> > - Merge sort is stable but quicksort usually is not ✓
>
>
> ### Question 25-2
> Explain what it means for a sort to be stable and give one situation where it matters. [2]
>
> > [!mine]- Mark scheme
> > - Items with equal keys stay in their original relative order ✓
> > - It matters when sorting by a second field, for example by year after sorting by name (or in the passes of radix sort) ✓
>
>
> ### Question 25-3
> Describe how heap sort sorts a list into increasing order. [4]
>
> > [!mine]- Mark scheme
> > - Build a max-heap from the list ✓
> > - Swap the root, which is the largest item, with the last item of the heap ✓
> > - Reduce the heap size by one and sift the new root down ✓
> > - Repeat until only one item remains in the heap ✓
>
>
> ### Question 25-4
> State the running time of counting sort for n keys in the range 0 to k - 1 and explain when it is a good choice. [3]
>
> > [!mine]- Mark scheme
> > - It takes Theta(n + k) time ✓
> > - It is a good choice when k is about the same size as n or smaller ✓
> > - The keys must be integers, or map to integers, in a known range ✓
>
>
> ### Question 25-5
> Why does merge sort use `<=` and not `<` when comparing the front items? [3]
>
> > [!mine]- Model answer
> > With equal keys it then takes the item from the left half first. Left items came first in the original list, so the sort is stable.
>
>
> ### Question 25-6
> Why does radix sort not break the n log n lower bound? [2]
>
> > [!mine]- Model answer
> > The bound is for algorithms that only compare keys. Radix sort uses the digits of the keys as list indices, so the decision tree argument does not apply.
>
>
> ### Question 25-7
> Why is quicksort often faster than heap sort in practice? [2]
>
> > [!mine]- Model answer
> > Partitioning scans neighbouring items, which uses the cache well. Heap sort jumps around the list and does more moves.
>
>
> ### Question 25-8
> Why does a sorting decision tree need at least n! leaves? [2]
>
> > [!mine]- Model answer
> > Each of the n! input orders needs a different rearrangement, so two orders cannot share a leaf.
>
>
> ### Question 25-9
> Why do fast library sorts use insertion sort for short sublists? [2]
>
> > [!mine]- Model answer
> > Insertion sort has very low overhead, so for a few items it beats methods with better growth rates.
>
>
> ### Question 25-10
> True or false? Merge sort runs in linear time on a list that is already sorted. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The basic version still splits and merges at every level, so it takes n log n steps.
>
>
> ### Question 25-11
> True or false? Randomised quicksort can still take quadratic time. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It is possible but extremely unlikely for large n. The expected time is O(n log n).
>
>
> ### Question 25-12
> True or false? Every comparison sort needs at least n log n comparisons on every input. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The bound is for the worst case. Insertion sort uses n - 1 comparisons on sorted input.
>
>
> ### Question 25-13
> True or false? Python's built-in sorted function is stable. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The language documentation guarantees it.
>
>
> ### Question 25-14
> True or false? Counting sort compares pairs of items. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It uses the keys as indices into a table of counts.
>
>
> ### Question 25-15
> True or false? Radix sort gives wrong results if a pass is not stable. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** An unstable pass can destroy the order that earlier passes made among equal digits.
>
>
> ### Question 25-16
> True or false? The pivot is in its final position after partitioning. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Everything smaller is on its left and everything larger is on its right.
>
>
> ### Question 25-17
> The sorted lists `[13, 18, 35, 43]` and `[3, 4, 11]` are merged by repeatedly comparing the two front items and moving the smaller one to the output. When one list is empty, the rest of the other is copied without comparisons. How many comparisons are made? [3]
>
> > [!mine]- Worked answer
> > Compare 13 and 3: output 3.
> > Compare 13 and 4: output 4.
> > Compare 13 and 11: output 11.
> > One list is now empty, so 3 comparisons were made.
> > **Answer: $3$**
>
>
> ### Question 25-18
>
> ```python
> def partition(a):
>     p, i = a[-1], 0
>     for j in range(len(a) - 1):
>         if a[j] <= p:
>             a[i], a[j] = a[j], a[i]
>             i += 1
>     a[i], a[-1] = a[-1], a[i]
> ```
> Give the list `a = [16, 7, 5, 20, 34, 39, 24]` after `partition(a)`, separated by commas. [4]
>
> > [!mine]- Worked answer
> > The pivot is 24.
> > 16 is at most 24: the list is 16, 7, 5, 20, 34, 39, 24 and i = 1.
> > 7 is at most 24: the list is 16, 7, 5, 20, 34, 39, 24 and i = 2.
> > 5 is at most 24: the list is 16, 7, 5, 20, 34, 39, 24 and i = 3.
> > 20 is at most 24: the list is 16, 7, 5, 20, 34, 39, 24 and i = 4.
> > Swap the pivot into index 4: 16, 7, 5, 20, 24, 39, 34.
> > **Answer: $\texttt{16,\ 7,\ 5,\ 20,\ 24,\ 39,\ 34}$**
>
>
> ### Question 25-19
> Quicksort with the last item as pivot sorts a list of 43 distinct items that is already in increasing order. Each partition of k items makes k - 1 comparisons. How many comparisons are made in total? [3]
>
> > [!mine]- Worked answer
> > The pivot is always the largest item, so one side is empty and the other has k - 1 items.
> > The total is 42 + 41 + ... + 1.
> > This is 43 x 42 / 2 = 903.
> > **Answer: $903$**
>
>
> ### Question 25-20
> A comparison-based algorithm merges two sorted lists of 3 and 3 items, all distinct. Use a decision tree to find the smallest whole number of comparisons that the worst case can have according to this argument. [3]
>
> > [!mine]- Worked answer
> > There are C(6, 3) = 20 ways in which the lists can interleave.
> > A binary tree of height h has at most 2^h leaves, and one leaf is needed for each possibility.
> > 2^4 = 16 is too small and 2^5 = 32 is enough.
> > The bound is 5 comparisons.
> > **Answer: $5$**
>
>
> ### Question 25-21
> Counting sort is used on `[0, 4, 2, 0, 4, 4, 2, 3]`, whose keys are from 0 to 4. For each key from 0 to 4, give the index in the sorted output where its block starts (indices begin at 0). If a key does not occur, give the total number of smaller keys. Separate the values with commas. [3]
>
> > [!mine]- Worked answer
> > The counts are 2, 0, 2, 1, 3.
> > Each start is the sum of the counts of all smaller keys.
> > The starts are 0, 2, 2, 4, 5.
> > **Answer: $\texttt{0,\ 2,\ 2,\ 4,\ 5}$**
>
>
> ### Question 25-22
> Least-significant-digit radix sort in base 10 is used on `[180, 849, 774, 360, 399, 451, 603]`. Give the list after the second pass, separated by commas. [4]
>
> > [!mine]- Worked answer
> > Each pass is stable, so items with the same digit keep their order.
> > After sorting by the units digit: 180, 360, 451, 603, 774, 849, 399.
> > After sorting by the tens digit: 603, 849, 451, 360, 774, 180, 399.
> > **Answer: $\texttt{603,\ 849,\ 451,\ 360,\ 774,\ 180,\ 399}$**
>
>
> ### Question 25-23
> Radix sort is used on 1000000 keys of 32 bits each, with 4 bits as one digit. Each pass takes n + b steps, where b is the number of different digit values. How many steps are needed in total? [3]
>
> > [!mine]- Worked answer
> > There are 32 / 4 = 8 passes.
> > b = 2^4 = 16.
> > The total is 8 x (1000000 + 16) = 8000128.
> > **Answer: $8{,}000{,}128$**
>
>
> ### Question 25-24
> Heap sort has built the max-heap `[51, 43, 29, 9, 1, 5, 7]` (root at index 0). It now swaps the root with the last item, reduces the heap size by 1 and sifts the new root down, always swapping with the larger child. Give the whole list after this step, separated by commas. [3]
>
> > [!mine]- Worked answer
> > After the swap: 7, 43, 29, 9, 1, 5, 51. The last item is now in its final place.
> > Sift 7 down among the first 6 items.
> > The list is 43, 9, 29, 7, 1, 5, 51.
> > **Answer: $\texttt{43,\ 9,\ 29,\ 7,\ 1,\ 5,\ 51}$**
>
>
> ### Question 25-25
> The sorted lists `[8, 13, 17, 19, 28, 36]` and `[24, 25, 38, 41]` are merged by repeatedly comparing the two front items and moving the smaller one to the output. When one list is empty, the rest of the other is copied without comparisons. How many comparisons are made? [3]
>
> > [!mine]- Worked answer
> > Compare 8 and 24: output 8.
> > Compare 13 and 24: output 13.
> > Compare 17 and 24: output 17.
> > Compare 19 and 24: output 19.
> > Compare 28 and 24: output 24.
> > Compare 28 and 25: output 25.
> > Compare 28 and 38: output 28.
> > Compare 36 and 38: output 36.
> > One list is now empty, so 8 comparisons were made.
> > **Answer: $8$**
>
>
> ### Question 25-26
>
> ```python
> def partition(a):
>     p, i = a[-1], 0
>     for j in range(len(a) - 1):
>         if a[j] <= p:
>             a[i], a[j] = a[j], a[i]
>             i += 1
>     a[i], a[-1] = a[-1], a[i]
> ```
> Give the list `a = [32, 56, 45, 43, 4, 11, 14, 48]` after `partition(a)`, separated by commas. [4]
>
> > [!mine]- Worked answer
> > The pivot is 48.
> > 32 is at most 48: the list is 32, 56, 45, 43, 4, 11, 14, 48 and i = 1.
> > 45 is at most 48: the list is 32, 45, 56, 43, 4, 11, 14, 48 and i = 2.
> > 43 is at most 48: the list is 32, 45, 43, 56, 4, 11, 14, 48 and i = 3.
> > 4 is at most 48: the list is 32, 45, 43, 4, 56, 11, 14, 48 and i = 4.
> > 11 is at most 48: the list is 32, 45, 43, 4, 11, 56, 14, 48 and i = 5.
> > 14 is at most 48: the list is 32, 45, 43, 4, 11, 14, 56, 48 and i = 6.
> > Swap the pivot into index 6: 32, 45, 43, 4, 11, 14, 48, 56.
> > **Answer: $\texttt{32,\ 45,\ 43,\ 4,\ 11,\ 14,\ 48,\ 56}$**
>
>
> ### Question 25-27
> Quicksort with the last item as pivot sorts a list of 264 distinct items that is already in increasing order. Each partition of k items makes k - 1 comparisons. How many comparisons are made in total? [3]
>
> > [!mine]- Worked answer
> > The pivot is always the largest item, so one side is empty and the other has k - 1 items.
> > The total is 263 + 262 + ... + 1.
> > This is 264 x 263 / 2 = 34716.
> > **Answer: $34{,}716$**
>
>
> ### Question 25-28
> A comparison-based algorithm sorts 11 distinct items. Use a decision tree to find the smallest whole number of comparisons that the worst case can have according to this argument. [3]
>
> > [!mine]- Worked answer
> > There are 11! = 39916800 possible orders.
> > A binary tree of height h has at most 2^h leaves, and one leaf is needed for each possibility.
> > 2^25 = 33554432 is too small and 2^26 = 67108864 is enough.
> > The bound is 26 comparisons.
> > **Answer: $26$**
>
>
> ### Question 25-29
> Counting sort is used on `[1, 0, 3, 1, 3, 1, 3, 3, 0, 2, 1, 3, 2]`, whose keys are from 0 to 3. For each key from 0 to 3, give the index in the sorted output where its block starts (indices begin at 0). If a key does not occur, give the total number of smaller keys. Separate the values with commas. [3]
>
> > [!mine]- Worked answer
> > The counts are 2, 4, 2, 5.
> > Each start is the sum of the counts of all smaller keys.
> > The starts are 0, 2, 6, 8.
> > **Answer: $\texttt{0,\ 2,\ 6,\ 8}$**
>
>
> ### Question 25-30
> Least-significant-digit radix sort in base 10 is used on `[477, 575, 966, 845, 666, 451, 674]`. Give the list after the first pass, separated by commas. [3]
>
> > [!mine]- Worked answer
> > Each pass is stable, so items with the same digit keep their order.
> > After sorting by the units digit: 451, 674, 575, 845, 966, 666, 477.
> > **Answer: $\texttt{451,\ 674,\ 575,\ 845,\ 966,\ 666,\ 477}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
