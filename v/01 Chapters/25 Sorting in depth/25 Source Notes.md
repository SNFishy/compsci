---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 25
page: "source"
tags: ["oc/ch25", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 25"]]})
```

> [!tabs]
> **Source** [[25 Simple Notes|Simple]] [[25 Derivations|Proofs]] [[25 Flashcards|Flashcards]] [[25 Practice Questions|Questions]] [[25 Exam Paper|Paper]] [[25 Definitions|Defs]] [[25 Equations|Eqns]] [[24 Source Notes|◀ 24]] [[26 Source Notes|26 ▶]]

# 25 · Sorting in depth

> [!lede]
> The full notes for chapter 25, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 25 · Source Notes
> Written for this site from read alongside *Algorithms* (Erickson) and *Open Data Structures* (Morin), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 25, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 25})
```

## Contents
[[#25.1 Merge sort|25.1]] · [[#25.2 Quicksort|25.2]] · [[#25.3 Heap sort|25.3]] · [[#25.4 The comparison lower bound|25.4]] · [[#25.5 Counting sort and radix sort|25.5]] · [[#25.6 Stability and choosing a sort|25.6]]

## 25.1 Merge sort

> [!sec]- Read 25.1
> **Merge sort** splits the list in half, sorts each half recursively and then merges the two sorted halves. The **merge step** repeatedly takes the smaller of the two front items, so it needs at most $n-1$ comparisons to join lists with $n$ items in total.
>
> ```python
> def merge(a, b):
>     out, i, j = [], 0, 0
>     while i < len(a) and j < len(b):
>         if a[i] <= b[j]:          # <= keeps equal items in order
>             out.append(a[i]); i += 1
>         else:
>             out.append(b[j]); j += 1
>     return out + a[i:] + b[j:]
>
> def merge_sort(a):
>     if len(a) <= 1: return a
>     m = len(a) // 2
>     return merge(merge_sort(a[:m]), merge_sort(a[m:]))
>
> print(merge([2, 5, 9], [3, 4, 10]))       # [2, 3, 4, 5, 9, 10]
> print(merge_sort([5, 2, 9, 1, 5, 6]))     # [1, 2, 5, 5, 6, 9]
> ```
>
> Correctness follows by strong induction on the length. The base case has at most one item. If both halves are sorted, the smallest item not yet output is always at the front of one of them, so the merged output is in order.
>
> The running time satisfies $T(n)=2T(n/2)+\Theta(n)$, so $T(n)=\Theta(n\log n)$ in the best, average and worst cases. The recursion has about $\log_2 n$ levels and each level merges $n$ items. The price is $\Theta(n)$ extra space for the output list. Merge sort reads its data in sequence, so its idea also works for files too large for main memory. Such a method is called an **external sort**.


## 25.2 Quicksort

> [!sec]- Read 25.2
> **Quicksort** does its work before the recursion. The **partition step** picks a pivot and rearranges the list so that smaller items are to the left of the pivot and larger items are to the right. The pivot is then in its final place, and each side is sorted recursively. Unlike merge sort it needs no second list.
>
> In the Lomuto method the last item is the pivot, and `i` marks the end of the region of items known to be at most the pivot.
>
> ```python
> def partition(a, lo, hi):
>     p, i = a[hi], lo
>     for j in range(lo, hi):
>         if a[j] <= p:
>             a[i], a[j] = a[j], a[i]
>             i += 1
>     a[i], a[hi] = a[hi], a[i]
>     return i
>
> def quicksort(a, lo, hi):
>     if lo < hi:
>         k = partition(a, lo, hi)
>         quicksort(a, lo, k - 1)
>         quicksort(a, k + 1, hi)
>
> a = [7, 2, 8, 1, 5]
> print(partition(a, 0, 4), a)      # 2 [2, 1, 5, 7, 8]
> quicksort(a, 0, 4)
> print(a)                          # [1, 2, 5, 7, 8]
> ```
>
> The loop invariant is that `a[lo:i]` holds items $\le p$ and `a[i:j]` holds items $> p$. Each step keeps this true, and the last swap puts the pivot between the two regions.
>
> If each pivot splits the list evenly, the cost is $\Theta(n\log n)$. If the pivot is always the smallest or largest item, then $T(n)=T(n-1)+\Theta(n)$, which is $\Theta(n^2)$. With a last-item pivot this happens on a list that is already sorted. Choosing a **random pivot** makes the expected cost $O(n\log n)$ on every input, with about $1.39\,n\log_2 n$ comparisons, because no fixed input can be bad every time.
>
> > [!example] Expected number of comparisons
> > Take distinct items in sorted order $z_1<\dots<z_n$ and a random pivot.
> > Items $z_i$ and $z_j$ are compared only if one of them is the first pivot chosen from $z_i,\dots,z_j$.
> > That set has $j-i+1$ items, so the probability is $2/(j-i+1)$.
> > Adding over all pairs gives about $2n\ln n$, which is $1.39\,n\log_2 n$.


## 25.3 Heap sort

> [!sec]- Read 25.3
> **Heap sort** uses a max-heap, where every parent is at least as large as its children. First build the heap in $O(n)$ time. The largest item is now at index 0. Swap it with the last item of the heap, shrink the heap by one, and sift the new root down. Repeat until one item is left. The sorted part grows from the right-hand end of the same list.
>
> ```python
> def sift_down(h, i, n):
>     while 2 * i + 1 < n:
>         c = 2 * i + 1
>         if c + 1 < n and h[c + 1] > h[c]: c += 1
>         if h[i] >= h[c]: return
>         h[i], h[c] = h[c], h[i]
>         i = c
>
> def heap_sort(h):
>     n = len(h)
>     for i in range(n // 2 - 1, -1, -1): sift_down(h, i, n)
>     for end in range(n - 1, 0, -1):
>         h[0], h[end] = h[end], h[0]
>         sift_down(h, 0, end)
>
> a = [4, 10, 3, 5, 1]
> heap_sort(a)
> print(a)      # [1, 3, 4, 5, 10]
> ```
>
> The second loop does $n-1$ removals of $O(\log n)$ each, so heap sort is $O(n\log n)$ in the worst case. It is also an **in-place sort**, because it uses only $O(1)$ extra space. No other sort in this chapter has both of these properties.
>
> In practice it is often slower than quicksort. Sifting down jumps between distant indices, which gives poor **cache locality**, while partitioning scans neighbouring items. A common compromise is **introsort**: run quicksort, but switch to heap sort if the recursion becomes too deep. This keeps quicksort's typical speed and gives an $O(n\log n)$ worst case.


## 25.4 The comparison lower bound

> [!sec]- Read 25.4
> A **comparison sort** learns about its input only by comparing pairs of items. Merge sort, quicksort, heap sort and insertion sort are all of this kind. Could a cleverer one run in $O(n)$ time? No.
>
> Fix $n$ and draw all possible runs of the algorithm as a **decision tree**. Each internal node is a comparison with two outcomes, and each leaf is a final rearrangement of the input. For a correct sort, each of the $n!$ possible orders of distinct items must lead to a different leaf, so the tree has at least $n!$ leaves. A binary tree of height $h$ has at most $2^h$ leaves. Hence $2^h \ge n!$, and the worst-case number of comparisons is
>
> $$h \ge \lceil \log_2 (n!) \rceil.$$
>
> The larger half of the factors in $n!$ are each at least $n/2$, so $n! \ge (n/2)^{n/2}$ and $\log_2(n!) \ge \frac{n}{2}\log_2\frac{n}{2} = \Omega(n\log n)$. Merge sort and heap sort match this **lower bound**, so they are asymptotically optimal among comparison sorts.
>
> > [!example] Sorting 5 items
> > There are $5! = 120$ possible orders.
> > $2^6 = 64 < 120 \le 128 = 2^7$, so at least 7 comparisons are needed in the worst case.
> > A method that uses 7 does exist, so for $n=5$ the bound is exact.
>
> Read the claim with care. It is about the worst case, and only about comparisons. It does not forbid a fast run on lucky input: insertion sort uses only $n-1$ comparisons on sorted data. It also says nothing about algorithms that look inside the keys.


## 25.5 Counting sort and radix sort

> [!sec]- Read 25.5
> **Counting sort** sorts integer keys in the range $0$ to $k-1$ without comparing them. Count how many times each key occurs. Turn the counts into running totals, so that each key knows where its block of the output starts. Then copy the items across in their original order. The cost is $\Theta(n+k)$, which is linear when $k=O(n)$. If $k$ is much larger than $n$, the count table wastes time and space.
>
> **Radix sort** handles larger keys by sorting on one digit at a time, starting from the least significant digit. Each pass must be stable.
>
> ```python
> def counting_pass(a, digit, base):
>     start = [0] * (base + 1)
>     for x in a: start[digit(x) + 1] += 1
>     for d in range(base): start[d + 1] += start[d]
>     out = [None] * len(a)
>     for x in a:                       # left to right keeps it stable
>         out[start[digit(x)]] = x
>         start[digit(x)] += 1
>     return out
>
> a = [329, 457, 657, 839, 436, 720, 355]
> for p in (1, 10, 100):
>     a = counting_pass(a, lambda x: x // p % 10, 10)
>     print(a)
> # [720, 355, 436, 457, 657, 329, 839]
> # [720, 329, 436, 839, 355, 457, 657]
> # [329, 355, 436, 457, 657, 720, 839]
> ```
>
> After pass $i$ the list is sorted by its last $i$ digits. For the next pass, items with different new digits are placed by that digit, and items with equal new digits stay in the order of their lower digits, because the pass is stable. So the invariant holds by induction.
>
> With $d$ digits in base $b$ the cost is $\Theta(d(n+b))$. For 32-bit keys, base $2^8$ needs 4 passes. This does not contradict the lower bound, because radix sort reads digits instead of only comparing keys.


## 25.6 Stability and choosing a sort

> [!sec]- Read 25.6
> A **stable sort** keeps items with equal keys in their original relative order. This matters when records have several fields: sort by name, then use a stable sort on year, and within each year the names are still in order.
>
> | Sort | Worst time | Extra space | Stable |
> |---|---|---|---|
> | Insertion | $O(n^2)$ | $O(1)$ | yes |
> | Merge | $O(n\log n)$ | $O(n)$ | yes |
> | Quick | $O(n^2)$ | $O(\log n)$ stack | no |
> | Heap | $O(n\log n)$ | $O(1)$ | no |
> | Counting | $O(n+k)$ | $O(n+k)$ | yes |
> | Radix | $O(d(n+b))$ | $O(n+b)$ | yes |
>
> The quicksort stack stays at $O(\log n)$ only if the code always recurses into the smaller side and loops on the larger one. Any sort can be made stable by adding the original index to the key, but that costs $O(n)$ extra space.
>
> Python's `sorted` and `list.sort` are stable, run in $O(n\log n)$ time in the worst case, and are **adaptive**: they find runs that are already in order and merge them, so nearly sorted data takes close to linear time.
>
> ```python
> staff = [("Mo", 3), ("Ana", 1), ("Lee", 3), ("Bea", 1)]
> print(sorted(staff, key=lambda p: p[1]))
> # [('Ana', 1), ('Bea', 1), ('Mo', 3), ('Lee', 3)]
> ```
>
> For small lists, insertion sort beats the faster-growing methods because its loop is so simple. Real merge sorts and quicksorts therefore often switch to it for short sublists.

## Key Terms

[[25 Definitions#Merge sort|merge sort]], [[25 Definitions#Quicksort|quicksort]], [[25 Definitions#Pivot|pivot]], [[25 Definitions#Partition|partition]], [[25 Definitions#Heap sort|heap sort]], [[25 Definitions#Comparison sort|comparison sort]], [[25 Definitions#Decision tree|decision tree]], [[25 Definitions#Stable sort|stable sort]], [[25 Definitions#In-place sort|in-place sort]], [[25 Definitions#Counting sort|counting sort]], [[25 Definitions#Radix sort|radix sort]], [[25 Definitions#Adaptive sort|adaptive sort]]

## Summary

Comparison sorts cannot beat n log n in the worst case, but integer keys can be sorted in linear time by using their digits.

---
Worked problems are in [[25 Practice Questions]] and the chapter paper is [[25 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 25})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 25, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
