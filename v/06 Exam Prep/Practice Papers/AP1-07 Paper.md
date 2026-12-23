---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "AP1-07"
marks: 100
type: "paper"
markscheme: "AP1-07 Mark Scheme"
chapters: [1, 2, 3, 4, 12, 13, 14, 17]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP1-07"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP1-07 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] AP1-07 · A-level Computer Science practice paper
> **A-level Paper 1 · Programming, data structures and algorithms · Paper 7**
> Time allowed: **2 hours 30 minutes** · Total: **100 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[AP1-07 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/AP1-07 Paper.md", "code": "AP1-07", "mins": 150, "qs": [[1, 6], [2, 8], [3, 9], [4, 9], [5, 9], [6, 10], [7, 10], [8, 11], [9, 11], [10, 11], [11, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "AP1-07", "paper": "06 Exam Prep/Practice Papers/AP1-07 Paper.md", "marks": 100, "mins": 150})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP1-07", "where": "paper", "marks": 100, "ms": "06 Exam Prep/Practice Papers/AP1-07 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/AP1-07 Paper.md", "ms": "06 Exam Prep/Practice Papers/AP1-07 Mark Scheme.md", "code": "AP1-07", "marks": 100})
```

<span class="xq">1</span> This question is about **testing and software development**.

<span class="xp">(a)</span> A subroutine asks 8 independent yes/no questions one after another. Testing one path takes 4 seconds. How many seconds would it take to test every path once? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A program accepts a speed setting as a whole number from 11 to 87 inclusive. List the four boundary test values (each limit, and the value just outside it) in ascending order, separated by commas. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> This program should add all the whole numbers from 2 to 13 inclusive, but it has a logic error.
```python
total = 0
i = 2
while i < 13:
    total = total + i
    i = i + 1
print(total)
```

By how much is the output too small? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **searching, sorting and Big-O**.

<span class="xp">(a)</span> A quick sort uses the first item of `[57, 59, 62, 76, 27, 40, 13, 26]` as the pivot. The items smaller than the pivot are placed before it and the larger items after it, and each part keeps its original order. Write the list after this one partition step. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> What is the greatest number of items that a binary search can compare with the target in a sorted list of 5,261 items? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Merge sort merges the sorted lists `[2, 29, 63, 67]` and `[5, 45, 57, 73]` by comparing the front items. When one list is empty, the rest of the other is copied without comparing. How many comparisons are made? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **testing and software development**.

<span class="xp">(a)</span> Trace this program.
```python
a = [21, 24, 38, 16, 3, 36]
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

<span class="xp">(b)</span> A subroutine asks 5 independent yes/no questions one after another. Testing one path takes 4 seconds. How many seconds would it take to test every path once? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A program accepts a number of tickets as a whole number from 0 to 87 inclusive. List the four boundary test values (each limit, and the value just outside it) in ascending order, separated by commas. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> This program should add all the whole numbers from 3 to 16 inclusive, but it has a logic error.
```python
total = 0
i = 3
while i < 16:
    total = total + i
    i = i + 1
print(total)
```

By how much is the output too small? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **programming fundamentals**.

<span class="xp">(a)</span> x = 2 and y = 6. Is this expression True or False?

`not (x != y) or x + y == 9 and y <= 9` <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 
```python
total = 0
for i in range(1, 5, 1):
    total = total + i
print(total)
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
n = 4142
print(n // 1000 + n % 10)
```

What is output? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A plank is recorded as 51 inches. Using DIV and MOD with 12, give the number of whole feet and the inches left over, in that order, separated by a comma. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **trees, graphs and pathfinding**.

<span class="xp">(a)</span> In an A* search the open vertices are Q (g = 11, h = 4), V (g = 11, h = 5), P (g = 11, h = 9), T (g = 4, h = 13). Which vertex is expanded next? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The values 74, 45, 10, 87, 9, 13, 80, 35 are inserted into an empty binary search tree in that order. List the values that are compared with 9 when the tree is searched for 9, starting at the root and ending with 9. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A graph has these undirected edges with weights: A-B 2, A-C 10, A-D 9, A-F 10, B-C 10, C-D 2, C-E 15, D-E 12, E-F 12. Use Dijkstra's algorithm to find the length of the shortest path from A to E. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **models of computation**.

