---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "AP1-09"
marks: 100
type: "paper"
markscheme: "AP1-09 Mark Scheme"
chapters: [1, 2, 3, 4, 12, 13, 14, 17]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP1-09"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP1-09 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] AP1-09 · A-level Computer Science practice paper
> **A-level Paper 1 · Programming, data structures and algorithms · Paper 9**
> Time allowed: **2 hours 30 minutes** · Total: **100 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[AP1-09 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/AP1-09 Paper.md", "code": "AP1-09", "mins": 150, "qs": [[1, 2], [2, 6], [3, 6], [4, 6], [5, 7], [6, 7], [7, 8], [8, 9], [9, 9], [10, 9], [11, 12], [12, 13], [13, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "AP1-09", "paper": "06 Exam Prep/Practice Papers/AP1-09 Paper.md", "marks": 100, "mins": 150})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP1-09", "where": "paper", "marks": 100, "ms": "06 Exam Prep/Practice Papers/AP1-09 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/AP1-09 Paper.md", "ms": "06 Exam Prep/Practice Papers/AP1-09 Mark Scheme.md", "code": "AP1-09", "marks": 100})
```

<span class="xq">1</span> This question is about **searching, sorting and Big-O**.

<span class="xp">(a)</span> An algorithm has time complexity $O(n^2)$ and takes 7 ms for 1000 items. Assume that the time is exactly proportional to the function in the Big-O. How many milliseconds does it take for 3000 items? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **object-oriented programming**.

<span class="xp">(a)</span> 
```python
class A:
    def g(self): return 3
    def h(self): return self.g() * 2
class B(A):
    def g(self): return 4

print(A().h(), B().h())
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
class Acc:
    def __init__(self, bal):
        self.bal = bal
    def pay(self, n):
        self.bal = self.bal + n

p = Acc(86)
q = Acc(71)
p.pay(12)
q.pay(-5)
print(p.bal, q.bal)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **data structures**.

<span class="xp">(a)</span> A 2D array has 9 rows and 15 columns, with items of 4 bytes each, stored row by row from address 6200. Rows and columns are numbered from 0. What is the address of the item in row 6, column 11? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A circular queue is held in an array with positions 0 to 6. The front item is at position 3 and the queue holds 5 items. Then 2 items are enqueued and 4 items are dequeued. Give the position of the front item and the position of the rear item afterwards, in that order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **models of computation**.

<span class="xp">(a)</span> A Turing machine starts in state S0 with its head on the leftmost symbol. B means a blank cell, and it stops in state Halt.
```text
Rules
State  Read  New   Write  Move
S0     0     S0    1      R
S0     1     S0    0      R
S0     B     Halt  0      R
```
The tape holds 11110 with blanks on both sides. What is on the tape when the machine stops? Leave out the blanks. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An alphabet has 4 symbols. How many different strings of length exactly 4 can be given to a machine with this alphabet? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **programming fundamentals**.

<span class="xp">(a)</span> 
```python
a, b, c = 17, 11, 10
if a > b and b > c:
    print(a - c)
elif a + b > 13:
    print(a + b)
elif c > a or c > b:
    print(c * 2)
else:
    print(0)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 
```python
total = 0
for i in range(5, 11, 2):
    total = total + 2 * i + 1
print(total)
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A journey is recorded as 226 minutes. Using DIV and MOD with 60, give the number of whole hours and the minutes left over, in that order, separated by a comma. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **testing and software development**.

<span class="xp">(a)</span> Trace this program.
```python
a = [22, 19, 3, 28, 27, 23]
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

<span class="xp">(b)</span> A subroutine contains 3 independent IF...ELSE statements, one after another and none nested. How many different paths are there through it? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> This program should add all the whole numbers from 2 to 8 inclusive, but it has a logic error.
```python
total = 0
i = 2
while i < 8:
    total = total + i
    i = i + 1
print(total)
```

By how much is the output too small? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **functions, recursion and scope**.

<span class="xp">(a)</span> 
```python
def f(n):
    if n == 0:
        return 2
    return f(n - 1) + 1 * n

