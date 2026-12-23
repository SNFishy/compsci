---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y1-04"
marks: 80
type: "paper"
markscheme: "Y1-04 Mark Scheme"
chapters: [19, 20, 21, 22, 24, 25, 26, 27, 28]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y1-04"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y1-04 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y1-04 · University computer science, first year
> **University Year 1 examination · Paper 4**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y1-04 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y1-04 Paper.md", "code": "Y1-04", "mins": 120, "qs": [[1, 4], [2, 6], [3, 6], [4, 6], [5, 8], [6, 9], [7, 11], [8, 12], [9, 12], [10, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y1-04", "paper": "06 Exam Prep/Practice Papers/Y1-04 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y1-04", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y1-04 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y1-04 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y1-04 Mark Scheme.md", "code": "Y1-04", "marks": 80})
```

<span class="xq">1</span> This question is about **balanced trees and heaps**.

<span class="xp">(a)</span> The list `[57, 4, 44, 22, 48, 15, 34]` is turned into a min-heap by the bottom-up method: sift down each index from 2 to 0, always swapping with the smaller child. Give the final list, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **logic, sets and relations**.

<span class="xp">(a)</span> $A = \{3, 4, 5, 8, 12\}$, $B = \{1, 3, 8, 10, 11\}$ and $C = \{2, 4, 7, 8, 9, 12\}$. List the members of $(A \cup B) \setminus C$ in ascending order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> On the set of integers from 0 to 40, let a R b when a - b is a multiple of 8. How many equivalence classes does R have? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> The truth table of $R \rightarrow (P \leftrightarrow Q)$ has 8 rows. In how many of them is the formula true? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **combinational and sequential logic**.

<span class="xp">(a)</span> A finite state machine has 273 states, and each state is stored as a different binary number. What is the smallest number of flip-flops that can hold the state? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A circuit must choose one of 16 words of 1 bit each. It is built only from 1-bit 2-to-1 multiplexers arranged as a tree for each bit. How many 2-to-1 multiplexers are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A memory has 1024 words of 31 bits. A decoder selects one word line from the binary address. How many address bits does the decoder need? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **asymptotic analysis and recurrences**.

<span class="xp">(a)</span> In the recursion tree of $T(n) = 5T(n/2) + n$, the root is level 0. How many nodes are on level 2? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> What does this program print?
```python
count = 0
for i in range(1, 23):
    for j in range(22 // i):
        count += 1
print(count)
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> To show that $3n + 24 = O(n)$ with the constant $c = 4$, you need $3n + 24 \le 4n$ for all $n \ge n_0$. What is the smallest integer $n_0$ that works? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **proof and induction for algorithms**.

<span class="xp">(a)</span> Use $\sum_{i=1}^{n} i^2 = \frac{n(n+1)(2n+1)}{6}$ to find $1^2 + 2^2 + \dots + 9^2$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Use Euclid's algorithm to find the greatest common divisor of 156 and 21. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> What does this program print?
```python
def f(n):
    if n == 0:
        return 0
    return 3 * f(n - 1) + 5
print(f(5))
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **counting and probability**.

<span class="xp">(a)</span> Passwords of length 4 are made from lower-case letters (26 symbols) and digits (10 symbols). Repeats are allowed. How many passwords contain at least one of digits? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 0.5% of emails are spam. A check flags 98% of those that are spam and 5% of those that are not. One of the emails is flagged. What is the probability that it is spam? Give a decimal to 3 significant figures. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> How many 2-element subsets does a set of 9 elements have? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **building a CPU**.

<span class="xp">(a)</span> A program executes 50% ALU instructions (1 cycle each), 20% loads and stores (5 cycles each) and 30% branches (4 cycles each). What is its average CPI? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The RISC-V I format is immediate (12 bits), rs1 (5), funct3 (3), rd (5), opcode (7), from bit 31 down to bit 0. What is the destination register number rd in the I format instruction 0x171A7993? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 20% of a program's running time is made 2 times faster. The rest does not change. What is the overall speedup, to 3 significant figures? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> In a single-cycle processor the instruction memory takes 230 ps, a register file read or write 90 ps, the ALU 230 ps and the data memory 320 ps. Other delays are ignored. The clock period is set by `lw`. How many picoseconds of each cycle are wasted when `beq` runs? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **sorting in depth**.

<span class="xp">(a)</span> The sorted lists `[10, 13, 35, 36, 42]` and `[12, 21, 40, 48, 49]` are merged by repeatedly comparing the two front items and moving the smaller one to the output. When one list is empty, the rest of the other is copied without comparisons. How many comparisons are made? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Counting sort is used on `[0, 1, 1, 0, 4, 1, 3, 1, 2, 4, 2, 1, 4]`, whose keys are from 0 to 5. For each key from 0 to 5, give the index in the sorted output where its block starts (indices begin at 0). If a key does not occur, give the total number of smaller keys. Separate the values with commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Radix sort is used on 1000 keys of 24 bits each, with 8 bits as one digit. Each pass takes n + b steps, where b is the number of different digit values. How many steps are needed in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> The sorted lists `[10, 24, 26, 33, 46]` and `[6, 17, 27]` are merged by repeatedly comparing the two front items and moving the smaller one to the output. When one list is empty, the rest of the other is copied without comparisons. How many comparisons are made? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question is about **memory, references and pointers**.

<span class="xp">(a)</span> 
```python
x = [11]
y = x
x = x + [8]
y.append(4)
print(x, y)
```
What does this program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An array of 2-byte items starts at address 3896. Which index has the item at address 3978? (Indices start at 0.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```python
def f(p):
    p.append(11)
    p = [7]

x = [15, 2]
f(x)
print(x)
```
What does this program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A record has fields of 2, 4, 4, 1, 8 bytes in this order. Each field starts at a multiple of its own size, and the total size is rounded up to a multiple of the largest field. What is the size of the record in bytes? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">10</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain how CPython manages the memory of objects, and evaluate this against freeing memory by hand. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
