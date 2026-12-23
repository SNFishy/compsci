---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 13
page: "flashcards"
tags: ["oc/ch13", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 13"]]})
```

> [!tabs]
> [[13 Source Notes|Source]] [[13 Simple Notes|Simple]] [[13 Derivations|Proofs]] **Flashcards** [[13 Practice Questions|Questions]] [[13 Exam Paper|Paper]] [[13 Definitions|Defs]] [[13 Equations|Eqns]] [[12 Flashcards|◀ 12]] [[14 Flashcards|14 ▶]]

# 13 · Flashcards

> [!lede]
> 84 flashcards for chapter 13. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch13/definitions
Define: Linear search::A search that checks each item in turn from the start until the target is found or the list ends.
Define: Binary search::A search on a sorted list that compares the target with the middle item and discards the half that cannot contain it.
Define: Bubble sort::A sort that makes repeated passes, swapping neighbouring items that are in the wrong order.
Define: Insertion sort::A sort that takes each item in turn and inserts it into its correct place in the sorted section before it.
Define: Merge sort::A divide and conquer sort that splits a list into halves, sorts them and merges the sorted halves.
Define: Quick sort::A divide and conquer sort that partitions the items around a pivot and then sorts each part.
Define: Pivot::The item in a quick sort that all the other items in the section are compared with.
Define: Big-O notation::A way to describe an upper limit on how the time or memory of an algorithm grows with input size.
Define: Time complexity::How the number of steps an algorithm takes grows with the size of its input.
Define: Space complexity::How the amount of memory an algorithm needs grows with the size of its input.
Define: Stable sort::A sort that keeps items with equal keys in their original order.
Define: In-place sort::A sort that rearranges the data within the original list, using very little extra memory.
Define: Tractable problem::A problem that can be solved by an algorithm that runs in polynomial time or better.
Define: Heuristic::A rule of thumb that gives a good enough answer in reasonable time but may not give the best answer.

## Name the term
#flashcards/oc/ch13/terms
Which term means: A search that checks each item in turn from the start until the target is found or the list ends.::Linear search
Which term means: A search on a sorted list that compares the target with the middle item and discards the half that cannot contain it.::Binary search
Which term means: A sort that makes repeated passes, swapping neighbouring items that are in the wrong order.::Bubble sort
Which term means: A sort that takes each item in turn and inserts it into its correct place in the sorted section before it.::Insertion sort
Which term means: A divide and conquer sort that splits a list into halves, sorts them and merges the sorted halves.::Merge sort
Which term means: A divide and conquer sort that partitions the items around a pivot and then sorts each part.::Quick sort
Which term means: The item in a quick sort that all the other items in the section are compared with.::Pivot
Which term means: A way to describe an upper limit on how the time or memory of an algorithm grows with input size.::Big-O notation
Which term means: How the number of steps an algorithm takes grows with the size of its input.::Time complexity
Which term means: How the amount of memory an algorithm needs grows with the size of its input.::Space complexity
Which term means: A sort that keeps items with equal keys in their original order.::Stable sort
Which term means: A sort that rearranges the data within the original list, using very little extra memory.::In-place sort
Which term means: A problem that can be solved by an algorithm that runs in polynomial time or better.::Tractable problem
Which term means: A rule of thumb that gives a good enough answer in reasonable time but may not give the best answer.::Heuristic

## Equations
#flashcards/oc/ch13/equations
State the formula for: Linear search, average comparisons::$\text{average} = \frac{n + 1}{2}$
In $\text{average} = \frac{n + 1}{2}$, what does each symbol mean?::$n$ = number of items in the list
When do you use: Linear search, average comparisons?::Use when the target is in the list and equally likely to be at any position.
State the formula for: Binary search, worst case::$C_{\max} = \lfloor \log_2 n \rfloor + 1$
In $C_{\max} = \lfloor \log_2 n \rfloor + 1$, what does each symbol mean?::$C_{\max}$ = the largest number of items compared with the target, $n$ = number of items in the sorted list
When do you use: Binary search, worst case?::Use for the greatest number of middle items a binary search can look at.
State the formula for: Bubble and insertion sort, worst case::$\sum_{i=1}^{n-1} i = \frac{n(n-1)}{2}$
In $\sum_{i=1}^{n-1} i = \frac{n(n-1)}{2}$, what does each symbol mean?::$n$ = number of items, $i$ = comparisons made in one pass
When do you use: Bubble and insertion sort, worst case?::Use for a list in reverse order, which gives the most comparisons.
State the formula for: Merge sort::$T(n) \approx n \log_2 n$
In $T(n) \approx n \log_2 n$, what does each symbol mean?::$T(n)$ = number of items merged over all levels, $n$ = number of items
When do you use: Merge sort?::Use when you need an estimate of the work in a merge sort.

## Key facts
#flashcards/oc/ch13/facts
What must be true of a list before a binary search?::It must be sorted, and it must allow direct access by position.
What is the worst case of a linear search on n items?::n comparisons, when the target is last or missing.
What is the time complexity of binary search?::$O(\log n)$
Which sort has $O(n \log n)$ time even in the worst case, merge or quick?::Merge sort.
What input gives a first-item pivot quick sort its worst case?::A list that is already sorted (or in reverse order).
What does the swapped flag do in a bubble sort?::It stops the sort early if a pass makes no swaps.
What is the main drawback of merge sort?::It needs $O(n)$ extra memory for merging.
How do you simplify $5n^2 + 20n + 7$ to Big-O?::$O(n^2)$: keep the fastest growing term and drop the constant.
What is a tractable problem?::One that can be solved in polynomial time or better.
What does it mean for a sort to be stable?::Items with equal keys stay in their original order.

## Explain why
#flashcards/oc/ch13/why
Why must a list be sorted for binary search to work?::Comparing the target with the middle item only tells you which half to keep if everything before the middle is smaller and everything after is larger. In an unsorted list the target could be in the discarded half.
Why is binary search $O(\log n)$?::Each comparison halves the number of items left. The number of times n can be halved before reaching 1 is about log base 2 of n.
Why can a quick sort take $O(n^2)$ time?::If the pivot is always the smallest or largest item, each partition removes only one item. There are then n levels, each with up to n comparisons.
Why might you choose an insertion sort for a nearly sorted list?::Each item is already close to its place, so very few shifts are needed. The cost is close to n steps, and no extra memory is needed.
Why do we ignore constants in Big-O notation?::Constants depend on the computer and the language, not on the method. For large inputs the growth rate matters far more than a constant multiplier.

## True or false
#flashcards/oc/ch13/truefalse
True or false: Binary search works on any list as long as the items can be compared.::False. The list must also be sorted.
True or false: Linear search on a list of n items makes at most n comparisons with the target.::True. The worst case is a target that is last or missing.
True or false: Merge sort uses less extra memory than bubble sort.::False. Merge sort needs $O(n)$ extra memory, bubble sort only $O(1)$.
True or false: Quick sort has an average time complexity of $O(n \log n)$.::True. Pivots usually split the data into reasonable parts.
True or false: An $O(n^2)$ algorithm is always slower than an $O(n)$ algorithm for every input size.::False. For small n, a large constant in the linear algorithm can make it slower.
True or false: A bubble sort with a swap flag takes $O(n)$ time on a list that is already sorted.::True. The first pass makes no swaps, so it stops.
True or false: $O(n!)$ grows faster than $O(2^n)$.::True. From n = 4 onwards n! is larger, and the gap keeps growing.
True or false: A heuristic always finds the best solution.::False. It finds a good enough solution in reasonable time, with no promise that it is the best.

## Quick questions
#flashcards/oc/ch13/mcq
A sorted list has 1000 items. What is the greatest number of items a binary search compares with the target?::10 ($\lfloor \log_2 1000 \rfloor + 1 = 9 + 1 = 10$.)
Which sort is the best choice when memory is very limited and the list is nearly sorted?::Insertion sort (Insertion sort is in place and close to linear on nearly sorted data.)
After one full pass of a bubble sort (ascending, left to right), what is certain?::The largest item is at the end (The largest item is carried along by every swap until it reaches the end.)
What is the time complexity of code that has a loop of n steps followed by a separate loop of n steps?::$O(n)$ (The counts add to $2n$, and the constant is dropped.)
Which list gives the worst case for a quick sort that always uses the first item as its pivot?::1, 2, 3, 4, 5, 6, 7 (In sorted data the first item is always the smallest, so each partition removes only one item.)
An algorithm takes 4 times as long when n doubles. Which class fits best?::$O(n^2)$ ($(2n)^2 = 4n^2$.)
Which statement about merge sort is true?::It takes $O(n \log n)$ time in the best, average and worst case (The splitting and merging pattern is the same for any input order.)
Which is an example of an $O(1)$ operation?::Reading the item at a given index of an array (The address of an array item is calculated directly, whatever the array size.)

## Cause and effect
#flashcards/oc/ch13/cause
What does this lead to: The list is not sorted?::A binary search may miss an item that is present
What does this lead to: A pass of bubble sort makes no swaps?::The list is sorted and the sort can stop
What does this lead to: The pivot is always the smallest item?::Quick sort takes $O(n^2)$ time
What does this lead to: The number of items doubles in a binary search?::Only one more comparison is needed at most
What does this lead to: Merging takes the left item when two items are equal?::The merge sort is stable
What does this lead to: A problem has only exponential solutions?::Heuristics are used for large inputs

## Common mistakes
#flashcards/oc/ch13/mistakes
What is wrong with: "Binary search is always better than linear search."::Binary search needs sorted data with direct access. For one search of an unsorted list, linear search is better.
What is wrong with: "Merge sort takes $O(\log n)$ time because the list is halved."::There are about $\log_2 n$ levels, but each level merges all n items, so the time is $O(n \log n)$.
What is wrong with: "A Big-O of $O(3n)$ is slower than $O(n)$."::Constants are dropped, so both are $O(n)$.
What is wrong with: "Quick sort is always faster than merge sort."::Quick sort has an $O(n^2)$ worst case, while merge sort never takes more than $O(n \log n)$.
What is wrong with: "In a binary search, set `lo = mid` when the target is larger."::Use `lo = mid + 1`. The middle item has been checked, and keeping it can cause an endless loop.

## Sequences
#flashcards/oc/ch13/order
Put in order: Merge sort::If the list has one item or none, return it → Split the list into two halves → Sort the left half and the right half recursively → Compare the front items of the two halves and move the smaller to the new list → When one half is empty, copy the rest of the other half → Return the merged list
Put in order: One pass of an insertion sort step::Take the next unsorted item and store it in a temporary variable → Compare it with the last item of the sorted section → Shift larger items one place to the right → Stop when an item that is not larger is found, or the start is reached → Put the stored item in the gap

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
