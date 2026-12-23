---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "AP1-08"
marks: 100
type: "paper"
markscheme: "AP1-08 Mark Scheme"
chapters: [1, 2, 3, 4, 12, 13, 14, 17]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP1-08"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP1-08 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] AP1-08 · A-level Computer Science practice paper
> **A-level Paper 1 · Programming, data structures and algorithms · Paper 8**
> Time allowed: **2 hours 30 minutes** · Total: **100 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[AP1-08 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/AP1-08 Paper.md", "code": "AP1-08", "mins": 150, "qs": [[1, 5], [2, 6], [3, 9], [4, 9], [5, 10], [6, 10], [7, 11], [8, 11], [9, 11], [10, 12], [11, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "AP1-08", "paper": "06 Exam Prep/Practice Papers/AP1-08 Paper.md", "marks": 100, "mins": 150})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP1-08", "where": "paper", "marks": 100, "ms": "06 Exam Prep/Practice Papers/AP1-08 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/AP1-08 Paper.md", "ms": "06 Exam Prep/Practice Papers/AP1-08 Mark Scheme.md", "code": "AP1-08", "marks": 100})
```

<span class="xq">1</span> This question is about **searching, sorting and Big-O**.

<span class="xp">(a)</span> An algorithm has time complexity $O(n)$ and takes 14 ms for 2000 items. Assume that the time is exactly proportional to the function in the Big-O. How many milliseconds does it take for 8000 items? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A quick sort uses the first item of `[16, 5, 84, 24, 56, 41, 77, 85, 44]` as the pivot. The items smaller than the pivot are placed before it and the larger items after it, and each part keeps its original order. Write the list after this one partition step. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **testing and software development**.

<span class="xp">(a)</span> This program should add all the whole numbers from 3 to 15 inclusive, but it has a logic error.
```python
total = 0
i = 3
while i < 15:
    total = total + i
    i = i + 1
print(total)
```

By how much is the output too small? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A program accepts an age as a whole number from 4 to 34 inclusive. List the four boundary test values (each limit, and the value just outside it) in ascending order, separated by commas. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A subroutine asks 9 independent yes/no questions one after another. Testing one path takes 4 seconds. How many seconds would it take to test every path once? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **trees, graphs and pathfinding**.

<span class="xp">(a)</span> A simple undirected graph has 22 vertices and 218 edges, with no loops. It is stored as a full adjacency matrix that holds 1 for an edge and 0 for no edge. How many entries of the matrix are 0? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An undirected graph has this adjacency list. A: B, C, D; B: A, D, F; C: A, D; D: A, B, C, E, F; E: D; F: B, D. Give the order in which a depth-first traversal starting at D visits the vertices. Neighbours are taken in alphabetical order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A binary tree has root J. In the tree, J has left child N and right child E; N has left child D and right child H; E has left child G and right child L. Give the pre-order traversal. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **searching, sorting and Big-O**.

<span class="xp">(a)</span> How many swaps does a bubble sort make in total to put `[39, 22, 11, 25, 8, 6]` in ascending order? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An insertion sort puts `[63, 34, 24, 1, 57, 56]` in ascending order. It starts by treating the first item as sorted, and then inserts the second item, the third item, and so on. Write the whole list just after item number 4 has been inserted. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A binary search looks for 50 in `[10, 28, 36, 45, 47, 50, 54, 58, 67, 69, 70, 84, 91]`, using `mid = (lo + hi) // 2`. List the values it compares with 50, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **functions, recursion and scope**.

<span class="xp">(a)</span> $f(x) = 4x + 9$ and $g(x) = x^2 + 3$. Find $(g \circ f)(3)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 
```python
def f(n):
    if n == 0:
        return 2
    return 3 * f(n - 1) + 1

print(f(5))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
def h(n):
    if n <= 1:
        return n
    return h(n - 2) + 1
```

