---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "AP1-04"
marks: 100
type: "paper"
markscheme: "AP1-04 Mark Scheme"
chapters: [1, 2, 3, 4, 12, 13, 14, 17]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP1-04"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP1-04 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] AP1-04 · A-level Computer Science practice paper
> **A-level Paper 1 · Programming, data structures and algorithms · Paper 4**
> Time allowed: **2 hours 30 minutes** · Total: **100 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[AP1-04 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/AP1-04 Paper.md", "code": "AP1-04", "mins": 150, "qs": [[1, 6], [2, 7], [3, 7], [4, 7], [5, 7], [6, 8], [7, 8], [8, 9], [9, 10], [10, 11], [11, 14], [12, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "AP1-04", "paper": "06 Exam Prep/Practice Papers/AP1-04 Paper.md", "marks": 100, "mins": 150})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP1-04", "where": "paper", "marks": 100, "ms": "06 Exam Prep/Practice Papers/AP1-04 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/AP1-04 Paper.md", "ms": "06 Exam Prep/Practice Papers/AP1-04 Mark Scheme.md", "code": "AP1-04", "marks": 100})
```

<span class="xq">1</span> This question is about **functions, recursion and scope**.

<span class="xp">(a)</span> 
```text
procedure change(x : byRef, y : byRef)
    x = x + 6
    y = y * 2 + x
endprocedure

a = 12
b = 4
change(a, b)
print(a, b)
```

Give the values of a and b that are output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
from functools import reduce
nums = [12, 4, 8, 3, 5]
print(reduce(lambda a, b: a + b * 3, nums, 0))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **programming fundamentals**.

<span class="xp">(a)</span> 
```python
x = 4
n = 0
while x < 99:
    x = x * 2 + 3
    n = n + 1
print(n, x)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A journey is recorded as 333 minutes. Using DIV and MOD with 60, give the number of whole hours and the minutes left over, in that order, separated by a comma. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```python
n = 3540
print(n // 10 % 10)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **data structures**.

<span class="xp">(a)</span> An array has items of 4 bytes each and starts at address 5000. The first item has index 0. What is the address of index 27? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Evaluate the reverse Polish expression `4 6 9 * *`. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> These operations are carried out on an empty stack: `push(20), pop(), push(9), push(18), pop(), pop(), push(15), push(19)`. List the values popped, in order, separated by commas. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **searching, sorting and Big-O**.

<span class="xp">(a)</span> An algorithm has time complexity $O(n)$ and takes 24 ms for 500 items. Assume that the time is exactly proportional to the function in the Big-O. How many milliseconds does it take for 5000 items? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> What is the greatest number of items that a binary search can compare with the target in a sorted list of 40,634 items? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A quick sort uses the first item of `[65, 37, 50, 61, 20, 39, 79, 55, 51]` as the pivot. The items smaller than the pivot are placed before it and the larger items after it, and each part keeps its original order. Write the list after this one partition step. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **programming fundamentals**.

<span class="xp">(a)</span> 
```python
x = 4
n = 0
while x < 138:
    x = x * 3 + 3
    n = n + 1
print(n, x)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
c = 0
for i in range(3):
    for j in range(i + 1):
        c = c + 1
print(c)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```python
n = 3588
print(n // 100 % 10)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **trees, graphs and pathfinding**.

<span class="xp">(a)</span> The values 70, 48, 55, 83, 43, 38, 85, 14 are inserted into an empty binary search tree in that order. List the values that are compared with 38 when the tree is searched for 38, starting at the root and ending with 38. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A graph has these undirected edges with weights: A-B 8, A-C 7, A-E 12, B-C 5, B-D 7, D-E 3. In which order does Dijkstra's algorithm visit the vertices when it starts at A? Include A. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> What is the largest number of edges that a simple undirected graph with 21 vertices can have? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **object-oriented programming**.

<span class="xp">(a)</span> 
```python
class Shape:
    def __init__(self, w):
        self.w = w
        self.n = 1
