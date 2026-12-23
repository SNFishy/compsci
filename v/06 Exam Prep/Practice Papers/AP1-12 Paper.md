---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "AP1-12"
marks: 100
type: "paper"
markscheme: "AP1-12 Mark Scheme"
chapters: [1, 2, 3, 4, 12, 13, 14, 17]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP1-12"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP1-12 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] AP1-12 · A-level Computer Science practice paper
> **A-level Paper 1 · Programming, data structures and algorithms · Paper 12**
> Time allowed: **2 hours 30 minutes** · Total: **100 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[AP1-12 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/AP1-12 Paper.md", "code": "AP1-12", "mins": 150, "qs": [[1, 2], [2, 5], [3, 7], [4, 9], [5, 11], [6, 11], [7, 11], [8, 12], [9, 13], [10, 13], [11, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "AP1-12", "paper": "06 Exam Prep/Practice Papers/AP1-12 Paper.md", "marks": 100, "mins": 150})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP1-12", "where": "paper", "marks": 100, "ms": "06 Exam Prep/Practice Papers/AP1-12 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/AP1-12 Paper.md", "ms": "06 Exam Prep/Practice Papers/AP1-12 Mark Scheme.md", "code": "AP1-12", "marks": 100})
```

<span class="xq">1</span> This question is about **testing and software development**.

<span class="xp">(a)</span> A program accepts an age as a whole number from 17 to 37 inclusive. List the four boundary test values (each limit, and the value just outside it) in ascending order, separated by commas. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **data structures**.

<span class="xp">(a)</span> $u = [5, 2]$ and $v = [5, -4]$. Find $2u + 4v$. Give the components in order, separated by commas. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A circular queue is held in an array with positions 0 to 4. The front item is at position 4 and the queue holds 2 items. Then 3 items are enqueued and 3 items are dequeued. Give the position of the front item and the position of the rear item afterwards, in that order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **trees, graphs and pathfinding**.

<span class="xp">(a)</span> A graph has these undirected edges with weights: A-B 2, A-C 2, A-D 7, A-E 4, B-C 5, B-E 7, C-E 13, D-E 4. Use Dijkstra's algorithm to find the length of the shortest path from A to D. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An undirected graph has this adjacency list. A: B, C, D, E; B: A, C, D, E; C: A, B; D: A, B; E: A, B, F; F: E. Give the order in which a breadth-first traversal starting at A visits the vertices. Neighbours are taken in alphabetical order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **functions, recursion and scope**.

<span class="xp">(a)</span> 
```python
def f(n):
    if n == 0:
        return 4
    return 2 * f(n - 1) - 4

print(f(3))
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

print(g(10, 13))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
x = 11

def f(y):
    x = y * 2
    return x + 2

z = f(4)
print(x, z)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **data structures**.

<span class="xp">(a)</span> A circular queue is held in an array with positions 0 to 4. The front item is at position 4 and the queue holds 1 item. Then 1 item is enqueued and 1 item is dequeued. Give the position of the front item and the position of the rear item afterwards, in that order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A 2D array has 6 rows and 16 columns, with items of 2 bytes each, stored row by row from address 8700. Rows and columns are numbered from 0. What is the address of the item in row 1, column 2? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A linked list is held in this table, with the start pointer equal to 2.

| Index | Data | Next |
|---|---|---|
| 0 | Rat | 4 |
| 1 | Cat | 3 |
| 2 | Elk | 1 |
| 3 | Bee | 0 |
| 4 | Ant | null |

A new item is placed at index 5 and must come straight after Bee. Give the new Next value of index 5 and then the new Next value of index 3, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> These operations are carried out on an empty stack: `push(30), push(13), push(18), pop(), push(22), pop(), push(12), push(27)`. List the values popped, in order, separated by commas. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **models of computation**.