How many calls of `h` are made in total when `h(6)` is evaluated, counting the first call? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 
```python
nums = [13, 1, 5, 2, 14]
a = map(lambda x: x * 5, nums)
b = filter(lambda x: x % 2 == 0, a)
print(sum(b))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **trees, graphs and pathfinding**.

<span class="xp">(a)</span> The values 48, 49, 68, 93, 46, 43, 37, 83 are inserted into an empty binary search tree in that order. List the values that are compared with 83 when the tree is searched for 83, starting at the root and ending with 83. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A binary tree has root J. In the tree, J has left child S and right child T; S has left child P and right child C; T has left child A and right child E. Give the post-order traversal. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A graph has these undirected edges with weights: A-B 6, A-C 7, A-D 3, A-E 13, B-D 15, B-E 1, C-E 6, D-E 2. Use Dijkstra's algorithm to find the length of the shortest path from A to E. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **data structures**.

<span class="xp">(a)</span> A linked list is held in this table, with the start pointer equal to 3.

| Index | Data | Next |
|---|---|---|
| 0 | Yak | 2 |
| 1 | Owl | 0 |
| 2 | Gnu | 4 |
| 3 | Hen | 1 |
| 4 | Ant | null |

A new item is placed at index 5 and must come straight after Gnu. Give the new Next value of index 5 and then the new Next value of index 2, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A circular queue is held in an array with positions 0 to 6. The front item is at position 3 and the queue holds 5 items. Then 1 item is enqueued and 3 items are dequeued. Give the position of the front item and the position of the rear item afterwards, in that order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the dot product of $u = [2, -1]$ and $v = [2, 6]$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Evaluate the reverse Polish expression `6 4 * 1 - 1 +`. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **object-oriented programming**.

<span class="xp">(a)</span> 
```python
class Acc:
    def __init__(self, bal):
        self.bal = bal
    def pay(self, n):
        self.bal = self.bal + n

p = Acc(74)
q = p
p.pay(14)
q.pay(-11)
print(p.bal, q.bal)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
class P:
    def f(self, x): return x + 9
class Q(P):
    def f(self, x): return x * 4
class R(P):
    pass

for obj in [P(), R(), Q(), Q()]:
    print(obj.f(3))
```

List the values output, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
class Shape:
    def __init__(self, w):
        self.w = w
        self.n = 1
class Box(Shape):
    def __init__(self, w, d):
        super().__init__(w + 5)
        self.n = self.n + d

x = Box(13, 3)
print(x.w * x.n)
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Characters in a game have one of 2 ways of moving, one of 5 weapons and one of 4 kinds of armour. With composition there is one class for each option and a single `Character` class that holds one of each. How many classes are needed in total? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question is about **programming fundamentals**.

<span class="xp">(a)</span> 
```python
total = 0
for i in range(5, 14, 2):
    total = total + 10 - i
print(total)
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
w = "PROCESSOR"
print(w[2:5])
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A journey is recorded as 440 minutes. Using DIV and MOD with 60, give the number of whole hours and the minutes left over, in that order, separated by a comma. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 
```python
a, b, c = 14, 13, 11
if a > b and b > c:
    print(a - c)
elif a + b > 21:
    print(a + b)
elif c > a or c > b:
    print(c * 2)
else:
    print(0)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> 
```python
c = 0
for i in range(9):
    for j in range(6):
        c = c + 1
print(c)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">10</span> This question is about **models of computation**.

<span class="xp">(a)</span> A Mealy machine starts in S0.
```text
State transitions
State  Input  Next  Output
S0     0      S1    0
S0     1      S1    1
S1     0      S0    0
S1     1      S1    1
```
What output does it give for the input 00010? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A finite state machine starts in S0.
```text
State transitions
State  Input  Next
S0     0      S1
S0     1      S2
S1     0      S1
S1     1      S0
S2     0      S2
S2     1      S0
```
In which state is it after it has read the input 00100111 from left to right? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An alphabet has 4 symbols. How many different strings of length exactly 5 can be given to a machine with this alphabet? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A Turing machine starts in state S0 with its head on the leftmost symbol. B means a blank cell, and it stops in state Halt.
```text
Rules
State  Read  New   Write  Move
S0     0     S0    1      R
S0     1     S0    0      R
S0     B     Halt  1      R
```
The tape holds 111 with blanks on both sides. What is on the tape when the machine stops? Leave out the blanks. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">11</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A hospital stores details of patients waiting in an emergency department. Discuss which data structures would be suitable for the patients' details and for the order in which they are seen. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
