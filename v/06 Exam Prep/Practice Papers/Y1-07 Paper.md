---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y1-07"
marks: 80
type: "paper"
markscheme: "Y1-07 Mark Scheme"
chapters: [20, 21, 22, 23, 24, 25, 26, 27, 28]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y1-07"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y1-07 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y1-07 · University computer science, first year
> **University Year 1 examination · Paper 7**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y1-07 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y1-07 Paper.md", "code": "Y1-07", "mins": 120, "qs": [[1, 3], [2, 6], [3, 6], [4, 7], [5, 8], [6, 9], [7, 11], [8, 11], [9, 13], [10, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y1-07", "paper": "06 Exam Prep/Practice Papers/Y1-07 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y1-07", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y1-07 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y1-07 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y1-07 Mark Scheme.md", "code": "Y1-07", "marks": 80})
```

<span class="xq">1</span> This question is about **asymptotic analysis and recurrences**.

<span class="xp">(a)</span> $T(n) = T(n/4) + 1$ for $n > 1$, and $T(1) = 3$. Find $T(64)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **counting and probability**.

<span class="xp">(a)</span> 897 keys are stored in a hash table with 48 slots that uses chaining. What is the largest number k for which you can be certain that some slot holds at least k keys? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Each of 10 servers is busy with probability 0.5, independently. What is the probability that exactly 2 of them are busy? Give 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Each attempt to connect succeeds with probability 0.04, independently. What is the expected number of attempts up to and including the first success? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **lists, amortisation and hash tables**.

<span class="xp">(a)</span> A hash table with chaining has 5 slots and uses h(k) = k mod 5. The keys 40, 85, 103, 79, 13, 74, 46, 104, 118, 12 are inserted. How many pairs of keys collide (have the same slot)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A string hash starts with h = 0. For each character in turn it sets h = (h × 7 + v) mod 97, where v is 1 for a, 2 for b, and so on. What is the hash of "cggd"? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **balanced trees and heaps**.

<span class="xp">(a)</span> A large binary heap is stored in a list with its root at index 1. What is the index of the right child of the item at index 47? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A binary min-heap is stored in the list `[14, 38, 17, 41, 86, 35, 67, 43]` with its root at index 0. The key 11 is inserted. Give the new list, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A B-tree has minimum degree t = 198, so every node except the root has at least t - 1 keys and no node has more than 2t - 1 keys. What is the greatest number of children of any node? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **building a CPU**.

<span class="xp">(a)</span> A single-cycle RISC-V processor executes `bne x5, x6, offset` at address 0x654, where the offset is 48 bytes. Register x5 holds 6 and x6 holds 6. What is the next value of the PC, in hex? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> In a single-cycle processor the instruction memory takes 260 ps, a register file read or write 100 ps, the ALU 170 ps and the data memory 160 ps. Other delays are ignored. What is the shortest clock period in picoseconds if the processor must support `add`, `lw`, `sw` and `beq`? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 30% of a program's running time is made 20 times faster. The rest does not change. What is the overall speedup, to 3 significant figures? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **memory, references and pointers**.

<span class="xp">(a)</span> 
```python
def f(p):
    p += [9]
    p = [17]

x = [4, 12]
f(x)
print(x)
```
What does this program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Part of a memory is shown as address: contents. 28: 645, 36: 48, 40: 36, 48: 28, 52: 40. A program starts with the pointer 52 and loads a value from that address. It uses each loaded value as the next address. What value is loaded by load number 4? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A record has fields of 8, 2, 4 bytes in this order. Each field starts at a multiple of its own size, and the total size is rounded up to a multiple of the largest field. What is the size of the record in bytes? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **proof and induction for algorithms**.

<span class="xp">(a)</span> The value of n strictly decreases, so this loop stops. What does it print?
```python
n = 85
steps = 0
while n > 0:
    n = n - 5
    steps += 1
print(steps)
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Euclid's algorithm repeats `a, b = b, a % b` while b is not 0. It starts with a = 198 and b = 57. How many times does the loop body run? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Use a formula to find $1 + 2 + 3 + \dots + 223$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Postage is made up from 9p and 13p stamps, as many as you like of each. Find the smallest n such that every amount of n pence or more can be made. (This n is where the base cases of a strong induction start.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **combinational and sequential logic**.

<span class="xp">(a)</span> A 5-bit adder and subtractor has a control line M (0 = add, 1 = subtract). Its inputs are A = 11001, B = 11011 and M = 1. What is the 5-bit result? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A memory has 1024 words of 56 bits. A decoder selects one word line from the binary address. How many address bits does the decoder need? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A register bit has a write enable input WE and starts at 0. At 6 rising clock edges the inputs are D = 0, 1, 1, 1, 1, 0 and WE = 0, 1, 0, 1, 0, 0. Give its output after each edge, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Between two registers there are two logic paths. One has blocks with delays 450 ps in series, and the other has 290, 220 ps in series. The clock-to-Q delay is 20 ps and the setup time is 70 ps. What is the maximum clock frequency in GHz? (Give 3 significant figures.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question is about **sorting in depth**.

<span class="xp">(a)</span> Heap sort has built the max-heap `[54, 34, 20, 16, 17, 4, 10]` (root at index 0). It now swaps the root with the last item, reduces the heap size by 1 and sifts the new root down, always swapping with the larger child. Give the whole list after this step, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
def partition(a):
    p, i = a[-1], 0
    for j in range(len(a) - 1):
        if a[j] <= p:
            a[i], a[j] = a[j], a[i]
            i += 1
    a[i], a[-1] = a[-1], a[i]
```
Give the list `a = [32, 38, 51, 39, 5, 6]` after `partition(a)`, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Counting sort is used on `[2, 3, 1, 3, 0, 0, 3, 2]`, whose keys are from 0 to 3. For each key from 0 to 3, give the index in the sorted output where its block starts (indices begin at 0). If a key does not occur, give the total number of smaller keys. Separate the values with commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Quicksort with the last item as pivot sorts a list of 95 distinct items that is already in increasing order. Each partition of k items makes k - 1 comparisons. How many comparisons are made in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">10</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain how you would prove that insertion sort is totally correct. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
