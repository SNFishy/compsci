---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 13
page: "paper"
paper: "CH13"
marks: 61
type: "paper"
markscheme: "13 Mark Scheme"
chapters: [13]
tags: ["oc/paper", "oc/ch13"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 13"]]})
```

> [!tabs]
> [[13 Source Notes|Source]] [[13 Simple Notes|Simple]] [[13 Derivations|Proofs]] [[13 Flashcards|Flashcards]] [[13 Practice Questions|Questions]] **Paper** [[13 Mark Scheme|Mark scheme]] [[13 Definitions|Defs]] [[13 Equations|Eqns]] [[12 Exam Paper|◀ 12]] [[14 Exam Paper|14 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/13 Searching, sorting and Big-O/13 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH13 · Chapter paper
> **Chapter 13: Searching, sorting and Big-O**
> Time allowed: **1 hour** · Total: **61 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[13 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/13 Searching, sorting and Big-O/13 Exam Paper.md", "code": "CH13", "mins": 60, "qs": [[1, 12], [2, 11], [3, 10], [4, 11], [5, 11], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH13", "paper": "01 Chapters/13 Searching, sorting and Big-O/13 Exam Paper.md", "marks": 61, "mins": 60, "chapter": 13})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH13", "where": "paper", "marks": 61, "ms": "01 Chapters/13 Searching, sorting and Big-O/13 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/13 Searching, sorting and Big-O/13 Exam Paper.md", "ms": "01 Chapters/13 Searching, sorting and Big-O/13 Mark Scheme.md", "code": "CH13", "marks": 61})
```

<span class="xq">1</span> This question is about **Big-O**.

<span class="xp">(a)</span> An algorithm has time complexity $O(n^2)$ and takes 30 ms for 1000 items. Assume that the time is exactly proportional to the function in the Big-O. How many milliseconds does it take for 4000 items? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Merge sort merges the sorted lists `[30, 52, 76]` and `[39, 43, 47, 62]` by comparing the front items. When one list is empty, the rest of the other is copied without comparing. How many comparisons are made? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> What does this program print?
```python
count = 0
for i in range(7):
    for j in range(3):
        count += 1
    count += 1
print(count)
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> What is the greatest number of items that a binary search can compare with the target in a sorted list of 31,368 items? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A binary search looks for 86 in `[8, 15, 23, 27, 28, 29, 41, 46, 51, 52, 66, 72, 86, 87, 92]`, using `mid = (lo + hi) // 2`. List the values it compares with 86, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **binary search**.

<span class="xp">(a)</span> What is the greatest number of items that a binary search can compare with the target in a sorted list of 18,616 items? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An insertion sort puts `[34, 27, 52, 21, 68, 16, 11, 12]` in ascending order. It starts by treating the first item as sorted, and then inserts the second item, the third item, and so on. Write the whole list just after item number 3 has been inserted. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Merge sort merges the sorted lists `[24, 31, 37]` and `[36, 46, 66]` by comparing the front items. When one list is empty, the rest of the other is copied without comparing. How many comparisons are made? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> How many swaps does a bubble sort make in total to put `[19, 1, 32, 30, 39]` in ascending order? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **Big-O**.

<span class="xp">(a)</span> An algorithm has time complexity $O(n^2)$ and takes 18 ms for 500 items. Assume that the time is exactly proportional to the function in the Big-O. How many milliseconds does it take for 1000 items? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Merge sort merges the sorted lists `[6, 28, 58]` and `[26, 54, 61, 66]` by comparing the front items. When one list is empty, the rest of the other is copied without comparing. How many comparisons are made? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> What is the greatest number of items that a binary search can compare with the target in a sorted list of 58,482 items? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A binary search looks for 76 in `[5, 16, 18, 23, 32, 46, 53, 62, 76, 78, 79, 82, 91]`, using `mid = (lo + hi) // 2`. List the values it compares with 76, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **Big-O**.

<span class="xp">(a)</span> What does this program print?
```python
count = 0
n = 488
while n > 1:
    n = n // 2
    count += 1
print(count)
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> What is the greatest number of items that a binary search can compare with the target in a sorted list of 913 items? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A binary search looks for 86 in `[7, 8, 10, 11, 20, 23, 30, 44, 52, 53, 77, 84, 86, 88, 93]`, using `mid = (lo + hi) // 2`. List the values it compares with 86, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> An algorithm has time complexity $O(n^2)$ and takes 3 ms for 4000 items. Assume that the time is exactly proportional to the function in the Big-O. How many milliseconds does it take for 12000 items? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> An algorithm has time complexity $O(n^2)$ and takes 21 ms for 4000 items. Assume that the time is exactly proportional to the function in the Big-O. How many milliseconds does it take for 20000 items? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **bubble sort**.

<span class="xp">(a)</span> How many swaps does a bubble sort make in total to put `[22, 24, 20, 38, 7]` in ascending order? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A binary search looks for 32 in `[7, 17, 18, 32, 50, 53, 75, 78, 83, 93, 98]`, using `mid = (lo + hi) // 2`. List the values it compares with 32, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An insertion sort puts `[11, 4, 62, 5, 52, 44]` in ascending order. It starts by treating the first item as sorted, and then inserts the second item, the third item, and so on. Write the whole list just after item number 4 has been inserted. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> What does this program print?
```python
count = 0
for i in range(10):
    for j in range(i):
        count += 1
print(count)
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company stores 2 million customer records in an unsorted array and searches it thousands of times a day by customer number. Discuss whether it should sort the array and use a binary search. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
