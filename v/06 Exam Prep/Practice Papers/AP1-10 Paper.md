---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "AP1-10"
marks: 100
type: "paper"
markscheme: "AP1-10 Mark Scheme"
chapters: [1, 2, 3, 4, 12, 13, 14, 17]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP1-10"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP1-10 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] AP1-10 · A-level Computer Science practice paper
> **A-level Paper 1 · Programming, data structures and algorithms · Paper 10**
> Time allowed: **2 hours 30 minutes** · Total: **100 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[AP1-10 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/AP1-10 Paper.md", "code": "AP1-10", "mins": 150, "qs": [[1, 7], [2, 9], [3, 10], [4, 10], [5, 10], [6, 11], [7, 11], [8, 13], [9, 14], [10, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "AP1-10", "paper": "06 Exam Prep/Practice Papers/AP1-10 Paper.md", "marks": 100, "mins": 150})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP1-10", "where": "paper", "marks": 100, "ms": "06 Exam Prep/Practice Papers/AP1-10 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/AP1-10 Paper.md", "ms": "06 Exam Prep/Practice Papers/AP1-10 Mark Scheme.md", "code": "AP1-10", "marks": 100})
```

<span class="xq">1</span> This question is about **functions, recursion and scope**.

<span class="xp">(a)</span> 
```python
def h(n):
    if n <= 1:
        return n
    return h(n - 1) + 1
```

How many calls of `h` are made in total when `h(9)` is evaluated, counting the first call? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 
```python
x = 18

def f(y):
    x = y * 4
    return x + 1

z = f(8)
print(x, z)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> $f(x) = 2x + 6$ and $g(x) = x^2 + 1$. Find $(f \circ g)(2)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **trees, graphs and pathfinding**.

<span class="xp">(a)</span> In an A* search the open vertices are T (g = 8, h = 14), U (g = 1, h = 5), P (g = 1, h = 15), R (g = 3, h = 1). Which vertex is expanded next? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An undirected graph has this adjacency list. A: B, C, E; B: A, E, F; C: A, D, E, F; D: C; E: A, B, C; F: B, C. Give the order in which a depth-first traversal starting at D visits the vertices. Neighbours are taken in alphabetical order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A graph has these undirected edges with weights: A-B 2, A-C 6, B-D 14, B-E 9, C-D 2, C-E 8, D-E 3. Use Dijkstra's algorithm to find the length of the shortest path from A to E. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **models of computation**.

<span class="xp">(a)</span> A finite state machine has 5 states and an alphabet of 5 symbols. How many rows does its complete state transition table need, with one row for each pair of state and input symbol? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> How many of these strings are matched in full by the regular expression `(x|y)x?`? yxy, xy, yyyx, yy, y, xxx, xyyy, yyyy <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A Turing machine starts in state S0 with its head on the leftmost symbol. B means a blank cell, and it stops in state Halt.
```text
Rules
State  Read  New   Write  Move
S0     0     S1    0      R
S0     1     S1    1      R
S1     0     S0    0      R
S1     1     S0    1      R
S0     B     Halt  0      R
S1     B     Halt  1      R
```
The tape holds 111 with blanks on both sides. What is on the tape when the machine stops? Leave out the blanks. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A Mealy machine starts in S0.
```text
State transitions
State  Input  Next  Output
S0     0      S1    1
S0     1      S1    0
S1     0      S0    0
S1     1      S1    1
```
What output does it give for the input 00111? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **programming fundamentals**.

<span class="xp">(a)</span> x = 8 and y = 5. Is this expression True or False?

