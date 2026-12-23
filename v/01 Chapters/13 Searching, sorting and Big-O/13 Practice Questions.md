---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 13
page: "questions"
tags: ["oc/ch13", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 13"]]})
```

> [!tabs]
> [[13 Source Notes|Source]] [[13 Simple Notes|Simple]] [[13 Derivations|Proofs]] [[13 Flashcards|Flashcards]] **Questions** [[13 Exam Paper|Paper]] [[13 Definitions|Defs]] [[13 Equations|Eqns]] [[12 Practice Questions|◀ 12]] [[14 Practice Questions|14 ▶]]

# 13 · Practice Questions

> [!lede]
> 32 questions for chapter 13

> [!about]- How this page works
> 18 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 13})
```

> [!list]- Show all 32 questions as one long list (for searching or printing)
> ### Question 13-1
> Describe how a binary search finds an item in a sorted list. [4]
>
> > [!mine]- Mark scheme
> > - compare the target with the middle item ✓
> > - if they are equal the item is found ✓
> > - if the target is smaller keep the lower half, if larger keep the upper half ✓
> > - repeat until found or no items are left ✓
>
>
> ### Question 13-2
> Compare merge sort and bubble sort in terms of time and memory. [4]
>
> > [!mine]- Mark scheme
> > - merge sort is $O(n \log n)$ in the worst case ✓
> > - bubble sort is $O(n^2)$ in the worst case ✓
> > - merge sort needs extra memory of $O(n)$ ✓
> > - bubble sort works in place with $O(1)$ extra memory ✓
>
>
> ### Question 13-3
> State the time complexity of accessing an array element by index, a linear search, and an algorithm that tries every order of n items. [3]
>
> > [!mine]- Mark scheme
> > - $O(1)$ ✓
> > - $O(n)$ ✓
> > - $O(n!)$ ✓
>
>
> ### Question 13-4
> Explain what happens in one partition step of a quick sort. [3]
>
> > [!mine]- Mark scheme
> > - an item is chosen as the pivot ✓
> > - the other items are compared with the pivot and placed in a smaller part or a larger part ✓
> > - the pivot is now in its final position between the two parts ✓
>
>
> ### Question 13-5
> Explain why a linear search may be a better choice than a binary search. [2]
>
> > [!mine]- Mark scheme
> > - the list may be unsorted, and a binary search needs sorted data ✓
> > - sorting for a single search costs more than one linear search ✓
>
>
> ### Question 13-6
> Why must a list be sorted for binary search to work? [2]
>
> > [!mine]- Model answer
> > Comparing the target with the middle item only tells you which half to keep if everything before the middle is smaller and everything after is larger. In an unsorted list the target could be in the discarded half.
>
>
> ### Question 13-7
> Why is binary search $O(\log n)$? [2]
>
> > [!mine]- Model answer
> > Each comparison halves the number of items left. The number of times n can be halved before reaching 1 is about log base 2 of n.
>
>
> ### Question 13-8
> Why can a quick sort take $O(n^2)$ time? [2]
>
> > [!mine]- Model answer
> > If the pivot is always the smallest or largest item, each partition removes only one item. There are then n levels, each with up to n comparisons.
>
>
> ### Question 13-9
> Why might you choose an insertion sort for a nearly sorted list? [2]
>
> > [!mine]- Model answer
> > Each item is already close to its place, so very few shifts are needed. The cost is close to n steps, and no extra memory is needed.
>
>
> ### Question 13-10
> Why do we ignore constants in Big-O notation? [2]
>
> > [!mine]- Model answer
> > Constants depend on the computer and the language, not on the method. For large inputs the growth rate matters far more than a constant multiplier.
>
>
> ### Question 13-11
> True or false? Binary search works on any list as long as the items can be compared. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The list must also be sorted.
>
>
> ### Question 13-12
> True or false? Linear search on a list of n items makes at most n comparisons with the target. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The worst case is a target that is last or missing.
>
>
> ### Question 13-13
> True or false? Merge sort uses less extra memory than bubble sort. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Merge sort needs $O(n)$ extra memory, bubble sort only $O(1)$.
>
>
> ### Question 13-14
> True or false? Quick sort has an average time complexity of $O(n \log n)$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Pivots usually split the data into reasonable parts.
>
>
> ### Question 13-15
> True or false? An $O(n^2)$ algorithm is always slower than an $O(n)$ algorithm for every input size. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** For small n, a large constant in the linear algorithm can make it slower.
>
>
> ### Question 13-16
> True or false? A bubble sort with a swap flag takes $O(n)$ time on a list that is already sorted. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The first pass makes no swaps, so it stops.
>
>
> ### Question 13-17
> True or false? $O(n!)$ grows faster than $O(2^n)$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** From n = 4 onwards n! is larger, and the gap keeps growing.
>
>
> ### Question 13-18
> True or false? A heuristic always finds the best solution. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It finds a good enough solution in reasonable time, with no promise that it is the best.
>
>
> ### Question 13-19
> A binary search looks for 61 in `[21, 31, 39, 58, 61, 64, 79, 88, 90, 96, 98]`, using `mid = (lo + hi) // 2`. List the values it compares with 61, in order, separated by commas. [3]
>
> > [!mine]- Worked answer
> > lo = 0, hi = 10, mid = 5: compare with 64.
> > lo = 0, hi = 4, mid = 2: compare with 39.
> > lo = 3, hi = 4, mid = 3: compare with 58.
> > lo = 4, hi = 4, mid = 4: compare with 61.
> > The values are 64, 39, 58, 61.
> > **Answer: $\texttt{64,\ 39,\ 58,\ 61}$**
>
>
> ### Question 13-20
> What is the greatest number of items that a binary search can compare with the target in a sorted list of 72 items? [2]
>
> > [!mine]- Worked answer
> > The worst case is $\lfloor \log_2 n \rfloor + 1$ comparisons.
> > $2^{6} = 64$ and $2^{7} = 128$, so $\lfloor \log_2 72 \rfloor = 6$.
> > The greatest number is 6 + 1 = 7.
> > **Answer: $7$**
>
>
> ### Question 13-21
> A bubble sort puts `[6, 35, 19, 13, 40, 33, 11, 32]` in ascending order, working from left to right on each pass. Write the list after 3 complete passes. [3]
>
> > [!mine]- Worked answer
> > After pass 1: 6, 19, 13, 35, 33, 11, 32, 40.
> > After pass 2: 6, 13, 19, 33, 11, 32, 35, 40.
> > After pass 3: 6, 13, 19, 11, 32, 33, 35, 40.
> > The list is 6, 13, 19, 11, 32, 33, 35, 40.
> > **Answer: $\texttt{6,\ 13,\ 19,\ 11,\ 32,\ 33,\ 35,\ 40}$**
>
>
> ### Question 13-22
> How many swaps does a bubble sort make in total to put `[36, 19, 38, 4, 22, 5]` in ascending order? [3]
>
> > [!mine]- Worked answer
> > Each swap of neighbours fixes exactly one pair that is in the wrong order, so count those pairs.
> > Smaller items to the right of each item: 36 has 4, 19 has 2, 38 has 3, 4 has 0, 22 has 1, 5 has 0.
> > The total is 10 swaps.
> > **Answer: $10$**
>
>
> ### Question 13-23
> An insertion sort puts `[13, 42, 53, 40, 30, 11]` in ascending order. It starts by treating the first item as sorted, and then inserts the second item, the third item, and so on. Write the whole list just after item number 5 has been inserted. [3]
>
> > [!mine]- Worked answer
> > After inserting 42: 13, 42, 53, 40, 30, 11.
> > After inserting 53: 13, 42, 53, 40, 30, 11.
> > After inserting 40: 13, 40, 42, 53, 30, 11.
> > After inserting 30: 13, 30, 40, 42, 53, 11.
> > The list is 13, 30, 40, 42, 53, 11.
> > **Answer: $\texttt{13,\ 30,\ 40,\ 42,\ 53,\ 11}$**
>
>
> ### Question 13-24
> Merge sort merges the sorted lists `[39, 49, 74]` and `[4, 13, 15, 19]` by comparing the front items. When one list is empty, the rest of the other is copied without comparing. How many comparisons are made? [3]
>
> > [!mine]- Worked answer
> > Compare 39 and 4: take 4.
> > Compare 39 and 13: take 13.
> > Compare 39 and 15: take 15.
> > Compare 39 and 19: take 19.
> > One list is now empty, so 4 comparisons were made.
> > **Answer: $4$**
>
>
> ### Question 13-25
> A quick sort uses the first item of `[50, 17, 42, 24, 16, 59, 12, 83, 77]` as the pivot. The items smaller than the pivot are placed before it and the larger items after it, and each part keeps its original order. Write the list after this one partition step. [3]
>
> > [!mine]- Worked answer
> > The pivot is 50.
> > Smaller items: 17, 42, 24, 16, 12.
> > Larger items: 59, 83, 77.
> > The list is 17, 42, 24, 16, 12, 50, 59, 83, 77.
> > **Answer: $\texttt{17,\ 42,\ 24,\ 16,\ 12,\ 50,\ 59,\ 83,\ 77}$**
>
>
> ### Question 13-26
> An algorithm has time complexity $O(n^3)$ and takes 6 ms for 2000 items. Assume that the time is exactly proportional to the function in the Big-O. How many milliseconds does it take for 20000 items? [2]
>
> > [!mine]- Worked answer
> > The input is 10 times as large.
> > The time is multiplied by $k^3$ with $k = 10$, which is 1000.
> > The time is 6 × 1000 = 6000 ms.
> > **Answer: $6{,}000$**
>
>
> ### Question 13-27
> What does this program print?
> ```python
> count = 0
> for i in range(12):
>     for j in range(i):
>         count += 1
> print(count)
> ```
>  [2]
>
> > [!mine]- Worked answer
> > The inner loop runs 0, 1, 2, ..., 11 times.
> > The total is 12 × 11 ÷ 2.
> > It prints 66.
> > **Answer: $66$**
>
>
> ### Question 13-28
> A binary search looks for 28 in `[2, 5, 7, 20, 24, 26, 28, 31, 37, 39, 83]`, using `mid = (lo + hi) // 2`. List the values it compares with 28, in order, separated by commas. [3]
>
> > [!mine]- Worked answer
> > lo = 0, hi = 10, mid = 5: compare with 26.
> > lo = 6, hi = 10, mid = 8: compare with 37.
> > lo = 6, hi = 7, mid = 6: compare with 28.
> > The values are 26, 37, 28.
> > **Answer: $\texttt{26,\ 37,\ 28}$**
>
>
> ### Question 13-29
> What is the greatest number of items that a binary search can compare with the target in a sorted list of 100,000 items? [2]
>
> > [!mine]- Worked answer
> > The worst case is $\lfloor \log_2 n \rfloor + 1$ comparisons.
> > $2^{16} = 65536$ and $2^{17} = 131072$, so $\lfloor \log_2 100000 \rfloor = 16$.
> > The greatest number is 16 + 1 = 17.
> > **Answer: $17$**
>
>
> ### Question 13-30
> A bubble sort puts `[58, 32, 3, 4, 57, 16]` in ascending order, working from left to right on each pass. Write the list after 3 complete passes. [3]
>
> > [!mine]- Worked answer
> > After pass 1: 32, 3, 4, 57, 16, 58.
> > After pass 2: 3, 4, 32, 16, 57, 58.
> > After pass 3: 3, 4, 16, 32, 57, 58.
> > The list is 3, 4, 16, 32, 57, 58.
> > **Answer: $\texttt{3,\ 4,\ 16,\ 32,\ 57,\ 58}$**
>
>
> ### Question 13-31
> How many swaps does a bubble sort make in total to put `[8, 24, 26, 2, 39, 28]` in ascending order? [3]
>
> > [!mine]- Worked answer
> > Each swap of neighbours fixes exactly one pair that is in the wrong order, so count those pairs.
> > Smaller items to the right of each item: 8 has 1, 24 has 1, 26 has 1, 2 has 0, 39 has 1, 28 has 0.
> > The total is 4 swaps.
> > **Answer: $4$**
>
>
> ### Question 13-32
> An insertion sort puts `[13, 9, 21, 51, 6, 44, 36, 64]` in ascending order. It starts by treating the first item as sorted, and then inserts the second item, the third item, and so on. Write the whole list just after item number 4 has been inserted. [3]
>
> > [!mine]- Worked answer
> > After inserting 9: 9, 13, 21, 51, 6, 44, 36, 64.
> > After inserting 21: 9, 13, 21, 51, 6, 44, 36, 64.
> > After inserting 51: 9, 13, 21, 51, 6, 44, 36, 64.
> > The list is 9, 13, 21, 51, 6, 44, 36, 64.
> > **Answer: $\texttt{9,\ 13,\ 21,\ 51,\ 6,\ 44,\ 36,\ 64}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