<span class="xp">(a)</span> How many of these strings are matched in full by the regular expression `ab?a*`? aba, aabb, aab, bb, bbaa, abab, ba, abaa <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An alphabet has 3 symbols. How many different strings of length exactly 4 can be given to a machine with this alphabet? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A finite state machine starts in S0.
```text
State transitions
State  Input  Next
S0     0      S0
S0     1      S0
S1     0      S0
S1     1      S2
S2     0      S1
S2     1      S0
```
In which state is it after it has read the input 00011 from left to right? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A Turing machine starts in state S0 with its head on the leftmost symbol. B means a blank cell, and it stops in state Halt.
```text
Rules
State  Read  New   Write  Move
S0     0     S1    1      R
S0     1     S1    0      R
S1     0     S0    0      R
S1     1     S0    1      R
S0     B     Halt  0      R
S1     B     Halt  1      R
```
The tape holds 0000 with blanks on both sides. What is on the tape when the machine stops? Leave out the blanks. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **object-oriented programming**.

<span class="xp">(a)</span> Characters in a game have one of 3 ways of moving, one of 2 weapons and one of 2 kinds of armour. With composition there is one class for each option and a single `Character` class that holds one of each. How many classes are needed in total? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 
```python
class Acc:
    def __init__(self, bal):
        self.bal = bal
    def pay(self, n):
        self.bal = self.bal + n

p = Acc(41)
q = p
p.pay(17)
q.pay(-14)
print(p.bal, q.bal)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
class P:
    def f(self, x): return x + 5
class Q(P):
    def f(self, x): return x * 7
class R(P):
    pass

for obj in [P(), R(), Q(), Q()]:
    print(obj.f(5))
```

List the values output, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
class Shape:
    def __init__(self, w):
        self.w = w
        self.n = 1
class Box(Shape):
    def __init__(self, w, d):
        super().__init__(w + 6)
        self.n = self.n + d

x = Box(11, 9)
print(x.w * x.n)
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **programming fundamentals**.

<span class="xp">(a)</span> A journey is recorded as 500 minutes. Using DIV and MOD with 60, give the number of whole hours and the minutes left over, in that order, separated by a comma. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 
```python
total = 0
for i in range(2, 12, 2):
    total = total + i
print(total)
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
x = 2
n = 0
while x < 171:
    x = x * 2 + 2
    n = n + 1
print(n, x)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
w = "SOFTWARE"
print(w[0:4] + w[6])
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> 
```python
a, b, c = 8, 2, 13
if a > b and b > c:
    print(a - c)
elif a + b > 10:
    print(a + b)
elif c > a or c > b:
    print(c * 2)
else:
    print(0)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question is about **searching, sorting and Big-O**.

<span class="xp">(a)</span> An algorithm has time complexity $O(n^3)$ and takes 7 ms for 500 items. Assume that the time is exactly proportional to the function in the Big-O. How many milliseconds does it take for 2000 items? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A quick sort uses the first item of `[18, 19, 88, 52, 46, 1, 23, 86, 35]` as the pivot. The items smaller than the pivot are placed before it and the larger items after it, and each part keeps its original order. Write the list after this one partition step. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A bubble sort puts `[32, 11, 18, 8, 2, 3]` in ascending order, working from left to right on each pass. Write the list after 2 complete passes. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Merge sort merges the sorted lists `[12, 37, 40, 56]` and `[1, 20, 30, 33]` by comparing the front items. When one list is empty, the rest of the other is copied without comparing. How many comparisons are made? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> What is the greatest number of items that a binary search can compare with the target in a sorted list of 17,192 items? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">10</span> This question is about **functions, recursion and scope**.

<span class="xp">(a)</span> 
```python
x = 12

def f(y):
    global x
    x = y * 4
    return x + 1

z = f(8)
print(x, z)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
def h(n):
    if n <= 1:
        return n
    return h(n - 2) + 1
```

How many calls of `h` are made in total when `h(39)` is evaluated, counting the first call? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```python
def f(n):
    if n == 0:
        return 3
    return n + f(n - 1)

print(f(3))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
nums = [9, 10, 1, 12, 13]
a = filter(lambda x: x > 4, nums)
b = map(lambda x: x - 4, a)
print(sum(b))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> $f(x) = 2x + 7$ and $g(x) = x^2 - 5$. Find $(g \circ f)(4)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">11</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company is replacing a large procedural payroll program with an object-oriented one. Discuss the advantages and disadvantages of this decision. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
