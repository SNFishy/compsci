---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "AP1-11"
marks: 100
type: "paper"
markscheme: "AP1-11 Mark Scheme"
chapters: [1, 2, 3, 4, 12, 13, 14, 17]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP1-11"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP1-11 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] AP1-11 · A-level Computer Science practice paper
> **A-level Paper 1 · Programming, data structures and algorithms · Paper 11**
> Time allowed: **2 hours 30 minutes** · Total: **100 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[AP1-11 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/AP1-11 Paper.md", "code": "AP1-11", "mins": 150, "qs": [[1, 5], [2, 6], [3, 7], [4, 8], [5, 9], [6, 9], [7, 9], [8, 9], [9, 9], [10, 11], [11, 12], [12, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "AP1-11", "paper": "06 Exam Prep/Practice Papers/AP1-11 Paper.md", "marks": 100, "mins": 150})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP1-11", "where": "paper", "marks": 100, "ms": "06 Exam Prep/Practice Papers/AP1-11 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/AP1-11 Paper.md", "ms": "06 Exam Prep/Practice Papers/AP1-11 Mark Scheme.md", "code": "AP1-11", "marks": 100})
```

<span class="xq">1</span> This question is about **data structures**.

<span class="xp">(a)</span> These operations are carried out on an empty stack: `push(37), pop(), push(29), push(23), push(45), push(6), push(31), pop()`. List the values popped, in order, separated by commas. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A 2D array has 5 rows and 15 columns, with items of 4 bytes each, stored row by row from address 8800. Rows and columns are numbered from 0. What is the address of the item in row 3, column 11? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **testing and software development**.

<span class="xp">(a)</span> Trace this program.
```python
a = 52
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

<span class="xp">(b)</span> This program should add all the whole numbers from 6 to 8 inclusive, but it has a logic error.
```python
total = 0
i = 6
while i < 8:
    total = total + i
    i = i + 1
print(total)
```

By how much is the output too small? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **data structures**.

<span class="xp">(a)</span> Find the dot product of $u = [9, 2]$ and $v = [5, 9]$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A linked list is held in this table, with the start pointer equal to 1.

| Index | Data | Next |
|---|---|---|
| 0 | Cat | 2 |
| 1 | Ant | 0 |
| 2 | Jay | 3 |
| 3 | Rat | 4 |
| 4 | Hen | null |

A new item is placed at index 5 and must come straight after Ant. Give the new Next value of index 5 and then the new Next value of index 1, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Convert `8 + 3 * 8 - 3` to reverse Polish notation. Operators of equal priority are done from left to right. Keep the numbers in the same order and put spaces between the symbols. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **trees, graphs and pathfinding**.

<span class="xp">(a)</span> A binary tree has root J. In the tree, J has left child L and right child W; L has left child C and right child K. Give the in-order traversal. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> In an A* search the open vertices are U (g = 9, h = 8), P (g = 7, h = 12), V (g = 10, h = 7), W (g = 5, h = 9). Which vertex is expanded next? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> An undirected graph has this adjacency list. A: B, D, E; B: A, C, D; C: B, E; D: A, B, F; E: A, C; F: D. Give the order in which a depth-first traversal starting at B visits the vertices. Neighbours are taken in alphabetical order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **object-oriented programming**.

<span class="xp">(a)</span> 
```python
class A:
    def g(self): return 11
    def h(self): return self.g() * 5
class B(A):
    def g(self): return 14

print(A().h(), B().h())
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
class P:
    def f(self, x): return x + 5
class Q(P):
    def f(self, x): return x * 11
class R(P):
    pass

for obj in [Q(), R(), Q(), Q()]:
    print(obj.f(7))
```

List the values output, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
class Acc:
    def __init__(self, bal):
        self.bal = bal
    def pay(self, n):
        self.bal = self.bal + n

p = Acc(51)
q = p
p.pay(8)
q.pay(-5)
print(p.bal, q.bal)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **trees, graphs and pathfinding**.

