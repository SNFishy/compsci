---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "AP1-01"
marks: 100
type: "paper"
markscheme: "AP1-01 Mark Scheme"
chapters: [1, 2, 3, 4, 12, 13, 14, 17]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP1-01"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP1-01 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] AP1-01 · A-level Computer Science practice paper
> **A-level Paper 1 · Programming, data structures and algorithms · Paper 1**
> Time allowed: **2 hours 30 minutes** · Total: **100 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[AP1-01 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/AP1-01 Paper.md", "code": "AP1-01", "mins": 150, "qs": [[1, 6], [2, 6], [3, 6], [4, 8], [5, 8], [6, 11], [7, 12], [8, 12], [9, 12], [10, 13], [11, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "AP1-01", "paper": "06 Exam Prep/Practice Papers/AP1-01 Paper.md", "marks": 100, "mins": 150})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP1-01", "where": "paper", "marks": 100, "ms": "06 Exam Prep/Practice Papers/AP1-01 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/AP1-01 Paper.md", "ms": "06 Exam Prep/Practice Papers/AP1-01 Mark Scheme.md", "code": "AP1-01", "marks": 100})
```

<span class="xq">1</span> This question is about **searching, sorting and Big-O**.

<span class="xp">(a)</span> How many swaps does a bubble sort make in total to put `[26, 35, 37, 31, 5]` in ascending order? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A bubble sort puts `[1, 9, 32, 36, 54, 5, 37, 58]` in ascending order, working from left to right on each pass. Write the list after 2 complete passes. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **testing and software development**.

<span class="xp">(a)</span> A program accepts a number of tickets as a whole number from 15 to 90 inclusive. List the four boundary test values (each limit, and the value just outside it) in ascending order, separated by commas. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Trace this program.
```python
a = 29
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

<span class="xq">3</span> This question is about **models of computation**.

<span class="xp">(a)</span> A Mealy machine starts in S0.
```text
State transitions
State  Input  Next  Output
S0     0      S1    0
S0     1      S2    1
S1     0      S2    1
S1     1      S0    1
S2     0      S2    0
S2     1      S1    1
```
What output does it give for the input 010100? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A finite state machine starts in S0.
```text
State transitions
State  Input  Next
S0     0      S2
S0     1      S1
S1     0      S3
S1     1      S3
S2     0      S0
S2     1      S3
S3     0      S3
S3     1      S2
```
In which state is it after it has read the input 01000010 from left to right? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **object-oriented programming**.

<span class="xp">(a)</span> 
```python
class Acc:
    def __init__(self, bal):
        self.bal = bal
    def pay(self, n):
        self.bal = self.bal + n

p = Acc(36)
q = p
p.pay(23)
q.pay(-14)
print(p.bal, q.bal)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Characters in a game have one of 2 ways of moving, one of 5 weapons and one of 3 kinds of armour. If a separate subclass is written for every combination, how many subclasses are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```python
class P:
    def f(self, x): return x + 3
class Q(P):
    def f(self, x): return x * 5
class R(P):
    pass

for obj in [Q(), R(), Q(), Q()]:
    print(obj.f(9))
```

List the values output, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **searching, sorting and Big-O**.

<span class="xp">(a)</span> A binary search looks for 65 in `[24, 29, 30, 35, 52, 60, 65, 70, 75, 80, 86]`, using `mid = (lo + hi) // 2`. List the values it compares with 65, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> What does this program print?
```python
count = 0
for i in range(6):
    for j in range(2):
        count += 1
    count += 1
print(count)
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> An insertion sort puts `[64, 62, 10, 43, 24, 56, 15, 32]` in ascending order. It starts by treating the first item as sorted, and then inserts the second item, the third item, and so on. Write the whole list just after item number 3 has been inserted. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **functions, recursion and scope**.

<span class="xp">(a)</span> 
```text
procedure change(x : byVal, y : byRef)
    x = x + 6
    y = y * 4 + x
endprocedure

a = 14
b = 8
change(a, b)
print(a, b)
```

Give the values of a and b that are output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
def h(n):
    if n <= 1:
        return n
    return h(n - 3) + 1
```

How many calls of `h` are made in total when `h(12)` is evaluated, counting the first call? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```python
nums = [7, 4, 11, 5, 12]
a = map(lambda x: x * 5, nums)
b = filter(lambda x: x % 2 == 0, a)
print(sum(b))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
x = 2

def f(y):
    x = y * 5
    return x + 7

z = f(6)
print(x, z)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **data structures**.

<span class="xp">(a)</span> A linked list is held in this table, with the start pointer equal to 3.

| Index | Data | Next |
|---|---|---|
| 0 | Bee | 1 |
| 1 | Elk | 2 |
| 2 | Fox | null |
| 3 | Gnu | 4 |
| 4 | Dog | 0 |

A new item is placed at index 5 and must come straight after Elk. Give the new Next value of index 5 and then the new Next value of index 1, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A 2D array has 12 rows and 12 columns, with items of 4 bytes each, stored row by row from address 6200. Rows and columns are numbered from 0. What is the address of the item in row 9, column 8? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A hash table has positions 0 to 6. The hash function is key MOD 7, and collisions use linear probing (try the next position, going back to 0 after 6). The keys 88, 54, 96, 21, 77 are inserted in that order into an empty table. List the position of each key, in the same order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Find the dot product of $u = [0, 1, 9]$ and $v = [3, 5, 5]$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **programming fundamentals**.

<span class="xp">(a)</span> 
```python
a, b, c = 3, 12, 14
if a > b and b > c:
    print(a - c)
elif a + b > 15:
    print(a + b)
elif c > a or c > b:
    print(c * 2)
else:
    print(0)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> x = 9 and y = 4. Is this expression True or False?

`not (x > 6) or y <= 3 and x + y == 13` <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```python
x = 4
n = 0
while x < 161:
    x = x * 3 + 3
    n = n + 1
print(n, x)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
total = 0
for i in range(1, 12, 2):
    total = total + i
print(total)
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> 
```python
c = 0
for i in range(7):
    for j in range(i):
        c = c + 1
print(c)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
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
        super().__init__(w + 6)
        self.n = self.n + d

x = Box(9, 2)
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

p = Acc(44)
q = p
p.pay(7)
q.pay(-13)
print(p.bal, q.bal)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
class P:
    def f(self, x): return x + 2
class Q(P):
    def f(self, x): return x * 8
class R(P):
    pass

for obj in [R(), P(), R(), Q()]:
    print(obj.f(4))
```

List the values output, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
class A:
    def g(self): return 24
    def h(self): return self.g() * 5
class B(A):
    def g(self): return super().g() + 13

print(A().h(), B().h())
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">10</span> This question is about **trees, graphs and pathfinding**.

<span class="xp">(a)</span> The values 20, 93, 39, 43, 23, 29, 31, 15, 8 are inserted into an empty binary search tree in that order. List the values that are compared with 31 when the tree is searched for 31, starting at the root and ending with 31. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A binary tree has root D. In the tree, D has left child E and right child F; E has left child H and right child R; F has left child W. Give the in-order traversal. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An undirected graph has this adjacency list. A: B; B: A, C, D, E, F; C: B, F; D: B, F; E: B, F; F: B, C, D, E. Give the order in which a breadth-first traversal starting at F visits the vertices. Neighbours are taken in alphabetical order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> The values 30, 36, 85, 79, 53, 72 are inserted into an empty binary search tree in that order. Give the post-order traversal of the tree. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">11</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain how finite state machines, BNF and Turing machines differ in power, and what limits apply even to the most powerful of them. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