class Box(Shape):
    def __init__(self, w, d):
        super().__init__(w + 6)
        self.n = self.n + d

x = Box(16, 4)
print(x.w * x.n)
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Characters in a game have one of 3 ways of moving, one of 4 weapons and one of 4 kinds of armour. If a separate subclass is written for every combination, how many subclasses are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```python
class P:
    def f(self, x): return x + 9
class Q(P):
    def f(self, x): return x * 3
class R(P):
    pass

for obj in [R(), R(), R(), P()]:
    print(obj.f(4))
```

List the values output, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **searching, sorting and Big-O**.

<span class="xp">(a)</span> A bubble sort puts `[1, 10, 36, 33, 50, 22, 4]` in ascending order, working from left to right on each pass. Write the list after 3 complete passes. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Merge sort merges the sorted lists `[2, 12, 34]` and `[19, 52, 73]` by comparing the front items. When one list is empty, the rest of the other is copied without comparing. How many comparisons are made? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A binary search looks for 92 in `[5, 6, 9, 15, 25, 27, 33, 44, 56, 73, 80, 84, 87, 92, 93]`, using `mid = (lo + hi) // 2`. List the values it compares with 92, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question is about **models of computation**.

<span class="xp">(a)</span> An alphabet has 5 symbols. How many different strings of length exactly 4 can be given to a machine with this alphabet? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A finite state machine starts in S0.
```text
State transitions
State  Input  Next
S0     0      S0
S0     1      S3
S1     0      S3
S1     1      S2
S2     0      S1
S2     1      S1
S3     0      S0
S3     1      S1
```
In which state is it after it has read the input 001100 from left to right? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A Mealy machine starts in S0.
```text
State transitions
State  Input  Next  Output
S0     0      S0    0
S0     1      S1    0
S1     0      S1    1
S1     1      S0    1
```
What output does it give for the input 010101? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> How many of these strings are matched in full by the regular expression `(pp|q)*`? pqqq, pp, pppq, pqpq, ppqq, pqpp, pqp, qqqp <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">10</span> This question is about **testing and software development**.

<span class="xp">(a)</span> This program should add all the whole numbers from 6 to 15 inclusive, but it has a logic error.
```python
total = 0
i = 6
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
a = 41
b = 5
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

<span class="xp">(c)</span> A subroutine contains 7 independent IF...ELSE statements, one after another and none nested. How many different paths are there through it? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Trace this program.
```python
a = [36, 11, 6, 16, 1, 24]
m = 0
c = 0
for x in a:
    if x < 15:
        m = m + x
        c = c + 1
print(m, c)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">11</span> This question is about **object-oriented programming**.

<span class="xp">(a)</span> 
```python
class Acc:
    def __init__(self, bal):
        self.bal = bal
    def pay(self, n):
        self.bal = self.bal + n

p = Acc(61)
q = p
p.pay(24)
q.pay(-10)
print(p.bal, q.bal)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
class P:
    def f(self, x): return x + 6
class Q(P):
    def f(self, x): return x * 4
class R(P):
    pass

for obj in [R(), R(), Q(), Q()]:
    print(obj.f(4))
```

List the values output, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
class A:
    def g(self): return 29
    def h(self): return self.g() * 2
class B(A):
    def g(self): return super().g() + 27

print(A().h(), B().h())
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Characters in a game have one of 6 ways of moving, one of 4 weapons and one of 4 kinds of armour. If a separate subclass is written for every combination, how many subclasses are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> 
```python
class P:
    def f(self, x): return x + 3
class Q(P):
    def f(self, x): return x * 6
class R(P):
    pass

for obj in [R(), P(), Q(), P()]:
    print(obj.f(9))
```

List the values output, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">12</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company is replacing a large procedural payroll program with an object-oriented one. Discuss the advantages and disadvantages of this decision. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
