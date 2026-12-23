---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y1-15"
marks: 80
type: "paper"
markscheme: "Y1-15 Mark Scheme"
chapters: [20, 21, 22, 24, 25, 26, 27, 28]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y1-15"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y1-15 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y1-15 · University computer science, first year
> **University Year 1 examination · Paper 15**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y1-15 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y1-15 Paper.md", "code": "Y1-15", "mins": 120, "qs": [[1, 6], [2, 7], [3, 8], [4, 9], [5, 10], [6, 11], [7, 11], [8, 13], [9, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y1-15", "paper": "06 Exam Prep/Practice Papers/Y1-15 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y1-15", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y1-15 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y1-15 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y1-15 Mark Scheme.md", "code": "Y1-15", "marks": 80})
```

<span class="xq">1</span> This question is about **asymptotic analysis and recurrences**.

<span class="xp">(a)</span> What does this program print?
```python
count = 0
i = 1
while i <= 45:
    for j in range(i):
        count += 1
    i = i * 2
print(count)
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> To show that $3n^2 + 10n = O(n^2)$ with the constant $c = 5$, what is the smallest integer $n_0 \ge 1$ for which $3n^2 + 10n \le 5n^2$ for all $n \ge n_0$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find the critical exponent $\log_b a$ used in the master theorem for $T(n) = 27T(n/3) + f(n)$. Give 3 significant figures. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **counting and probability**.

<span class="xp">(a)</span> Passwords of length 3 are made from lower-case letters (26 symbols) and digits (10 symbols). Repeats are allowed. How many passwords contain at least one of digits? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A code uses 2 different symbols chosen from 12, and order matters. How many codes are there? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Items are placed in 20 boxes. What is the smallest number of items that guarantees that some box holds at least 4, however they are placed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **combinational and sequential logic**.

<span class="xp">(a)</span> A memory has 1024 words of 38 bits. A decoder selects one word line from the binary address. How many address bits does the decoder need? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Between two registers there are two logic paths. One has blocks with delays 300, 50, 480 ps in series, and the other has 140, 330 ps in series. The clock-to-Q delay is 35 ps and the setup time is 70 ps. What is the maximum clock frequency in GHz? (Give 3 significant figures.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A register bit has a write enable input WE and starts at 0. At 8 rising clock edges the inputs are D = 1, 1, 1, 0, 1, 1, 0, 1 and WE = 1, 0, 1, 1, 1, 0, 0, 1. Give its output after each edge, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **building a CPU**.

<span class="xp">(a)</span> A program executes 45% ALU instructions (1 cycle each), 45% loads and stores (5 cycles each) and 10% branches (3 cycles each). It executes 2 x 10^9 instructions on a 4 GHz processor. How many seconds does it take? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```text
addi x5, x0, 14
addi x6, x0, 12
sub x7, x5, x6
addi x5, x5, -9
sw x6, 4(x0)
lw x6, 4(x0)
addi x6, x5, -8
```
All registers start at 0. What value (in decimal) does x6 hold after this RISC-V program? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A single-cycle RISC-V processor executes `bne x5, x6, offset` at address 0x244, where the offset is -84 bytes. Register x5 holds 2 and x6 holds 3. What is the next value of the PC, in hex? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **balanced trees and heaps**.

<span class="xp">(a)</span> The keys 52, 55, 36, 35, 49, 27, 38, 17 are inserted in this order into an empty binary search tree with no balancing. What is the height of the tree, counted in edges (a single node has height 0)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> What is the smallest number of nodes that an AVL tree of height 7 can have? (Height is counted in edges, so one node has height 0.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The keys 31, 51, 12, 21, 25, 50, 77 are inserted in this order into an empty AVL tree, which is rebalanced after each insertion. List the keys of the final tree in level order (top to bottom, left to right), separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **proof and induction for algorithms**.

<span class="xp">(a)</span> What does this program print? An invariant will save you from tracing every step.
```python
q, rem = 0, 31
while rem >= 9:
    rem = rem - 9
    q = q + 1
print(q * 100 + rem)
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The sum of the first n odd numbers is $n^2$. Find $1 + 3 + 5 + \dots + 49$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Someone claims that $n^2 \le 13n + 13$ for every natural number n. Find the smallest n that is a counterexample. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Use Euclid's algorithm to find the greatest common divisor of 136 and 26. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **sorting in depth**.

<span class="xp">(a)</span> Least-significant-digit radix sort in base 10 is used on `[667, 337, 408, 788, 947, 664, 184, 912]`. Give the list after the second pass, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Radix sort is used on 20000 keys of 32 bits each, with 8 bits as one digit. Each pass takes n + b steps, where b is the number of different digit values. How many steps are needed in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
def partition(a):
    p, i = a[-1], 0
    for j in range(len(a) - 1):
        if a[j] <= p:
            a[i], a[j] = a[j], a[i]
            i += 1
    a[i], a[-1] = a[-1], a[i]
```
Give the list `a = [25, 59, 20, 8, 6, 43, 3, 1]` after `partition(a)`, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **memory, references and pointers**.

<span class="xp">(a)</span> The 32-bit value 0xA754AD03 is stored from address 0x264 on a big-endian machine. Which byte (two hex digits) is at address 0x264? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An array of 8-byte items starts at address 2720. What is the address of the item with index 49? (Indices start at 0.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A 2D array with 8 rows and 6 columns of 8-byte items is stored in column-major order from address 4456. What is the address of the item in row 1, column 2? (Indices start at 0.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
x = [[15], [7]]
y = x[:]
y[0].append(10)
y[1] = [9]
print(x)
```
What does this program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> 
```python
def f(p):
    p[0] = 4
    p = p + [1]

x = [2, 16]
f(x)
print(x)
```
What does this program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A designer wants to add a powerful new instruction that loads a value from memory and adds it to a register. Discuss the effect on a single-cycle processor's performance and design. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
