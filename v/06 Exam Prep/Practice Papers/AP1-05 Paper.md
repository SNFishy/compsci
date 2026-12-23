---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "AP1-05"
marks: 100
type: "paper"
markscheme: "AP1-05 Mark Scheme"
chapters: [1, 2, 3, 4, 12, 13, 14, 17]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP1-05"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP1-05 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] AP1-05 · A-level Computer Science practice paper
> **A-level Paper 1 · Programming, data structures and algorithms · Paper 5**
> Time allowed: **2 hours 30 minutes** · Total: **100 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[AP1-05 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/AP1-05 Paper.md", "code": "AP1-05", "mins": 150, "qs": [[1, 7], [2, 7], [3, 8], [4, 8], [5, 8], [6, 9], [7, 11], [8, 11], [9, 12], [10, 13], [11, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "AP1-05", "paper": "06 Exam Prep/Practice Papers/AP1-05 Paper.md", "marks": 100, "mins": 150})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP1-05", "where": "paper", "marks": 100, "ms": "06 Exam Prep/Practice Papers/AP1-05 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/AP1-05 Paper.md", "ms": "06 Exam Prep/Practice Papers/AP1-05 Mark Scheme.md", "code": "AP1-05", "marks": 100})
```

<span class="xq">1</span> This question is about **data structures**.

<span class="xp">(a)</span> A circular queue is held in an array with positions 0 to 5. The front item is at position 4 and the queue holds 4 items. Then 1 item is enqueued and 4 items are dequeued. Give the position of the front item and the position of the rear item afterwards, in that order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> These operations are carried out on an empty stack: `push(26), pop(), push(8), push(7), pop(), pop(), push(47), push(36)`. List the items left, from the bottom to the top, separated by commas. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Convert `8 * (4 + 5 - 5)` to reverse Polish notation. Operators of equal priority are done from left to right. Keep the numbers in the same order and put spaces between the symbols. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **models of computation**.

<span class="xp">(a)</span> A Turing machine starts in state S0 with its head on the leftmost symbol. B means a blank cell, and it stops in state Halt.
```text
Rules
State  Read  New   Write  Move
S0     0     S0    0      R
S0     1     S0    1      R
S0     B     S1    B      L
S1     1     S1    0      L
S1     0     Halt  1      L
```
The tape holds 0010111 with blanks on both sides. What is on the tape when the machine stops? Leave out the blanks. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A finite state machine starts in S0.
```text
State transitions
State  Input  Next
S0     0      S3
S0     1      S2
S1     0      S1
S1     1      S3
S2     0      S0
S2     1      S0
S3     0      S0
S3     1      S1
```
In which state is it after it has read the input 000010 from left to right? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **functions, recursion and scope**.

<span class="xp">(a)</span> 
```python
x = 20

def f(y):
    global x
    x = y * 4
    return x + 4

z = f(1)
print(x, z)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```text
procedure change(x : byRef, y : byRef)
    x = x + 5
    y = y * 2 + x
endprocedure

a = 13
b = 5
change(a, b)
print(a, b)
```

Give the values of a and b that are output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
def h(n):
    if n <= 0:
        return n
    return h(n - 1) + 1
```

How many calls of `h` are made in total when `h(35)` is evaluated, counting the first call? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **object-oriented programming**.

<span class="xp">(a)</span> Characters in a game have one of 6 ways of moving, one of 7 weapons and one of 3 kinds of armour. If a separate subclass is written for every combination, how many subclasses are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 
```python
class Shape:
    def __init__(self, w):
        self.w = w
        self.n = 1
class Box(Shape):
    def __init__(self, w, d):
        super().__init__(w + 2)
        self.n = self.n + d

x = Box(18, 9)
print(x.w * x.n)
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
class P:
    def f(self, x): return x + 11
class Q(P):
    def f(self, x): return x * 9
class R(P):
    pass

for obj in [R(), R(), P(), R()]:
    print(obj.f(3))
