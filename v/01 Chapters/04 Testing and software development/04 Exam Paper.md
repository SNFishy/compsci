---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 4
page: "paper"
paper: "CH04"
marks: 62
type: "paper"
markscheme: "04 Mark Scheme"
chapters: [4]
tags: ["oc/paper", "oc/ch04"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 4"]]})
```

> [!tabs]
> [[04 Source Notes|Source]] [[04 Simple Notes|Simple]] [[04 Derivations|Proofs]] [[04 Flashcards|Flashcards]] [[04 Practice Questions|Questions]] **Paper** [[04 Mark Scheme|Mark scheme]] [[04 Definitions|Defs]] [[04 Equations|Eqns]] [[03 Exam Paper|◀ 3]] [[05 Exam Paper|5 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/04 Testing and software development/04 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH04 · Chapter paper
> **Chapter 4: Testing and software development**
> Time allowed: **1 hour** · Total: **62 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[04 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/04 Testing and software development/04 Exam Paper.md", "code": "CH04", "mins": 60, "qs": [[1, 11], [2, 11], [3, 11], [4, 11], [5, 12], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH04", "paper": "01 Chapters/04 Testing and software development/04 Exam Paper.md", "marks": 62, "mins": 60, "chapter": 4})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH04", "where": "paper", "marks": 62, "ms": "01 Chapters/04 Testing and software development/04 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/04 Testing and software development/04 Exam Paper.md", "ms": "01 Chapters/04 Testing and software development/04 Mark Scheme.md", "code": "CH04", "marks": 62})
```

<span class="xq">1</span> This question is about **paths and branches**.

<span class="xp">(a)</span> A subroutine contains 4 independent IF...ELSE statements, one after another and none nested. How many different paths are there through it? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Trace this program.
```python
a = 40
b = 7
c = 0
while a >= b:
    a = a - b
    c = c + 1
    b = b + 1
print(a, b, c)
```

Give the three values output, in order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> This program should add all the whole numbers from 2 to 14 inclusive, but it has a logic error.
```python
total = 0
i = 2
while i < 14:
    total = total + i
    i = i + 1
print(total)
```

By how much is the output too small? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Trace this program.
```python
a = [13, 4, 17, 35, 34, 38]
m = 0
c = 0
for i in range(1, len(a)):
    if a[i] > a[i - 1]:
        m = m + a[i] - a[i - 1]
        c = c + 1
print(m, c)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **trace tables**.

<span class="xp">(a)</span> Trace this program.
```python
a = 38
b = 6
c = 0
while a >= b:
    a = a - b
    c = c + 1
    b = b + 1
print(a, b, c)
```

Give the three values output, in order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A subroutine asks 11 independent yes/no questions one after another. Testing one path takes 5 seconds. How many seconds would it take to test every path once? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> This program should add all the whole numbers from 4 to 8 inclusive, but it has a logic error.
```python
total = 0
i = 4
while i < 8:
    total = total + i
    i = i + 1
print(total)
```

By how much is the output too small? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Trace this program.
```python
a = [33, 14, 30, 35, 32, 18]
m = 0
c = 0
for i in range(1, len(a)):
    if a[i] > a[i - 1]:
        m = m + a[i] - a[i - 1]
        c = c + 1
print(m, c)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **paths and branches**.

<span class="xp">(a)</span> A subroutine asks 4 independent yes/no questions one after another. Testing one path takes 8 seconds. How many seconds would it take to test every path once? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Trace this program.
```python
a = [38, 9, 39, 24, 27, 10]
m = 0
c = 0
for x in a:
    if x < 12:
        m = m + x
        c = c + 1
print(m, c)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Trace this program.
```python
a = 13
b = 4
c = 0
while a >= b:
    a = a - b
    c = c + 1
    b = b + 1
print(a, b, c)
```

Give the three values output, in order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A program accepts a number of tickets as a whole number from 20 to 97 inclusive. List the four boundary test values (each limit, and the value just outside it) in ascending order, separated by commas. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **paths and branches**.

<span class="xp">(a)</span> A subroutine asks 9 independent yes/no questions one after another. Testing one path takes 6 seconds. How many seconds would it take to test every path once? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A program accepts a speed setting as a whole number from 23 to 70 inclusive. List the four boundary test values (each limit, and the value just outside it) in ascending order, separated by commas. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> This program should add all the whole numbers from 3 to 10 inclusive, but it has a logic error.
```python
total = 0
i = 3
while i < 10:
    total = total + i
    i = i + 1
print(total)
```

By how much is the output too small? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Trace this program.
```python
a = [1, 31, 2, 5, 10, 19]
m = 0
c = 0
for x in a:
    if x < 20:
        m = m + x
        c = c + 1
print(m, c)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> A program accepts a room number as a whole number from 13 to 70 inclusive. List the four boundary test values (each limit, and the value just outside it) in ascending order, separated by commas. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **finding faults**.

<span class="xp">(a)</span> This program should add all the whole numbers from 5 to 10 inclusive, but it has a logic error.
```python
total = 0
i = 5
while i < 10:
    total = total + i
    i = i + 1
print(total)
```

By how much is the output too small? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A subroutine contains 7 independent IF...ELSE statements, one after another and none nested. How many different paths are there through it? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A program accepts a percentage mark as a whole number from 15 to 30 inclusive. List the four boundary test values (each limit, and the value just outside it) in ascending order, separated by commas. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Trace this program.
```python
a = [35, 7, 29, 26, 10, 8]
m = 0
c = 0
for x in a:
    if x < 18:
        m = m + x
        c = c + 1
print(m, c)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> Trace this program.
```python
a = [8, 9, 27, 5, 29, 23]
m = 0
c = 0
for x in a:
    if x < 23:
        m = m + x
        c = c + 1
print(m, c)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A hospital needs new software to control a radiotherapy machine. Discuss which development methodology would be suitable and how the software should be tested. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