<span class="xp">(a)</span> An undirected graph has this adjacency list. A: B, C, D, E; B: A, C; C: A, B, D, E; D: A, C, F; E: A, C; F: D. Give the order in which a depth-first traversal starting at B visits the vertices. Neighbours are taken in alphabetical order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A graph has these undirected edges with weights: A-B 10, A-C 10, A-D 9, A-E 9, B-C 4, B-E 11, C-E 9, D-E 8. Use Dijkstra's algorithm to find the length of the shortest path from A to B. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In an A* search the open vertices are Q (g = 15, h = 13), S (g = 6, h = 5), W (g = 5, h = 12), U (g = 12, h = 14). Which vertex is expanded next? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **models of computation**.

<span class="xp">(a)</span> A finite state machine has 5 states and an alphabet of 4 symbols. How many rows does its complete state transition table need, with one row for each pair of state and input symbol? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> How many of these strings are matched in full by the regular expression `a(a|b)*b`? baaa, aab, aabb, abba, abbb, abaa, ab, bb <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A finite state machine starts in S0.
```text
State transitions
State  Input  Next
S0     0      S0
S0     1      S2
S1     0      S2
S1     1      S1
S2     0      S0
S2     1      S0
```
In which state is it after it has read the input 101010 from left to right? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A Mealy machine starts in S0.
```text
State transitions
State  Input  Next  Output
S0     0      S1    1
S0     1      S2    1
S1     0      S0    0
S1     1      S2    1
S2     0      S1    0
S2     1      S1    0
```
What output does it give for the input 1111001? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **programming fundamentals**.

<span class="xp">(a)</span> 
```python
a, b, c = 17, 7, 18
if a > b and b > c:
    print(a - c)
elif a + b > 20:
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
w = "PROTOCOL"
print(w[3:7])
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```python
c = 0
for i in range(6):
    for j in range(3):
        c = c + 1
print(c)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 
```python
total = 0
for i in range(3, 18, 3):
    total = total + 10 - i
print(total)
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question is about **object-oriented programming**.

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

x = Box(15, 5)
print(x.w * x.n)
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
class A:
    def g(self): return 9
    def h(self): return self.g() * 2
class B(A):
    def g(self): return 7

print(A().h(), B().h())
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
class Acc:
    def __init__(self, bal):
        self.bal = bal
    def pay(self, n):
        self.bal = self.bal + n

p = Acc(80)
q = Acc(22)
p.pay(24)
q.pay(-19)
print(p.bal, q.bal)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">10</span> This question is about **functions, recursion and scope**.

<span class="xp">(a)</span> 
```text
procedure change(x : byRef, y : byRef)
    x = x + 1
    y = y * 4 + x
endprocedure

a = 6
b = 11
change(a, b)
print(a, b)
```

Give the values of a and b that are output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
def g(a, b):
    if b == 0:
        return a
    return g(b, a % b)

print(g(48, 42))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
x = 2

def f(y):
    global x
    x = y * 5
    return x + 1

z = f(5)
print(x, z)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
def h(n):
    if n <= 0:
        return n
    return h(n - 3) + 1
```

How many calls of `h` are made in total when `h(5)` is evaluated, counting the first call? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">11</span> This question is about **searching, sorting and Big-O**.

<span class="xp">(a)</span> Merge sort merges the sorted lists `[8, 16, 20, 75]` and `[21, 42, 53, 68]` by comparing the front items. When one list is empty, the rest of the other is copied without comparing. How many comparisons are made? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An insertion sort puts `[68, 60, 29, 5, 28, 38]` in ascending order. It starts by treating the first item as sorted, and then inserts the second item, the third item, and so on. Write the whole list just after item number 4 has been inserted. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A bubble sort puts `[14, 39, 22, 1, 35, 28]` in ascending order, working from left to right on each pass. Write the list after 3 complete passes. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A binary search looks for 9 in `[3, 4, 9, 12, 26, 30, 35, 53, 59, 64, 84, 88, 93]`, using `mid = (lo + hi) // 2`. List the values it compares with 9, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">12</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain how finite state machines, BNF and Turing machines differ in power, and what limits apply even to the most powerful of them. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
