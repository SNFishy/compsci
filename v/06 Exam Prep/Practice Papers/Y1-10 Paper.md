---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y1-10"
marks: 80
type: "paper"
markscheme: "Y1-10 Mark Scheme"
chapters: [19, 20, 21, 22, 23, 25, 26, 28]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y1-10"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y1-10 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y1-10 · University computer science, first year
> **University Year 1 examination · Paper 10**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y1-10 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y1-10 Paper.md", "code": "Y1-10", "mins": 120, "qs": [[1, 6], [2, 9], [3, 9], [4, 10], [5, 10], [6, 10], [7, 10], [8, 11], [9, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y1-10", "paper": "06 Exam Prep/Practice Papers/Y1-10 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y1-10", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y1-10 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y1-10 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y1-10 Mark Scheme.md", "code": "Y1-10", "marks": 80})
```

<span class="xq">1</span> This question is about **logic, sets and relations**.

<span class="xp">(a)</span> $\lvert A \rvert = 58$, $\lvert B \rvert = 20$ and $\lvert A \cap B \rvert = 8$. Find $\lvert A \cup B \rvert$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> On the set of integers from 0 to 39, let a R b when a - b is a multiple of 9. List the equivalence class of 35 in ascending order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> $A = \{5, 7, 10, 11\}$, $B = \{4, 6, 8, 11, 12\}$ and $C = \{1, 2, 7, 12\}$. List the members of $(A \cup B) \cap C$ in ascending order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **asymptotic analysis and recurrences**.

<span class="xp">(a)</span> In the recursion tree of $T(n) = 3T(n/4) + n$, the root is level 0. How many nodes are on level 4? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> $T(n) = 4T(n/2) + n^2$ for $n > 1$, and $T(1) = 5$. Find $T(16)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> To show that $n + 54 = O(n)$ with the constant $c = 4$, you need $n + 54 \le 4n$ for all $n \ge n_0$. What is the smallest integer $n_0$ that works? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> What does this program print?
```python
count = 0
i = 1
while i <= 800:
    for j in range(i):
        count += 1
    i = i * 2
print(count)
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **lists, amortisation and hash tables**.

<span class="xp">(a)</span> A hash table has 10 slots numbered from 0, uses h(k) = k mod 10 and handles collisions with linear probing (the next slot, wrapping round). The keys 79, 96, 15, 85, 75, 35, 19 are inserted in that order into an empty table. List the numbers of the empty slots in ascending order. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A hash table with open addressing has 200 slots and holds 160 keys. Use the uniform hashing bound $1/(1-\alpha)$ to find the greatest expected number of probes in an unsuccessful search, to 3 significant figures. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A hash table with chaining has 11 slots and uses h(k) = k mod 11. The keys 34, 118, 30, 13, 46, 17, 104, 45, 95, 80, 98, 27 are inserted. How many pairs of keys collide (have the same slot)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **proof and induction for algorithms**.

<span class="xp">(a)</span> What does this program print? An invariant will save you from tracing every step.
```python
x, e = 3, 6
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

<span class="xp">(b)</span> Postage is made up from 3p and 11p stamps, as many as you like of each. Find the smallest n such that every amount of n pence or more can be made. (This n is where the base cases of a strong induction start.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> What does this program print?
```python
def f(n):
    if n == 0:
        return 0
    return 3 * f(n - 1) + 1
print(f(5))
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **building a CPU**.

<span class="xp">(a)</span> The RISC-V R format is funct7 (7 bits), rs2 (5), rs1 (5), funct3 (3), rd (5), opcode (7), from bit 31 down to bit 0. For `sub`, funct7 = 0100000, funct3 = 000 and opcode = 0110011. Encode `sub x6, x12, x30` as 8 hex digits. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 70% of a program's running time is made 10 times faster. The rest does not change. What is the overall speedup, to 3 significant figures? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```text
addi x5, x0, 10
addi x6, x0, 8
addi x6, x5, 4
sw x5, 16(x0)
lw x7, 16(x0)
sub x6, x6, x7
sw x5, 36(x0)
lw x5, 36(x0)
```
All registers start at 0. What value (in decimal) does x5 hold after this RISC-V program? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **sorting in depth**.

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
Give the list `a = [46, 17, 19, 58, 40, 35, 57]` after `partition(a)`, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The sorted lists `[3, 44, 46, 48]` and `[1, 2, 29, 33]` are merged by repeatedly comparing the two front items and moving the smaller one to the output. When one list is empty, the rest of the other is copied without comparisons. How many comparisons are made? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Heap sort has built the max-heap `[59, 53, 22, 44, 27, 18, 17]` (root at index 0). It now swaps the root with the last item, reduces the heap size by 1 and sifts the new root down, always swapping with the larger child. Give the whole list after this step, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **memory, references and pointers**.

<span class="xp">(a)</span> The 32-bit value 0xD0D8AA78 is stored from address 0x5D0 on a little-endian machine. Which byte (two hex digits) is at address 0x5D2? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A 2D array with 11 rows and 10 columns of 8-byte items is stored in column-major order from address 2168. What is the address of the item in row 3, column 4? (Indices start at 0.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Part of a memory is shown as address: contents. 16: 24, 24: 40, 40: 48, 48: 52, 52: 847. A program starts with the pointer 16 and loads a value from that address. It uses each loaded value as the next address. What value is loaded by load number 3? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 
```python
x = [10, 3]
y = x[:]
y.append(17)
x[0] = 1
print(x, y)
```
What does this program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **counting and probability**.

<span class="xp">(a)</span> 855 keys are stored in a hash table with 20 slots that uses chaining. What is the largest number k for which you can be certain that some slot holds at least k keys? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> How many integers from 1 to 306 are divisible by 4 or by 10 (or both)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> How many bit strings of length 10 contain exactly 5 ones? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 0.5% of files are infected. A check flags 85% of those that are infected and 2% of those that are not. One of the files is flagged. What is the probability that it is infected? Give a decimal to 3 significant figures. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A designer wants to add a powerful new instruction that loads a value from memory and adds it to a register. Discuss the effect on a single-cycle processor's performance and design. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