`x + y == 14 and x > 7 or y <= 7` <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 
```python
n = 6109
print(n // 100 % 10)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A holiday plan is recorded as 63 days. Using DIV and MOD with 7, give the number of whole weeks and the days left over, in that order, separated by a comma. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 
```python
w = "ENCRYPTION"
print(w[2] + w[2:6])
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> 
```python
c = 0
for i in range(5):
    for j in range(i):
        c = c + 1
print(c)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **data structures**.

<span class="xp">(a)</span> Evaluate the reverse Polish expression `2 5 + 9 7 + -`. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A hash table has positions 0 to 12. The hash function is key MOD 13, and collisions use linear probing (try the next position, going back to 0 after 12). The keys 49, 27, 54, 10, 44 are inserted in that order into an empty table. List the position of each key, in the same order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A 2D array has 5 rows and 20 columns, with items of 1 byte each, stored row by row from address 8100. Rows and columns are numbered from 0. What is the address of the item in row 2, column 13? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **searching, sorting and Big-O**.

<span class="xp">(a)</span> A quick sort uses the first item of `[52, 2, 55, 77, 58, 23, 68, 29, 67]` as the pivot. The items smaller than the pivot are placed before it and the larger items after it, and each part keeps its original order. Write the list after this one partition step. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An insertion sort puts `[45, 44, 19, 43, 10, 68, 26]` in ascending order. It starts by treating the first item as sorted, and then inserts the second item, the third item, and so on. Write the whole list just after item number 5 has been inserted. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Merge sort merges the sorted lists `[2, 23, 48]` and `[7, 47, 58]` by comparing the front items. When one list is empty, the rest of the other is copied without comparing. How many comparisons are made? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> What is the greatest number of items that a binary search can compare with the target in a sorted list of 1,000,000 items? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **models of computation**.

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
The tape holds 0100111 with blanks on both sides. What is on the tape when the machine stops? Leave out the blanks. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An alphabet has 3 symbols. How many different strings of length exactly 5 can be given to a machine with this alphabet? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> How many of these strings are matched in full by the regular expression `01*0`? 111, 1111, 1000, 0110, 101, 0, 1101, 011 <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A Mealy machine starts in S0.
```text
State transitions
State  Input  Next  Output
S0     0      S0    0
S0     1      S0    1
S1     0      S1    0
S1     1      S1    0
```
What output does it give for the input 0000110? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **testing and software development**.

<span class="xp">(a)</span> A subroutine asks 3 independent yes/no questions one after another. Testing one path takes 6 seconds. How many seconds would it take to test every path once? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> This program should add all the whole numbers from 6 to 9 inclusive, but it has a logic error.
```python
total = 0
i = 6
while i < 9:
    total = total + i
    i = i + 1
print(total)
```

By how much is the output too small? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Trace this program.
```python
a = 20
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

<span class="xp">(d)</span> Trace this program.
```python
a = [36, 29, 14, 9, 19, 20]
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

<span class="xp">(e)</span> A program accepts a number of tickets as a whole number from 33 to 64 inclusive. List the four boundary test values (each limit, and the value just outside it) in ascending order, separated by commas. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question is about **object-oriented programming**.

<span class="xp">(a)</span> Characters in a game have one of 3 ways of moving, one of 7 weapons and one of 4 kinds of armour. With composition there is one class for each option and a single `Character` class that holds one of each. How many classes are needed in total? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 
```python
class Acc:
    def __init__(self, bal):
        self.bal = bal
    def pay(self, n):
        self.bal = self.bal + n

p = Acc(86)
q = p
p.pay(22)
q.pay(-14)
print(p.bal, q.bal)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
class P:
    def f(self, x): return x + 7
class Q(P):
    def f(self, x): return x * 6
class R(P):
    pass

for obj in [R(), P(), Q(), R()]:
    print(obj.f(9))
```

List the values output, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
class A:
    def g(self): return 25
    def h(self): return self.g() * 3
class B(A):
    def g(self): return 24

print(A().h(), B().h())
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> 
```python
class Shape:
    def __init__(self, w):
        self.w = w
        self.n = 1
class Box(Shape):
    def __init__(self, w, d):
        super().__init__(w + 6)
        self.n = self.n + d

x = Box(7, 5)
print(x.w * x.n)
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">10</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Discuss whether a programmer should use recursion or iteration to process a structure such as a folder that contains files and other folders. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