<span class="xp">(a)</span> A Mealy machine starts in S0.
```text
State transitions
State  Input  Next  Output
S0     0      S1    0
S0     1      S0    0
S1     0      S2    1
S1     1      S1    0
S2     0      S2    1
S2     1      S0    1
```
What output does it give for the input 100100? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A Turing machine starts in state S0 with its head on the leftmost symbol. B means a blank cell, and it stops in state Halt.
```text
Rules
State  Read  New   Write  Move
S0     0     S0    0      R
S0     1     S0    1      R
S0     B     S1    B      L
S1     1     S1    0      L
S1     0     Halt  1      L
```
The tape holds 010011 with blanks on both sides. What is on the tape when the machine stops? Leave out the blanks. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A finite state machine starts in S0.
```text
State transitions
State  Input  Next
S0     0      S0
S0     1      S1
S1     0      S2
S1     1      S0
S2     0      S1
S2     1      S1
```
In which state is it after it has read the input 001100 from left to right? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **data structures**.

<span class="xp">(a)</span> A linked list is held in this table, with the start pointer equal to 3.

| Index | Data | Next |
|---|---|---|
| 0 | Hen | 1 |
| 1 | Fox | 2 |
| 2 | Pig | 4 |
| 3 | Bee | 0 |
| 4 | Ant | null |

A new item is placed at index 5 and must come straight after Bee. Give the new Next value of index 5 and then the new Next value of index 3, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A hash table has positions 0 to 12. The hash function is key MOD 13, and collisions use linear probing (try the next position, going back to 0 after 12). The keys 22, 98, 33, 85, 55 are inserted in that order into an empty table. List the position of each key, in the same order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Evaluate the reverse Polish expression `9 1 7 + *`. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **object-oriented programming**.

<span class="xp">(a)</span> 
```python
class A:
    def g(self): return 16
    def h(self): return self.g() * 5
class B(A):
    def g(self): return 13

print(A().h(), B().h())
```

Give the two values output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Characters in a game have one of 4 ways of moving, one of 4 weapons and one of 4 kinds of armour. With composition there is one class for each option and a single `Character` class that holds one of each. How many classes are needed in total? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```python
class Shape:
    def __init__(self, w):
        self.w = w
        self.n = 1
class Box(Shape):
    def __init__(self, w, d):
        super().__init__(w + 2)
        self.n = self.n + d

x = Box(10, 9)
print(x.w * x.n)
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
class P:
    def f(self, x): return x + 2
class Q(P):
    def f(self, x): return x * 7
class R(P):
    pass

for obj in [R(), P(), P(), P()]:
    print(obj.f(6))
```

List the values output, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question is about **functions, recursion and scope**.

<span class="xp">(a)</span> 
```python
def h(n):
    if n <= 1:
        return n
    return h(n - 2) + 1
```

How many calls of `h` are made in total when `h(14)` is evaluated, counting the first call? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 
```python
def f(n):
    if n == 0:
        return 5
    return 2 * f(n - 1) + 1

print(f(4))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```text
procedure change(x : byVal, y : byRef)
    x = x + 1
    y = y * 2 + x
endprocedure

a = 15
b = 2
change(a, b)
print(a, b)
```

Give the values of a and b that are output, in order, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
nums = [9, 10, 14, 3, 2]
a = filter(lambda x: x > 9, nums)
b = map(lambda x: x - 9, a)
print(sum(b))
```

What is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">10</span> This question is about **searching, sorting and Big-O**.

<span class="xp">(a)</span> An insertion sort puts `[55, 36, 69, 37, 24, 31, 46]` in ascending order. It starts by treating the first item as sorted, and then inserts the second item, the third item, and so on. Write the whole list just after item number 5 has been inserted. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> What does this program print?
```python
count = 0
n = 507
while n > 1:
    n = n // 2
    count += 1
print(count)
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> An algorithm has time complexity $O(n^3)$ and takes 25 ms for 500 items. Assume that the time is exactly proportional to the function in the Big-O. How many milliseconds does it take for 2000 items? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> What is the greatest number of items that a binary search can compare with the target in a sorted list of 10,000 items? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A bubble sort puts `[5, 59, 23, 30, 6, 45, 12, 40]` in ascending order, working from left to right on each pass. Write the list after 1 complete pass. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">11</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company stores 2 million customer records in an unsorted array and searches it thousands of times a day by customer number. Discuss whether it should sort the array and use a binary search. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
