---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "AP1-02"
marks: 100
type: "paper"
markscheme: "AP1-02 Mark Scheme"
chapters: [1, 2, 3, 4, 12, 13, 14, 17]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP1-02"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP1-02 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] AP1-02 · A-level Computer Science practice paper
> **A-level Paper 1 · Programming, data structures and algorithms · Paper 2**
> Time allowed: **2 hours 30 minutes** · Total: **100 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[AP1-02 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/AP1-02 Paper.md", "code": "AP1-02", "mins": 150, "qs": [[1, 7], [2, 8], [3, 9], [4, 10], [5, 11], [6, 11], [7, 12], [8, 13], [9, 13], [10, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "AP1-02", "paper": "06 Exam Prep/Practice Papers/AP1-02 Paper.md", "marks": 100, "mins": 150})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP1-02", "where": "paper", "marks": 100, "ms": "06 Exam Prep/Practice Papers/AP1-02 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/AP1-02 Paper.md", "ms": "06 Exam Prep/Practice Papers/AP1-02 Mark Scheme.md", "code": "AP1-02", "marks": 100})
```

<span class="xq">1</span> This question is about **data structures**.

<span class="xp">(a)</span> Find the dot product of $u = [2, 4]$ and $v = [3, 1]$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Evaluate the reverse Polish expression `8 2 + 3 *`. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> These operations are carried out on an empty stack: `push(37), push(34), push(24), pop(), push(12), push(22), pop(), push(25)`. List the items left, from the bottom to the top, separated by commas. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **object-oriented programming**.

<span class="xp">(a)</span> Characters in a game have one of 3 ways of moving, one of 4 weapons and one of 2 kinds of armour. If a separate subclass is written for every combination, how many subclasses are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 
```python
class Acc:
    def __init__(self, bal):
        self.bal = bal
    def pay(self, n):
        self.bal = self.bal + n

p = Acc(59)
q = Acc(43)
p.pay(9)
q.pay(-19)
print(p.bal, q.bal)
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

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

x = Box(7, 8)
print(x.w * x.n)
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **trees, graphs and pathfinding**.

<span class="xp">(a)</span> The values 75, 94, 59, 26, 68, 76 are inserted into an empty binary search tree in that order. Give the post-order traversal of the tree. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> In an A* search the open vertices are U (g = 12, h = 2), V (g = 6, h = 12), P (g = 4, h = 1), S (g = 13, h = 3). Which vertex is expanded next? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> The values 57, 11, 9, 20, 80, 55, 88 are inserted into an empty binary search tree in that order. List the values that are compared with 20 when the tree is searched for 20, starting at the root and ending with 20. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **models of computation**.

<span class="xp">(a)</span> A finite state machine starts in S0.
```text
State transitions
State  Input  Next
S0     0      S0
S0     1      S2
S1     0      S2
S1     1      S1
S2     0      S1
S2     1      S3
S3     0      S0
S3     1      S1
```
In which state is it after it has read the input 101011 from left to right? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A finite state machine has 10 states and an alphabet of 5 symbols. How many rows does its complete state transition table need, with one row for each pair of state and input symbol? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A Turing machine starts in state S0 with its head on the leftmost symbol. B means a blank cell, and it stops in state Halt.
```text
Rules
State  Read  New   Write  Move
S0     0     S0    0      R
S0     1     S0    1      R
S0     B     S1    B      L
S1     1     S1    0      L
S1     0     Halt  1      L
```
The tape holds 010000 with blanks on both sides. What is on the tape when the machine stops? Leave out the blanks. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> How many of these strings are matched in full by the regular expression `x+y?`? yxyx, yx, xxy, yyyy, yy, yxxy, yyyx, xx <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **functions, recursion and scope**.

<span class="xp">(a)</span> 
```text
procedure change(x : byRef, y : byRef)
    x = x + 8
    y = y * 3 + x
endprocedure

a = 2
b = 7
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
def g(a, b):
    if b == 0:
        return 0
    if b % 2 == 1:
        return a + g(a * 2, b // 2)
    return g(a * 2, b // 2)

print(g(10, 7))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
nums = [8, 1, 6, 5, 2]
a = map(lambda x: x * 2, nums)
b = filter(lambda x: x % 2 == 0, a)
print(sum(b))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **programming fundamentals**.

<span class="xp">(a)</span> A journey is recorded as 217 minutes. Using DIV and MOD with 60, give the number of whole hours and the minutes left over, in that order, separated by a comma. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 
```python
a, b, c = 5, 9, 19
if a > b and b > c:
    print(a - c)
elif a + b > 17:
    print(a + b)
elif c > a or c > b:
    print(c * 2)
else:
    print(0)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```python
total = 0
for i in range(3, 8, 1):
    total = total + i % 3
print(total)
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> x = 3 and y = 8. Is this expression True or False?

`y <= 7 and x + y == 11 or x > 8` <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> 
```python
w = "INTERNET"
print(w[0:4])
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **trees, graphs and pathfinding**.

<span class="xp">(a)</span> A simple undirected graph has 29 vertices and 359 edges, with no loops. It is stored as a full adjacency matrix that holds 1 for an edge and 0 for no edge. How many entries of the matrix are 0? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The values 55, 17, 74, 47, 65, 23, 43 are inserted into an empty binary search tree in that order. Give the pre-order traversal of the tree. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An undirected graph has this adjacency list. A: B, D; B: A, C, F; C: B, D, E; D: A, C, E; E: C, D, F; F: B, E. Give the order in which a depth-first traversal starting at A visits the vertices. Neighbours are taken in alphabetical order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> In an A* search the open vertices are Q (g = 11, h = 4), T (g = 7, h = 12), U (g = 14, h = 1), R (g = 4, h = 5). Which vertex is expanded next? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **testing and software development**.

<span class="xp">(a)</span> A program accepts an age as a whole number from 33 to 49 inclusive. List the four boundary test values (each limit, and the value just outside it) in ascending order, separated by commas. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Trace this program.
```python
a = [26, 28, 12, 5, 15, 39]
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

<span class="xp">(c)</span> Trace this program.
```python
a = 39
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

<span class="xp">(d)</span> This program should add all the whole numbers from 3 to 14 inclusive, but it has a logic error.
```python
total = 0
i = 3
while i < 14:
    total = total + i
    i = i + 1
print(total)
```

By how much is the output too small? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A subroutine contains 3 independent IF...ELSE statements, one after another and none nested. How many different paths are there through it? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question is about **searching, sorting and Big-O**.

<span class="xp">(a)</span> Merge sort merges the sorted lists `[15, 37, 69, 76]` and `[30, 40, 55, 73]` by comparing the front items. When one list is empty, the rest of the other is copied without comparing. How many comparisons are made? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> What is the greatest number of items that a binary search can compare with the target in a sorted list of 26,732 items? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A bubble sort puts `[40, 14, 7, 5, 8, 52, 23]` in ascending order, working from left to right on each pass. Write the list after 2 complete passes. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A quick sort uses the first item of `[78, 38, 72, 29, 85, 84, 57]` as the pivot. The items smaller than the pivot are placed before it and the larger items after it, and each part keeps its original order. Write the list after this one partition step. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> An algorithm has time complexity $O(n)$ and takes 2 ms for 500 items. Assume that the time is exactly proportional to the function in the Big-O. How many milliseconds does it take for 2000 items? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">10</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company stores 2 million customer records in an unsorted array and searches it thousands of times a day by customer number. Discuss whether it should sort the array and use a binary search. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
