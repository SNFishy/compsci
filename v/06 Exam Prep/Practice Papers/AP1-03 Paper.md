---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "AP1-03"
marks: 100
type: "paper"
markscheme: "AP1-03 Mark Scheme"
chapters: [1, 2, 3, 4, 12, 13, 14, 17]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP1-03"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP1-03 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] AP1-03 · A-level Computer Science practice paper
> **A-level Paper 1 · Programming, data structures and algorithms · Paper 3**
> Time allowed: **2 hours 30 minutes** · Total: **100 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[AP1-03 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/AP1-03 Paper.md", "code": "AP1-03", "mins": 150, "qs": [[1, 4], [2, 6], [3, 7], [4, 7], [5, 8], [6, 8], [7, 9], [8, 10], [9, 11], [10, 11], [11, 13], [12, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "AP1-03", "paper": "06 Exam Prep/Practice Papers/AP1-03 Paper.md", "marks": 100, "mins": 150})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP1-03", "where": "paper", "marks": 100, "ms": "06 Exam Prep/Practice Papers/AP1-03 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/AP1-03 Paper.md", "ms": "06 Exam Prep/Practice Papers/AP1-03 Mark Scheme.md", "code": "AP1-03", "marks": 100})
```

<span class="xq">1</span> This question is about **data structures**.

<span class="xp">(a)</span> These operations are carried out on an empty stack: `push(41), push(36), push(49), pop(), push(8), push(48), pop(), pop()`. List the items left, from the bottom to the top, separated by commas. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> $u = [4, 8, 7]$ and $v = [-4, -1, -1]$. Find $5u + v$. Give the components in order, separated by commas. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **object-oriented programming**.

<span class="xp">(a)</span> 
```python
class Shape:
    def __init__(self, w):
        self.w = w
        self.n = 1
class Box(Shape):
    def __init__(self, w, d):
        super().__init__(w + 5)
        self.n = self.n + d

x = Box(15, 3)
print(x.w * x.n)
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
class Acc:
    def __init__(self, bal):
        self.bal = bal
    def pay(self, n):
        self.bal = self.bal + n

p = Acc(62)
q = p
p.pay(17)
q.pay(-10)
print(p.bal, q.bal)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **models of computation**.

<span class="xp">(a)</span> An alphabet has 6 symbols. How many different strings of length exactly 3 can be given to a machine with this alphabet? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> How many of these strings are matched in full by the regular expression `0+1?`? 1101, 100, 101, 00, 10, 0110, 1001, 000 <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A finite state machine starts in S0.
```text
State transitions
State  Input  Next
S0     0      S0
S0     1      S2
S1     0      S1
S1     1      S1
S2     0      S2
S2     1      S0
```
In which state is it after it has read the input 00110 from left to right? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **programming fundamentals**.

<span class="xp">(a)</span> 
```python
w = "ENCRYPTION"
print(w[2:7])
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 
```python
x = 4
n = 0
while x < 107:
    x = x * 2 + 4
    n = n + 1
print(n, x)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> x = 5 and y = 5. Is this expression True or False?

`x != y and y <= 2 or x > 9` <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **data structures**.

<span class="xp">(a)</span> A linked list is held in this table, with the start pointer equal to 4.

| Index | Data | Next |
|---|---|---|
| 0 | Yak | null |
| 1 | Dog | 2 |
| 2 | Bee | 3 |
| 3 | Jay | 0 |
| 4 | Ant | 1 |

A new item is placed at index 5 and must come straight after Bee. Give the new Next value of index 5 and then the new Next value of index 2, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A circular queue is held in an array with positions 0 to 7. The front item is at position 1 and the queue holds 3 items. Then 3 items are enqueued and 4 items are dequeued. Give the position of the front item and the position of the rear item afterwards, in that order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An array has items of 1 byte each and starts at address 3200. The first item has index 0. What is the address of index 12? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **trees, graphs and pathfinding**.