print(f(6))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
def g(a, b):
    if b == 0:
        return 0
    if b % 2 == 1:
        return a + g(a * 2, b // 2)
    return g(a * 2, b // 2)

print(g(6, 8))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> $f(x) = 2x + 5$ and $g(x) = x^2 + 6$. Find $(g \circ f)(7)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **searching, sorting and Big-O**.

<span class="xp">(a)</span> A binary search looks for 75 in `[7, 56, 57, 75, 76, 82, 83, 87, 95]`, using `mid = (lo + hi) // 2`. List the values it compares with 75, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An insertion sort puts `[19, 17, 55, 60, 43, 11]` in ascending order. It starts by treating the first item as sorted, and then inserts the second item, the third item, and so on. Write the whole list just after item number 4 has been inserted. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Merge sort merges the sorted lists `[6, 16, 34]` and `[48, 62, 69]` by comparing the front items. When one list is empty, the rest of the other is copied without comparing. How many comparisons are made? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question is about **trees, graphs and pathfinding**.

<span class="xp">(a)</span> In an A* search the open vertices are S (g = 1, h = 13), V (g = 10, h = 1), Q (g = 7, h = 5), U (g = 12, h = 9). Which vertex is expanded next? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A binary tree has root K. In the tree, K has left child C and right child D; C has left child E and right child R. Give the post-order traversal. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The values 28, 54, 66, 32, 29, 62, 60, 42 are inserted into an empty binary search tree in that order. Give the post-order traversal of the tree. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">10</span> This question is about **programming fundamentals**.

<span class="xp">(a)</span> 
```python
total = 0
for i in range(3, 13, 2):
    total = total + 2 * i + 1
print(total)
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
a, b, c = 14, 17, 5
if a > b and b > c:
    print(a - c)
elif a + b > 13:
    print(a + b)
elif c > a or c > b:
    print(c * 2)
else:
    print(0)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A farm order is recorded as 67 eggs. Using DIV and MOD with 12, give the number of whole dozens and the eggs left over, in that order, separated by a comma. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> x = 6 and y = 5. Is this expression True or False?

`x > 9 and not (x + y == 11 or y <= 7)` <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">11</span> This question is about **functions, recursion and scope**.

<span class="xp">(a)</span> 
```python
def f(n):
    if n == 0:
        return 1
    return f(n - 1) + 4 * n

print(f(6))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> $f(x) = 2x + 8$ and $g(x) = x^2 + 2$. Find $(g \circ f)(8)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```python
def g(a, b):
    if b == 0:
        return 0
    if b % 2 == 1:
        return a + g(a * 2, b // 2)
    return g(a * 2, b // 2)

print(g(12, 15))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
def t(n):
    if n < 3:
        return 3
    return t(n - 1) + t(n - 3) + 3

print(t(4))
```

What is output? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">12</span> This question is about **object-oriented programming**.

<span class="xp">(a)</span> 
```python
class Shape:
    def __init__(self, w):
        self.w = w
        self.n = 1
class Box(Shape):
    def __init__(self, w, d):
        super().__init__(w + 4)
        self.n = self.n + d

x = Box(20, 2)
print(x.w * x.n)
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Characters in a game have one of 4 ways of moving, one of 7 weapons and one of 3 kinds of armour. With composition there is one class for each option and a single `Character` class that holds one of each. How many classes are needed in total? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```python
class P:
    def f(self, x): return x + 2
class Q(P):
    def f(self, x): return x * 7
class R(P):
    pass

for obj in [R(), P(), P(), Q()]:
    print(obj.f(6))
```

List the values output, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
class Acc:
    def __init__(self, bal):
        self.bal = bal
    def pay(self, n):
        self.bal = self.bal + n

p = Acc(36)
q = p
p.pay(27)
q.pay(-13)
print(p.bal, q.bal)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> Characters in a game have one of 3 ways of moving, one of 2 weapons and one of 4 kinds of armour. With composition there is one class for each option and a single `Character` class that holds one of each. How many classes are needed in total? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">13</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A hospital needs new software to control a radiotherapy machine. Discuss which development methodology would be suitable and how the software should be tested. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
