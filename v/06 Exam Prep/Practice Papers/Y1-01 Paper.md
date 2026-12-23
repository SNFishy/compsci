---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y1-01"
marks: 80
type: "paper"
markscheme: "Y1-01 Mark Scheme"
chapters: [19, 20, 21, 22, 23, 26, 28]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y1-01"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y1-01 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y1-01 · University computer science, first year
> **University Year 1 examination · Paper 1**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y1-01 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y1-01 Paper.md", "code": "Y1-01", "mins": 120, "qs": [[1, 6], [2, 9], [3, 9], [4, 11], [5, 12], [6, 13], [7, 14], [8, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y1-01", "paper": "06 Exam Prep/Practice Papers/Y1-01 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y1-01", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y1-01 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y1-01 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y1-01 Mark Scheme.md", "code": "Y1-01", "marks": 80})
```

<span class="xq">1</span> This question is about **lists, amortisation and hash tables**.

<span class="xp">(a)</span> An array starts empty with 10 slots. When an append finds it full, it is copied into a new array with 10 more slots. How many item copies are made in total during 134 appends? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A hash table has 13 slots numbered from 0, uses h(k) = k mod 13 and handles collisions with linear probing (the next slot, wrapping round). The keys 63, 58, 23, 17, 88, 80, 43, 36, 60, 97, 70 are inserted in that order into an empty table. How many slots are looked at in a successful search for 70, including the slot where it is found? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **asymptotic analysis and recurrences**.

<span class="xp">(a)</span> What does this program print?
```python
count = 0
for i in range(1, 25):
    for j in range(24 // i):
        count += 1
print(count)
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> In the recursion tree of $T(n) = 5T(n/4) + n$ with $n = 64$, the root is level 0. What is the total work done on level 2, outside the recursive calls? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> $T(n) = T(n/2) + n$ for $n > 1$, and $T(1) = 2$. Find $T(16)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **memory, references and pointers**.

<span class="xp">(a)</span> A 2D array with 4 rows and 5 columns of 2-byte items is stored in row-major order from address 4072. What is the address of the item in row 1, column 3? (Indices start at 0.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An array of 8-byte items starts at address 4200. What is the address of the item with index 10? (Indices start at 0.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A record has fields of 1, 8, 2, 1, 4 bytes in this order. Each field starts at a multiple of its own size, and the total size is rounded up to a multiple of the largest field. What is the size of the record in bytes? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **logic, sets and relations**.

<span class="xp">(a)</span> $A = \{2, 6, 7, 9\}$, $B = \{1, 3, 5, 6, 8\}$ and $C = \{1, 4, 7, 12\}$. List the members of $(A \setminus B) \cup (B \setminus A)$ in ascending order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> R is the relation {(1, 3), (2, 4), (3, 2), (5, 2), (5, 4)} on the integers from 1 to 5. How many pairs are in its transitive closure? Count pairs such as (1, 1) if they are in it. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> $\lvert A \rvert = 58$, $\lvert B \rvert = 41$ and $\lvert A \cap B \rvert = 13$. Find $\lvert A \cup B \rvert$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> The truth table of $(Q \rightarrow P) \rightarrow R$ has 8 rows. In how many of them is the formula true? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **counting and probability**.

<span class="xp">(a)</span> 4% of parts are faulty. A check flags 99% of those that are faulty and 1% of those that are not. One of the parts is flagged. What is the probability that it is faulty? Give a decimal to 3 significant figures. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> How many bit strings of length 8 contain exactly 4 ones? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> In how many different ways can the letters of COOKIE be arranged? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> How many integers from 1 to 333 are divisible by 2 or by 9 (or both)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **proof and induction for algorithms**.

<span class="xp">(a)</span> What does this program print?
```python
def f(n):
    if n == 0:
        return 2
    return 2 * f(n - 1) + 4
print(f(5))
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The value of n strictly decreases, so this loop stops. What does it print?
```python
n = 45
steps = 0
while n > 0:
    n = n - 3
    steps += 1
print(steps)
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> What does this program print? An invariant will save you from tracing every step.
```python
q, rem = 0, 70
while rem >= 7:
    rem = rem - 7
    q = q + 1
print(q * 100 + rem)
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Use a formula to find $1 + 2 + 3 + \dots + 23$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Someone claims that $n^2 \le 25n + 25$ for every natural number n. Find the smallest n that is a counterexample. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **building a CPU**.

<span class="xp">(a)</span> In a single-cycle processor the instruction memory takes 230 ps, a register file read or write 90 ps, the ALU 170 ps and the data memory 200 ps. Other delays are ignored. What is the shortest clock period in picoseconds if the processor must support `add`, `lw`, `sw` and `beq`? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A single-cycle RISC-V processor executes `bne x5, x6, offset` at address 0x110, where the offset is 16 bytes. Register x5 holds 3 and x6 holds 3. What is the next value of the PC, in hex? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The RISC-V I format is immediate (12 bits), rs1 (5), funct3 (3), rd (5), opcode (7), from bit 31 down to bit 0. What is the immediate as a signed decimal number in the I format instruction 0xA75B6593? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 60% of a program's running time is made 16 times faster. The rest does not change. What is the overall speedup, to 3 significant figures? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> In a single-cycle processor the instruction memory takes 240 ps, a register file read or write 80 ps, the ALU 250 ps and the data memory 200 ps. Other delays are ignored. The clock period is set by `lw`. How many picoseconds of each cycle are wasted when `beq` runs? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain how CPython manages the memory of objects, and evaluate this against freeing memory by hand. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
