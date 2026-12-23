---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 25
page: "flashcards"
tags: ["oc/ch25", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 25"]]})
```

> [!tabs]
> [[25 Source Notes|Source]] [[25 Simple Notes|Simple]] [[25 Derivations|Proofs]] **Flashcards** [[25 Practice Questions|Questions]] [[25 Exam Paper|Paper]] [[25 Definitions|Defs]] [[25 Equations|Eqns]] [[24 Flashcards|◀ 24]] [[26 Flashcards|26 ▶]]

# 25 · Flashcards

> [!lede]
> 80 flashcards for chapter 25. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch25/definitions
Define: Merge sort::A sort that recursively sorts two halves of a list and then merges them in linear time.
Define: Quicksort::A sort that partitions a list around a pivot and then recursively sorts the items on each side.
Define: Pivot::The item that quicksort uses to divide the other items into smaller and larger groups.
Define: Partition::The step of quicksort that rearranges a list so the pivot is in its final position with smaller items before it and larger items after it.
Define: Heap sort::A sort that builds a max-heap and repeatedly swaps the largest item to the end of the list.
Define: Comparison sort::A sort that gets information about its keys only by comparing pairs of them.
Define: Decision tree::A binary tree whose internal nodes are comparisons and whose leaves are the possible results of an algorithm.
Define: Stable sort::A sort that keeps items with equal keys in their original relative order.
Define: In-place sort::A sort that uses only a small amount of extra memory besides the list itself.
Define: Counting sort::A sort for small integer keys that counts how often each key occurs and uses running totals to place items.
Define: Radix sort::A sort that applies a stable sort to each digit of the keys, from least to most significant.
Define: Adaptive sort::A sort that runs faster when the input is already partly in order.

## Name the term
#flashcards/oc/ch25/terms
Which term means: A sort that recursively sorts two halves of a list and then merges them in linear time.::Merge sort
Which term means: A sort that partitions a list around a pivot and then recursively sorts the items on each side.::Quicksort
Which term means: The item that quicksort uses to divide the other items into smaller and larger groups.::Pivot
Which term means: The step of quicksort that rearranges a list so the pivot is in its final position with smaller items before it and larger items after it.::Partition
Which term means: A sort that builds a max-heap and repeatedly swaps the largest item to the end of the list.::Heap sort
Which term means: A sort that gets information about its keys only by comparing pairs of them.::Comparison sort
Which term means: A binary tree whose internal nodes are comparisons and whose leaves are the possible results of an algorithm.::Decision tree
Which term means: A sort that keeps items with equal keys in their original relative order.::Stable sort
Which term means: A sort that uses only a small amount of extra memory besides the list itself.::In-place sort
Which term means: A sort for small integer keys that counts how often each key occurs and uses running totals to place items.::Counting sort
Which term means: A sort that applies a stable sort to each digit of the keys, from least to most significant.::Radix sort
Which term means: A sort that runs faster when the input is already partly in order.::Adaptive sort

## Equations
#flashcards/oc/ch25/equations
State the formula for: Merge sort recurrence::$T(n)=2T\!\left(\frac{n}{2}\right)+\Theta(n)=\Theta(n\log n)$
In $T(n)=2T\!\left(\frac{n}{2}\right)+\Theta(n)=\Theta(n\log n)$, what does each symbol mean?::$T(n)$ = running time on $n$ items, $n$ = number of items
When do you use: Merge sort recurrence?::Use for merge sort in every case and for quicksort when every split is even.
State the formula for: Quicksort worst case::$T(n)=T(n-1)+\Theta(n)=\Theta(n^2)$
In $T(n)=T(n-1)+\Theta(n)=\Theta(n^2)$, what does each symbol mean?::$T(n)$ = running time on $n$ items
When do you use: Quicksort worst case?::Use when each pivot is the smallest or largest item of its sublist. The exact number of comparisons is $n(n-1)/2$.
State the formula for: Comparison lower bound::$h \ge \lceil \log_2(n!) \rceil = \Omega(n\log n)$
In $h \ge \lceil \log_2(n!) \rceil = \Omega(n\log n)$, what does each symbol mean?::$h$ = comparisons needed in the worst case, $n$ = number of distinct items
When do you use: Comparison lower bound?::Use for proving that no comparison sort can have a better worst case than $n\log n$.
State the formula for: Cost of radix sort::$T = \Theta\big(d\,(n+b)\big)$
In $T = \Theta\big(d\,(n+b)\big)$, what does each symbol mean?::$d$ = number of digits per key, $n$ = number of keys, $b$ = base of the digits
When do you use: Cost of radix sort?::Use when choosing a base: a larger base means fewer passes but a larger count table.

## Key facts
#flashcards/oc/ch25/facts
What is the running time of merge sort in the best, average and worst cases?::Theta(n log n) in all three.
What is the largest number of comparisons needed to merge two sorted lists with n items in total?::n - 1.
Which input is the worst for quicksort with a last-item pivot?::A list that is already sorted, or sorted in reverse.
What does a random pivot achieve?::The expected time is O(n log n) on every input.
Which sort is both O(n log n) in the worst case and in place?::Heap sort.
How many leaves must a decision tree for sorting n distinct items have?::At least n factorial.
What is the running time of counting sort for n keys from 0 to k - 1?::Theta(n + k).
Why must each pass of radix sort be stable?::So that items with equal current digits keep the order set by the lower digits.
Which digit does the usual radix sort start with?::The least significant digit.
Name two stable sorts.::Merge sort and insertion sort (counting sort is also stable).
What is introsort?::Quicksort that switches to heap sort when the recursion gets too deep.

## Explain why
#flashcards/oc/ch25/why
Why does merge sort use `<=` and not `<` when comparing the front items?::With equal keys it then takes the item from the left half first. Left items came first in the original list, so the sort is stable.
Why does radix sort not break the n log n lower bound?::The bound is for algorithms that only compare keys. Radix sort uses the digits of the keys as list indices, so the decision tree argument does not apply.
Why is quicksort often faster than heap sort in practice?::Partitioning scans neighbouring items, which uses the cache well. Heap sort jumps around the list and does more moves.
Why does a sorting decision tree need at least n! leaves?::Each of the n! input orders needs a different rearrangement, so two orders cannot share a leaf.
Why do fast library sorts use insertion sort for short sublists?::Insertion sort has very low overhead, so for a few items it beats methods with better growth rates.

## True or false
#flashcards/oc/ch25/truefalse
True or false: Merge sort runs in linear time on a list that is already sorted.::False. The basic version still splits and merges at every level, so it takes n log n steps.
True or false: Randomised quicksort can still take quadratic time.::True. It is possible but extremely unlikely for large n. The expected time is O(n log n).
True or false: Every comparison sort needs at least n log n comparisons on every input.::False. The bound is for the worst case. Insertion sort uses n - 1 comparisons on sorted input.
True or false: Python's built-in sorted function is stable.::True. The language documentation guarantees it.
True or false: Counting sort compares pairs of items.::False. It uses the keys as indices into a table of counts.
True or false: Radix sort gives wrong results if a pass is not stable.::True. An unstable pass can destroy the order that earlier passes made among equal digits.
True or false: The pivot is in its final position after partitioning.::True. Everything smaller is on its left and everything larger is on its right.

## Quick questions
#flashcards/oc/ch25/mcq
Which sort has a worst case of O(n log n) and uses O(1) extra space?::Heap sort (Merge sort needs O(n) space, quicksort can be quadratic and counting sort needs a table and an output list.)
What is the minimum worst-case number of comparisons that the decision tree argument gives for sorting 4 items?::5 (4! = 24 and 16 < 24 <= 32 = 2 to the power 5, so the bound is 5.)
A list of 1000 distinct items is already sorted. How many comparisons between items does quicksort make with a last-item pivot?::499500 (The splits have sizes 999, 998 and so on, so the total is 1000 x 999 / 2.)
Which list could be the result of one partition with pivot 6?::[3, 5, 1, 6, 9, 7] (Everything before 6 must be at most 6, and everything after it must be larger. In the last list smaller items come after 6.)
Counting sort is a poor choice for sorting::100 keys in the range 0 to a thousand million (The cost is n + k, and here k is far larger than n.)
After the first pass of least-significant-digit radix sort in base 10, what is true?::The keys are in order of their units digit (The first pass sorts only by the units digit.)
A list of records is sorted by surname. Which sort by year group will keep the surnames in order within each year?::Merge sort (Merge sort is stable. The usual heap sort and quicksort are not, whatever their running time.)
What is the extra memory used by merge sort on a list of n items?::Theta(n) (The merge writes to a second list. That space can be reused by each merge, so the total is linear.)

## Cause and effect
#flashcards/oc/ch25/cause
What does this lead to: The pivot is always the smallest item?::Quicksort takes quadratic time
What does this lead to: The pivot is chosen at random?::No fixed input is always bad, and the expected time is n log n
What does this lead to: A radix sort pass uses an unstable sort?::The order made by earlier passes is lost
What does this lead to: The key range is far larger than the number of items?::Counting sort wastes time and memory on empty counts
What does this lead to: The input is nearly sorted?::Adaptive sorts such as Python's finish in close to linear time
What does this lead to: Heap sort reads widely separated indices?::The cache is used poorly and each step is slower

## Common mistakes
#flashcards/oc/ch25/mistakes
What is wrong with: "No sorting algorithm can run faster than n log n."::No comparison sort can do so in the worst case. Counting and radix sort can take linear time on suitable integer keys.
What is wrong with: "Quicksort is always faster than merge sort because its name says so."::It is often faster in practice, but its worst case is quadratic.
What is wrong with: "Heap sort uses a min-heap to sort a list into increasing order in place."::It uses a max-heap, so that the largest item can be swapped to the end each time.
What is wrong with: "A stable sort is one that never crashes or changes speed."::Stable means that items with equal keys keep their original relative order.
What is wrong with: "Radix sort is linear for any keys."::The cost is d(n + b), so long keys with many digits make it slower.

## Sequences
#flashcards/oc/ch25/order
Put in order: Counting sort::Make a table of zeros with one entry for each possible key → Go through the list and count each key → Turn the counts into running totals that give the start position of each key → Go through the list again from left to right → Copy each item to its key's position and move that position on by one
Put in order: Lomuto partition::Take the last item as the pivot → Set the boundary to the start of the sublist → Scan the other items from left to right → Swap each item that is at most the pivot to the boundary and move the boundary on → Swap the pivot with the item at the boundary → Return the final index of the pivot

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
