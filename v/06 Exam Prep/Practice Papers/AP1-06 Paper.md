---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "AP1-06"
marks: 100
type: "paper"
markscheme: "AP1-06 Mark Scheme"
chapters: [1, 2, 3, 4, 12, 13, 14, 17]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP1-06"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP1-06 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] AP1-06 · A-level Computer Science practice paper
> **A-level Paper 1 · Programming, data structures and algorithms · Paper 6**
> Time allowed: **2 hours 30 minutes** · Total: **100 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[AP1-06 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/AP1-06 Paper.md", "code": "AP1-06", "mins": 150, "qs": [[1, 6], [2, 8], [3, 9], [4, 10], [5, 11], [6, 12], [7, 13], [8, 13], [9, 13], [10, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "AP1-06", "paper": "06 Exam Prep/Practice Papers/AP1-06 Paper.md", "marks": 100, "mins": 150})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP1-06", "where": "paper", "marks": 100, "ms": "06 Exam Prep/Practice Papers/AP1-06 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/AP1-06 Paper.md", "ms": "06 Exam Prep/Practice Papers/AP1-06 Mark Scheme.md", "code": "AP1-06", "marks": 100})
```

<span class="xq">1</span> This question is about **functions, recursion and scope**.

<span class="xp">(a)</span> 
```python
def g(a, b):
    if b == 0:
        return a
    return g(b, a % b)

print(g(76, 21))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```text
procedure change(x : byVal, y : byRef)
    x = x + 1
    y = y * 4 + x
endprocedure

a = 13
b = 11
change(a, b)
print(a, b)
```

Give the values of a and b that are output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **searching, sorting and Big-O**.

<span class="xp">(a)</span> What does this program print?
```python
count = 0
n = 805
while n > 1:
    n = n // 2
    count += 1
print(count)
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Merge sort merges the sorted lists `[14, 27, 49, 54]` and `[1, 51, 57, 63]` by comparing the front items. When one list is empty, the rest of the other is copied without comparing. How many comparisons are made? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> How many swaps does a bubble sort make in total to put `[35, 1, 12, 9, 27]` in ascending order? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **models of computation**.

<span class="xp">(a)</span> A finite state machine starts in S0.
```text
State transitions
State  Input  Next
S0     0      S0
S0     1      S1
S1     0      S1
S1     1      S1
S2     0      S2
S2     1      S1
```
In which state is it after it has read the input 00000 from left to right? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A finite state machine has 8 states and an alphabet of 2 symbols. How many rows does its complete state transition table need, with one row for each pair of state and input symbol? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A Mealy machine starts in S0.
```text
State transitions
State  Input  Next  Output
S0     0      S0    1
S0     1      S0    0
S1     0      S1    0
S1     1      S0    0
S2     0      S2    0
S2     1      S2    0
```
What output does it give for the input 01111? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> How many of these strings are matched in full by the regular expression `(p|q)p?`? pppq, qpqq, qp, qqqp, pqqq, qqqq, qpq, pppp <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **programming fundamentals**.

<span class="xp">(a)</span> 
```python
total = 0
for i in range(4, 10, 1):
    total = total + i % 3
print(total)
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
c = 0
for i in range(4):
    for j in range(5):
        c = c + 1
print(c)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```python
n = 5714
print(n // 100 % 10)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 
```python
x = 4
n = 0
while x < 218:
    x = x * 2 + 3
    n = n + 1
print(n, x)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **object-oriented programming**.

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

x = Box(2, 3)
print(x.w * x.n)
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
class P:
    def f(self, x): return x + 7
class Q(P):
    def f(self, x): return x * 8
class R(P):
    pass

for obj in [R(), Q(), P(), P()]:
    print(obj.f(7))
```

List the values output, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
class A:
    def g(self): return 6
    def h(self): return self.g() * 4
class B(A):
    def g(self): return 17

print(A().h(), B().h())
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Characters in a game have one of 3 ways of moving, one of 4 weapons and one of 3 kinds of armour. If a separate subclass is written for every combination, how many subclasses are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **searching, sorting and Big-O**.

<span class="xp">(a)</span> An algorithm has time complexity $O(n^3)$ and takes 25 ms for 500 items. Assume that the time is exactly proportional to the function in the Big-O. How many milliseconds does it take for 1000 items? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> What is the greatest number of items that a binary search can compare with the target in a sorted list of 246 items? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> What does this program print?
```python
count = 0
for i in range(8):
    for j in range(3):
        count += 1
    count += 1
print(count)
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> How many swaps does a bubble sort make in total to put `[24, 9, 22, 19, 23]` in ascending order? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> An insertion sort puts `[30, 49, 35, 26, 57, 33, 5, 48]` in ascending order. It starts by treating the first item as sorted, and then inserts the second item, the third item, and so on. Write the whole list just after item number 5 has been inserted. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **testing and software development**.

<span class="xp">(a)</span> This program should add all the whole numbers from 5 to 15 inclusive, but it has a logic error.
```python
total = 0
i = 5
while i < 15:
    total = total + i
    i = i + 1
print(total)
```

By how much is the output too small? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Trace this program.
```python
a = 48
b = 2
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
a = [23, 25, 29, 6, 30, 24]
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

<span class="xp">(d)</span> A program accepts an age as a whole number from 31 to 46 inclusive. List the four boundary test values (each limit, and the value just outside it) in ascending order, separated by commas. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A subroutine contains 9 independent IF...ELSE statements, one after another and none nested. How many different paths are there through it? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **data structures**.

<span class="xp">(a)</span> Evaluate the reverse Polish expression `7 3 4 - *`. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> These operations are carried out on an empty stack: `push(38), pop(), push(45), push(36), push(31), push(3), pop(), push(12)`. List the items left, from the bottom to the top, separated by commas. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A linked list is held in this table, with the start pointer equal to 4.

| Index | Data | Next |
|---|---|---|
| 0 | Rat | 1 |
| 1 | Yak | 2 |
| 2 | Bee | 3 |
| 3 | Hen | null |
| 4 | Cat | 0 |

List the data in the order of the linked list, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A circular queue is held in an array with positions 0 to 6. The front item is at position 0 and the queue holds 2 items. Then 1 item is enqueued and 2 items are dequeued. Give the position of the front item and the position of the rear item afterwards, in that order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> An array has items of 8 bytes each and starts at address 3900. The first item has index 0. What is the address of index 33? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question is about **trees, graphs and pathfinding**.

<span class="xp">(a)</span> A graph has these undirected edges with weights: A-B 11, A-C 2, A-D 5, B-C 15, B-D 1, B-F 3, C-E 10, D-E 9, D-F 8. Use Dijkstra's algorithm to find the length of the shortest path from A to E. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The values 39, 41, 91, 20, 56, 65, 68, 13, 69 are inserted into an empty binary search tree in that order. List the values that are compared with 68 when the tree is searched for 68, starting at the root and ending with 68. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In an A* search the open vertices are W (g = 7, h = 14), S (g = 5, h = 2), R (g = 2, h = 12), T (g = 4, h = 7). Which vertex is expanded next? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> What is the largest number of edges that a simple undirected graph with 47 vertices can have? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> In an A* search the open vertices are P (g = 10, h = 15), W (g = 4, h = 5), R (g = 12, h = 7), Q (g = 4, h = 9). Which vertex is expanded next? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">10</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Discuss whether a programmer should use recursion or iteration to process a structure such as a folder that contains files and other folders. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
