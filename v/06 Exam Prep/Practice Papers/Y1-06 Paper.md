---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y1-06"
marks: 80
type: "paper"
markscheme: "Y1-06 Mark Scheme"
chapters: [19, 20, 22, 23, 24, 25, 26, 27, 28]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y1-06"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y1-06 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y1-06 · University computer science, first year
> **University Year 1 examination · Paper 6**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y1-06 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y1-06 Paper.md", "code": "Y1-06", "mins": 120, "qs": [[1, 5], [2, 6], [3, 9], [4, 9], [5, 11], [6, 11], [7, 12], [8, 12], [9, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y1-06", "paper": "06 Exam Prep/Practice Papers/Y1-06 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y1-06", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y1-06 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y1-06 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y1-06 Mark Scheme.md", "code": "Y1-06", "marks": 80})
```

<span class="xq">1</span> This question is about **asymptotic analysis and recurrences**.

<span class="xp">(a)</span> To show that $3n^2 + 28n = O(n^2)$ with the constant $c = 6$, what is the smallest integer $n_0 \ge 1$ for which $3n^2 + 28n \le 6n^2$ for all $n \ge n_0$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> $T(n) = 4T(n/2) + 1$ for $n > 1$, and $T(1) = 5$. Find $T(16)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **memory, references and pointers**.

<span class="xp">(a)</span> A record has fields of 2, 8, 4, 8 bytes in this order. Each field starts at a multiple of its own size, and the total size is rounded up to a multiple of the largest field. How many bytes of padding does the record contain? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An array of 8-byte items starts at address 8712. What is the address of the item with index 60? (Indices start at 0.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **building a CPU**.

<span class="xp">(a)</span> In a single-cycle processor the instruction memory takes 240 ps, a register file read or write 60 ps, the ALU 150 ps and the data memory 340 ps. Other delays are ignored. What is the shortest clock period in picoseconds if the processor must support `add`, `lw`, `sw` and `beq`? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The RISC-V R format is funct7 (7 bits), rs2 (5), rs1 (5), funct3 (3), rd (5), opcode (7), from bit 31 down to bit 0. For `xor`, funct7 = 0000000, funct3 = 100 and opcode = 0110011. Encode `xor x2, x5, x28` as 8 hex digits. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 45% of a program's running time is made 5 times faster. The rest does not change. What is the overall speedup, to 3 significant figures? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **lists, amortisation and hash tables**.

<span class="xp">(a)</span> A dynamic array starts empty with capacity 8. When an append finds it full, its capacity is multiplied by 2 and every item is copied. How many item copies are made in total during 143 appends? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A hash table with chaining has 9 slots and uses h(k) = k mod 9. The keys 75, 13, 26, 57, 12, 109, 63, 25, 54 are inserted. How many keys are in the longest chain? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A hash table has 13 slots numbered from 0, uses h(k) = k mod 13 and handles collisions with linear probing (the next slot, wrapping round). The keys 43, 21, 52, 77, 12, 31, 26, 71, 80, 68, 96 are inserted in that order into an empty table. List the numbers of the empty slots in ascending order. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **logic, sets and relations**.

<span class="xp">(a)</span> The truth table of $(\neg (P \land Q)) \leftrightarrow R$ has 8 rows. In how many of them is the formula true? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> On the set of integers from 0 to 28, let a R b when a - b is a multiple of 6. List the equivalence class of 27 in ascending order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> R is the relation {(1, 2), (2, 3), (3, 1), (5, 4)} on the integers from 1 to 5. How many pairs are in its transitive closure? Count pairs such as (1, 1) if they are in it. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> $A = \{1, 2, 4, 7, 10, 11\}$, $B = \{3, 4, 6, 9, 11\}$ and $C = \{3, 6, 8, 9\}$. List the members of $(A \cup B) \setminus C$ in ascending order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **combinational and sequential logic**.

<span class="xp">(a)</span> A 4-bit register holds 1. At every rising clock edge it loads its own output plus 7, and any carry out of the top bit is lost. What value (in decimal) does it hold after 21 edges? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A memory has 128 words of 1 bit. A decoder selects one word line from the binary address. How many address bits does the decoder need? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Between two registers there are two logic paths. One has blocks with delays 90, 400, 360 ps in series, and the other has 290, 230 ps in series. The clock-to-Q delay is 45 ps and the setup time is 70 ps. What is the maximum clock frequency in GHz? (Give 3 significant figures.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A 6-bit adder and subtractor has a control line M (0 = add, 1 = subtract). Its inputs are A = 111000, B = 000100 and M = 0. What is the 6-bit result? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **sorting in depth**.

<span class="xp">(a)</span> A comparison-based algorithm merges two sorted lists of 4 and 5 items, all distinct. Use a decision tree to find the smallest whole number of comparisons that the worst case can have according to this argument. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Least-significant-digit radix sort in base 10 is used on `[817, 210, 331, 710, 784, 506]`. Give the list after the first pass, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Quicksort with the last item as pivot sorts a list of 141 distinct items that is already in increasing order. Each partition of k items makes k - 1 comparisons. How many comparisons are made in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Radix sort is used on 1000000 keys of 24 bits each, with 8 bits as one digit. Each pass takes n + b steps, where b is the number of different digit values. How many steps are needed in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **proof and induction for algorithms**.

<span class="xp">(a)</span> What does this program print? An invariant will save you from tracing every step.
```python
x, e = 2, 9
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

<span class="xp">(b)</span> Postage is made up from 7p and 9p stamps, as many as you like of each. Find the smallest n such that every amount of n pence or more can be made. (This n is where the base cases of a strong induction start.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Euclid's algorithm repeats `a, b = b, a % b` while b is not 0. It starts with a = 258 and b = 39. How many times does the loop body run? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> The value of n strictly decreases, so this loop stops. What does it print?
```python
n = 140
steps = 0
while n > 0:
    n = n - 8
    steps += 1
print(steps)
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A program must keep a changing set of a million records. Discuss when you would choose a hash table, a red-black tree, a B-tree or a binary heap. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