```

List the values output, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **searching, sorting and Big-O**.

<span class="xp">(a)</span> How many swaps does a bubble sort make in total to put `[24, 6, 32, 17, 13, 29]` in ascending order? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A binary search looks for 86 in `[9, 22, 25, 34, 37, 50, 54, 58, 61, 62, 72, 84, 86, 89, 97]`, using `mid = (lo + hi) // 2`. List the values it compares with 86, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> What is the greatest number of items that a binary search can compare with the target in a sorted list of 9,942 items? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **trees, graphs and pathfinding**.

<span class="xp">(a)</span> The values 47, 62, 15, 34, 20, 43, 19, 29 are inserted into an empty binary search tree in that order. Give the post-order traversal of the tree. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A binary tree has root L. In the tree, L has left child D and right child F; D has left child T and right child E. Give the post-order traversal. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> What is the largest number of edges that a simple undirected graph with 60 vertices can have? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **programming fundamentals**.

<span class="xp">(a)</span> 
```python
w = "HARDWARE"
print(w[2:5] + w[1])
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 
```python
x = 4
n = 0
while x < 42:
    x = x * 2 + 4
    n = n + 1
print(n, x)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
a, b, c = 9, 12, 6
if a > b and b > c:
    print(a - c)
elif a + b > 18:
    print(a + b)
elif c > a or c > b:
    print(c * 2)
else:
    print(0)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> x = 3 and y = 5. Is this expression True or False?

`not (x > 6) or y <= 9 and x + y == 8` <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> 
```python
n = 7389
print(n // 1000 + n % 10)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **testing and software development**.

<span class="xp">(a)</span> A program accepts a quantity as a whole number from 26 to 68 inclusive. List the four boundary test values (each limit, and the value just outside it) in ascending order, separated by commas. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Trace this program.
```python
a = [11, 8, 13, 18, 29, 19]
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

<span class="xp">(c)</span> This program should add all the whole numbers from 5 to 9 inclusive, but it has a logic error.
```python
total = 0
i = 5
while i < 9:
    total = total + i
    i = i + 1
print(total)
```

By how much is the output too small? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Trace this program.
```python
a = 15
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

<span class="xq">9</span> This question is about **models of computation**.

<span class="xp">(a)</span> How many of these strings are matched in full by the regular expression `q?p+q`? ppqq, pqpp, qpp, qpq, qpqp, pqqp, pppq, ppqp <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A finite state machine starts in S0.
```text
State transitions
State  Input  Next
S0     0      S0
S0     1      S3
S1     0      S2
S1     1      S0
S2     0      S3
S2     1      S3
S3     0      S1
S3     1      S2
```
In which state is it after it has read the input 001110 from left to right? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An alphabet has 2 symbols. How many different strings of length exactly 3 can be given to a machine with this alphabet? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A Turing machine starts in state S0 with its head on the leftmost symbol. B means a blank cell, and it stops in state Halt.
```text
Rules
State  Read  New   Write  Move
S0     0     S0    0      R
S0     1     S0    1      R
S0     B     S1    B      L
S1     1     S1    0      L
S1     0     Halt  1      L
```
The tape holds 01011 with blanks on both sides. What is on the tape when the machine stops? Leave out the blanks. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> A finite state machine has 8 states and an alphabet of 6 symbols. How many rows does its complete state transition table need, with one row for each pair of state and input symbol? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">10</span> This question is about **functions, recursion and scope**.

<span class="xp">(a)</span> 
```python
def f(n):
    if n == 0:
        return 3
    return f(n - 1) + 2 * n

print(f(3))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> $f(x) = 3x + 4$ and $g(x) = x^2 - 8$. Find $(f \circ g)(7)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```python
x = 11

def f(y):
    global x
    x = y * 3
    return x + 9

z = f(1)
print(x, z)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
nums = [3, 5, 13, 2, 10]
a = map(lambda x: x * 3, nums)
b = filter(lambda x: x % 2 == 0, a)
print(sum(b))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> 
```python
def h(n):
    if n <= 1:
        return n
    return h(n - 1) + 1
```

How many calls of `h` are made in total when `h(34)` is evaluated, counting the first call? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">11</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A hospital needs new software to control a radiotherapy machine. Discuss which development methodology would be suitable and how the software should be tested. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
