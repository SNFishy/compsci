---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y1-08"
marks: 80
type: "paper"
markscheme: "Y1-08 Mark Scheme"
chapters: [20, 21, 22, 23, 25, 26, 27, 28]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y1-08"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y1-08 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y1-08 · University computer science, first year
> **University Year 1 examination · Paper 8**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y1-08 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y1-08 Paper.md", "code": "Y1-08", "mins": 120, "qs": [[1, 5], [2, 7], [3, 7], [4, 7], [5, 10], [6, 12], [7, 13], [8, 13], [9, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y1-08", "paper": "06 Exam Prep/Practice Papers/Y1-08 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y1-08", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y1-08 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y1-08 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y1-08 Mark Scheme.md", "code": "Y1-08", "marks": 80})
```

<span class="xq">1</span> This question is about **asymptotic analysis and recurrences**.

<span class="xp">(a)</span> To show that $3n^2 + 34n = O(n^2)$ with the constant $c = 5$, what is the smallest integer $n_0 \ge 1$ for which $3n^2 + 34n \le 5n^2$ for all $n \ge n_0$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> $T(n) = 2T(n/2) + 1$ for $n > 1$, and $T(1) = 2$. Find $T(8)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **combinational and sequential logic**.

<span class="xp">(a)</span> A 3-to-8 decoder has the input 011. Write its outputs as 8 bits, with output 7 on the left and output 0 on the right. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Between two registers there are two logic paths. One has blocks with delays 150, 430, 100 ps in series, and the other has 280, 340 ps in series. The clock-to-Q delay is 40 ps and the setup time is 55 ps. What is the maximum clock frequency in GHz? (Give 3 significant figures.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In a 24-bit ripple-carry adder the first stage produces its carry out 60 ps after the inputs arrive. Every later stage produces its carry out 15 ps after its carry in is ready. How many picoseconds pass before the final carry out is ready? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **lists, amortisation and hash tables**.

<span class="xp">(a)</span> A hash table with linear probing has 128 slots and holds 102 keys. Knuth's estimate for an unsuccessful search is $\frac{1}{2}\left(1 + \frac{1}{(1-\alpha)^2}\right)$ probes. Work it out to 3 significant figures. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A binary counter starts at 0 and 1 is added 133 times. How many bit changes are there in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A dynamic array starts empty with capacity 4. When an append finds it full, its capacity is multiplied by 3. What is its capacity after 371 appends? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **memory, references and pointers**.

<span class="xp">(a)</span> Part of a memory is shown as address: contents. 0: 56, 16: 40, 24: 0, 40: 673, 56: 16. A program starts with the pointer 24 and loads a value from that address. It uses each loaded value as the next address. What value is loaded by load number 2? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 
```python
x = [[16], [4]]
y = list(x)
x[1][0] = 17
x.append([7])
print(y)
```
What does this program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An array of 4-byte items starts at address 3776. What is the address of the item with index 9? (Indices start at 0.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **sorting in depth**.

<span class="xp">(a)</span> 
```python
def partition(a):
    p, i = a[-1], 0
    for j in range(len(a) - 1):
        if a[j] <= p:
            a[i], a[j] = a[j], a[i]
            i += 1
    a[i], a[-1] = a[-1], a[i]
```
Give the list `a = [40, 41, 3, 44, 15, 31]` after `partition(a)`, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A comparison-based algorithm sorts 14 distinct items. Use a decision tree to find the smallest whole number of comparisons that the worst case can have according to this argument. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Counting sort is used on `[0, 3, 2, 0, 0, 0, 1, 0]`, whose keys are from 0 to 3. For each key from 0 to 3, give the index in the sorted output where its block starts (indices begin at 0). If a key does not occur, give the total number of smaller keys. Separate the values with commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **building a CPU**.

<span class="xp">(a)</span> The RISC-V R format is funct7 (7 bits), rs2 (5), rs1 (5), funct3 (3), rd (5), opcode (7), from bit 31 down to bit 0. For `and`, funct7 = 0000000, funct3 = 111 and opcode = 0110011. Encode `and x18, x28, x31` as 8 hex digits. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A single-cycle RISC-V processor executes `bne x5, x6, offset` at address 0x400, where the offset is -112 bytes. Register x5 holds 4 and x6 holds 2. What is the next value of the PC, in hex? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 90% of a program's running time is made 10 times faster. The rest does not change. What is the overall speedup, to 3 significant figures? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> In a single-cycle processor the instruction memory takes 150 ps, a register file read or write 110 ps, the ALU 110 ps and the data memory 260 ps. Other delays are ignored. What is the shortest clock period in picoseconds if the processor must support `add`, `lw`, `sw` and `beq`? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **counting and probability**.

<span class="xp">(a)</span> How many integers from 1 to 343 are divisible by 10 or by 4 (or both)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Passwords of length 4 are made from the letters a to f (6 symbols) and digits (10 symbols). Repeats are allowed. How many passwords contain at least one of digits? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In how many different ways can the letters of PEPPER be arranged? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 448 keys are stored in a hash table with 7 slots that uses chaining. What is the largest number k for which you can be certain that some slot holds at least k keys? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A team of 5 is chosen from 12 people. The order does not matter. How many teams are possible? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **proof and induction for algorithms**.

<span class="xp">(a)</span> What does this program print?
```python
def f(n):
    if n == 0:
        return 2
    return 3 * f(n - 1) + 1
print(f(4))
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Use $\sum_{i=1}^{n} i^2 = \frac{n(n+1)(2n+1)}{6}$ to find $1^2 + 2^2 + \dots + 23^2$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> What does this program print? An invariant will save you from tracing every step.
```python
x, e = 4, 11
result = 1
while e > 0:
    if e % 2 == 1:
        result = result * x
    x = x * x
    e = e // 2
print(result)
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> The value of n strictly decreases, so this loop stops. What does it print?
```python
n = 159
steps = 0
while n > 0:
    n = n - 3
    steps += 1
print(steps)
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Use Euclid's algorithm to find the greatest common divisor of 188 and 58. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A web service stores millions of session records and looks them up by a text identifier. Evaluate the use of a hash table for this job. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