<span class="xp">(a)</span> A graph has these undirected edges with weights: A-B 1, A-C 4, A-E 3, B-D 10, C-D 4, C-E 8, D-E 2. In which order does Dijkstra's algorithm visit the vertices when it starts at A? Include A. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The values 88, 35, 14, 57, 28, 43, 64, 86 are inserted into an empty binary search tree in that order. List the values that are compared with 57 when the tree is searched for 57, starting at the root and ending with 57. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A connected undirected graph has 54 vertices and 805 edges. How many edges must be removed to leave a tree that still joins all the vertices? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **testing and software development**.

<span class="xp">(a)</span> This program should add all the whole numbers from 4 to 8 inclusive, but it has a logic error.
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

<span class="xp">(b)</span> Trace this program.
```python
a = 41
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

<span class="xp">(c)</span> Trace this program.
```python
a = [8, 19, 17, 23, 2, 16]
m = a[0]
c = 0
for x in a:
    if x > m:
        m = x
        c = c + 1
print(m, c)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **functions, recursion and scope**.

<span class="xp">(a)</span> 
```python
def t(n):
    if n < 3:
        return 1
    return t(n - 1) + t(n - 3) + 3

print(t(4))
```

What is output? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```text
procedure change(x : byRef, y : byRef)
    x = x + 3
    y = y * 4 + x
endprocedure

a = 12
b = 11
change(a, b)
print(a, b)
```

Give the values of a and b that are output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
x = 15

def f(y):
    global x
    x = y * 4
    return x + 7

z = f(8)
print(x, z)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question is about **functions, recursion and scope**.

<span class="xp">(a)</span> 
```text
procedure change(x : byVal, y : byRef)
    x = x + 4
    y = y * 2 + x
endprocedure

a = 3
b = 2
change(a, b)
print(a, b)
```

Give the values of a and b that are output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
def h(n):
    if n <= 0:
        return n
    return h(n - 1) + 1
```

How many calls of `h` are made in total when `h(10)` is evaluated, counting the first call? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```python
from functools import reduce
nums = [12, 7, 6, 1, 14]
print(reduce(lambda a, b: a + b * 4, nums, 0))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
x = 3

def f(y):
    x = y * 5
    return x + 3

z = f(7)
print(x, z)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">10</span> This question is about **searching, sorting and Big-O**.

<span class="xp">(a)</span> A bubble sort puts `[3, 9, 30, 34, 58, 29]` in ascending order, working from left to right on each pass. Write the list after 1 complete pass. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> What does this program print?
```python
count = 0
for i in range(8):
    for j in range(i):
        count += 1
print(count)
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A quick sort uses the first item of `[67, 22, 83, 17, 37, 57, 75]` as the pivot. The items smaller than the pivot are placed before it and the larger items after it, and each part keeps its original order. Write the list after this one partition step. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> What is the greatest number of items that a binary search can compare with the target in a sorted list of 697 items? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> An algorithm has time complexity $O(n^3)$ and takes 28 ms for 1000 items. Assume that the time is exactly proportional to the function in the Big-O. How many milliseconds does it take for 3000 items? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">11</span> This question is about **testing and software development**.

<span class="xp">(a)</span> Trace this program.
```python
a = [11, 7, 25, 22, 32, 6]
m = a[0]
c = 0
for x in a:
    if x > m:
        m = x
        c = c + 1
print(m, c)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A subroutine asks 9 independent yes/no questions one after another. Testing one path takes 6 seconds. How many seconds would it take to test every path once? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A program accepts a percentage mark as a whole number from 23 to 44 inclusive. List the four boundary test values (each limit, and the value just outside it) in ascending order, separated by commas. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> This program should add all the whole numbers from 4 to 12 inclusive, but it has a logic error.
```python
total = 0
i = 4
while i < 12:
    total = total + i
    i = i + 1
print(total)
```

By how much is the output too small? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Trace this program.
```python
a = 54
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

<span class="xq">12</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company is replacing a large procedural payroll program with an object-oriented one. Discuss the advantages and disadvantages of this decision. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
