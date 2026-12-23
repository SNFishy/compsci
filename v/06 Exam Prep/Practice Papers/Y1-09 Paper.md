---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y1-09"
marks: 80
type: "paper"
markscheme: "Y1-09 Mark Scheme"
chapters: [19, 20, 21, 23, 24, 25, 26, 27, 28]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y1-09"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y1-09 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y1-09 · University computer science, first year
> **University Year 1 examination · Paper 9**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y1-09 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y1-09 Paper.md", "code": "Y1-09", "mins": 120, "qs": [[1, 5], [2, 6], [3, 6], [4, 7], [5, 8], [6, 9], [7, 10], [8, 11], [9, 13], [10, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y1-09", "paper": "06 Exam Prep/Practice Papers/Y1-09 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y1-09", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y1-09 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y1-09 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y1-09 Mark Scheme.md", "code": "Y1-09", "marks": 80})
```

<span class="xq">1</span> This question is about **logic, sets and relations**.

<span class="xp">(a)</span> $A = \{2, 3, 6, 7, 11\}$, $B = \{4, 5, 7, 12\}$ and $C = \{4, 5, 6, 11, 12\}$. List the members of $(A \setminus B) \cup (B \setminus A)$ in ascending order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The truth table of $(\neg (P \land Q)) \land R$ has 8 rows. In how many of them is the formula true? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **lists, amortisation and hash tables**.

<span class="xp">(a)</span> A string hash starts with h = 0. For each character in turn it sets h = (h × 7 + v) mod 101, where v is 1 for a, 2 for b, and so on. What is the hash of "cbgf"? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A dynamic array starts empty with capacity 1. When an append finds it full, its capacity is multiplied by 2 and every item is copied. How many item copies are made in total during 424 appends? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **balanced trees and heaps**.

<span class="xp">(a)</span> The keys 43, 26, 57, 9, 32, 49, 47, 18 are inserted in this order into an empty binary search tree with no balancing. What is the balance factor of the root? (Use height of left subtree minus height of right subtree, where one node has height 0 and an empty tree has height -1.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A binary min-heap is stored in the list `[25, 46, 68, 64, 59, 86]` with its root at index 0. The key 55 is inserted. Give the new list, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **memory, references and pointers**.

<span class="xp">(a)</span> 
```python
def f(p):
    p.append(12)
    p = [14]

x = [3, 18]
f(x)
print(x)
```
What does this program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Four bytes in memory, from the lowest address up, are 41 F3 DE 80. What 32-bit value do they form on a little-endian machine? Give 8 hex digits. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Part of a memory is shown as address: contents. 12: 52, 16: 371, 32: 16, 36: 12, 52: 32. A program starts with the pointer 36 and loads a value from that address. It uses each loaded value as the next address. What value is loaded by load number 4? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **combinational and sequential logic**.

<span class="xp">(a)</span> A finite state machine has 270 states, and each state is stored as a different binary number. What is the smallest number of flip-flops that can hold the state? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> In a 48-bit ripple-carry adder the first stage produces its carry out 47 ps after the inputs arrive. Every later stage produces its carry out 30 ps after its carry in is ready. How many picoseconds pass before the final carry out is ready? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A circuit must choose one of 64 words of 1 bit each. It is built only from 1-bit 2-to-1 multiplexers arranged as a tree for each bit. How many 2-to-1 multiplexers are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A memory has 32 words of 19 bits. A decoder selects one word line from the binary address. How many address bits does the decoder need? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **counting and probability**.

<span class="xp">(a)</span> 53 keys are hashed independently and uniformly into 16 slots. What is the expected number of empty slots? Give 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Each of 5 servers is busy with probability 0.5, independently. What is the probability that exactly 1 of them is busy? Give 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In how many different ways can the letters of COMMIT be arranged? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **sorting in depth**.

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
Give the list `a = [40, 10, 42, 36, 19, 28, 51, 31]` after `partition(a)`, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Quicksort with the last item as pivot sorts a list of 195 distinct items that is already in increasing order. Each partition of k items makes k - 1 comparisons. How many comparisons are made in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Least-significant-digit radix sort in base 10 is used on `[634, 702, 338, 795, 682, 196]`. Give the list after the first pass, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **proof and induction for algorithms**.

<span class="xp">(a)</span> Find $1 + 2 + 4 + 8 + \dots + 2^{10}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> What does this program print?
```python
def f(n):
    if n == 0:
        return 3
    return 3 * f(n - 1) + 5
print(f(4))
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The value of n strictly decreases, so this loop stops. What does it print?
```python
n = 180
steps = 0
while n > 0:
    n = n - 3
    steps += 1
print(steps)
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Postage is made up from 4p and 5p stamps, as many as you like of each. Find the smallest n such that every amount of n pence or more can be made. (This n is where the base cases of a strong induction start.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question is about **building a CPU**.

<span class="xp">(a)</span> In a single-cycle processor the instruction memory takes 280 ps, a register file read or write 100 ps, the ALU 100 ps and the data memory 300 ps. Other delays are ignored. The clock period is set by `lw`. How many picoseconds of each cycle are wasted when `sw` runs? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 25% of a program's running time is made 20 times faster. The rest does not change. What is the overall speedup, to 3 significant figures? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The RISC-V R format is funct7 (7 bits), rs2 (5), rs1 (5), funct3 (3), rd (5), opcode (7), from bit 31 down to bit 0. For `or`, funct7 = 0000000, funct3 = 110 and opcode = 0110011. Encode `or x24, x6, x29` as 8 hex digits. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```text
addi x5, x0, 8
addi x6, x0, 14
add x6, x5, x7
sub x6, x5, x7
sw x5, 36(x0)
lw x7, 36(x0)
```
All registers start at 0. What value (in decimal) does x7 hold after this RISC-V program? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">10</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company must sort 50 million customer records by a 9-digit customer number. Discuss the suitability of quicksort, merge sort and radix sort. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
