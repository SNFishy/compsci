---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 25
page: "paper"
paper: "CH25"
marks: 61
type: "paper"
markscheme: "25 Mark Scheme"
chapters: [25]
tags: ["oc/paper", "oc/ch25"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 25"]]})
```

> [!tabs]
> [[25 Source Notes|Source]] [[25 Simple Notes|Simple]] [[25 Derivations|Proofs]] [[25 Flashcards|Flashcards]] [[25 Practice Questions|Questions]] **Paper** [[25 Mark Scheme|Mark scheme]] [[25 Definitions|Defs]] [[25 Equations|Eqns]] [[24 Exam Paper|◀ 24]] [[26 Exam Paper|26 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/25 Sorting in depth/25 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH25 · Chapter paper
> **Chapter 25: Sorting in depth**
> Time allowed: **1 hour** · Total: **61 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[25 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/25 Sorting in depth/25 Exam Paper.md", "code": "CH25", "mins": 60, "qs": [[1, 10], [2, 10], [3, 12], [4, 12], [5, 12], [6, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH25", "paper": "01 Chapters/25 Sorting in depth/25 Exam Paper.md", "marks": 61, "mins": 60, "chapter": 25})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH25", "where": "paper", "marks": 61, "ms": "01 Chapters/25 Sorting in depth/25 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/25 Sorting in depth/25 Exam Paper.md", "ms": "01 Chapters/25 Sorting in depth/25 Mark Scheme.md", "code": "CH25", "marks": 61})
```

<span class="xq">1</span> This question is about **radix sort**.

<span class="xp">(a)</span> Radix sort is used on 5000 keys of 48 bits each, with 12 bits as one digit. Each pass takes n + b steps, where b is the number of different digit values. How many steps are needed in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Heap sort has built the max-heap `[55, 51, 25, 33, 38, 16, 14]` (root at index 0). It now swaps the root with the last item, reduces the heap size by 1 and sifts the new root down, always swapping with the larger child. Give the whole list after this step, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
def partition(a):
    p, i = a[-1], 0
    for j in range(len(a) - 1):
        if a[j] <= p:
            a[i], a[j] = a[j], a[i]
            i += 1
    a[i], a[-1] = a[-1], a[i]
```
Give the list `a = [19, 28, 14, 4, 54, 13, 24]` after `partition(a)`, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **radix sort**.

<span class="xp">(a)</span> Least-significant-digit radix sort in base 10 is used on `[647, 213, 147, 971, 601, 912, 100]`. Give the list after the first pass, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Heap sort has built the max-heap `[58, 14, 44, 3, 12, 6, 22]` (root at index 0). It now swaps the root with the last item, reduces the heap size by 1 and sifts the new root down, always swapping with the larger child. Give the whole list after this step, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
def partition(a):
    p, i = a[-1], 0
    for j in range(len(a) - 1):
        if a[j] <= p:
            a[i], a[j] = a[j], a[i]
            i += 1
    a[i], a[-1] = a[-1], a[i]
```
Give the list `a = [39, 50, 53, 20, 46, 48]` after `partition(a)`, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **lower bound**.

<span class="xp">(a)</span> A comparison-based algorithm merges two sorted lists of 5 and 7 items, all distinct. Use a decision tree to find the smallest whole number of comparisons that the worst case can have according to this argument. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Counting sort is used on `[1, 2, 2, 4, 4, 0, 1, 4, 0, 4, 0, 3]`, whose keys are from 0 to 4. For each key from 0 to 4, give the index in the sorted output where its block starts (indices begin at 0). If a key does not occur, give the total number of smaller keys. Separate the values with commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Heap sort has built the max-heap `[58, 11, 33, 2, 3, 26, 19]` (root at index 0). It now swaps the root with the last item, reduces the heap size by 1 and sifts the new root down, always swapping with the larger child. Give the whole list after this step, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A comparison-based algorithm merges two sorted lists of 3 and 7 items, all distinct. Use a decision tree to find the smallest whole number of comparisons that the worst case can have according to this argument. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **heap sort**.

<span class="xp">(a)</span> Heap sort has built the max-heap `[59, 35, 26, 20, 30, 8, 24]` (root at index 0). It now swaps the root with the last item, reduces the heap size by 1 and sifts the new root down, always swapping with the larger child. Give the whole list after this step, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Quicksort with the last item as pivot sorts a list of 254 distinct items that is already in increasing order. Each partition of k items makes k - 1 comparisons. How many comparisons are made in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A comparison-based algorithm merges two sorted lists of 4 and 5 items, all distinct. Use a decision tree to find the smallest whole number of comparisons that the worst case can have according to this argument. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Quicksort with the last item as pivot sorts a list of 78 distinct items that is already in increasing order. Each partition of k items makes k - 1 comparisons. How many comparisons are made in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **radix sort**.

<span class="xp">(a)</span> Radix sort is used on 5000 keys of 48 bits each, with 12 bits as one digit. Each pass takes n + b steps, where b is the number of different digit values. How many steps are needed in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Quicksort with the last item as pivot sorts a list of 255 distinct items that is already in increasing order. Each partition of k items makes k - 1 comparisons. How many comparisons are made in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Counting sort is used on `[0, 2, 0, 4, 0, 3, 2, 5, 0, 0, 5, 5, 5]`, whose keys are from 0 to 5. For each key from 0 to 5, give the index in the sorted output where its block starts (indices begin at 0). If a key does not occur, give the total number of smaller keys. Separate the values with commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> The sorted lists `[2, 36, 48]` and `[9, 18, 20, 31, 33, 44]` are merged by repeatedly comparing the two front items and moving the smaller one to the output. When one list is empty, the rest of the other is copied without comparisons. How many comparisons are made? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company must sort 50 million customer records by a 9-digit customer number. Discuss the suitability of quicksort, merge sort and radix sort. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
