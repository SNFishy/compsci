---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y1-14"
marks: 80
type: "paper"
markscheme: "Y1-14 Mark Scheme"
chapters: [19, 20, 21, 23, 24, 25, 26, 27, 28]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y1-14"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y1-14 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y1-14 · University computer science, first year
> **University Year 1 examination · Paper 14**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y1-14 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y1-14 Paper.md", "code": "Y1-14", "mins": 120, "qs": [[1, 6], [2, 6], [3, 6], [4, 8], [5, 9], [6, 9], [7, 9], [8, 11], [9, 11], [10, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y1-14", "paper": "06 Exam Prep/Practice Papers/Y1-14 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y1-14", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y1-14 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y1-14 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y1-14 Mark Scheme.md", "code": "Y1-14", "marks": 80})
```

<span class="xq">1</span> This question is about **combinational and sequential logic**.

<span class="xp">(a)</span> An 8-bit adder and subtractor has a control line M (0 = add, 1 = subtract). Its inputs are A = 11001010, B = 01010101 and M = 0. What is the 8-bit result? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An SR latch starts with Q = 0. Its inputs take these values of (S, R) in order: (0, 1), (0, 1), (0, 0), (0, 1), (0, 0), (0, 0). Give Q after each one, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **proof and induction for algorithms**.

<span class="xp">(a)</span> What does this program print?
```python
def f(n):
    if n == 0:
        return 5
    return 2 * f(n - 1) + 2
print(f(4))
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Use Euclid's algorithm to find the greatest common divisor of 314 and 35. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **sorting in depth**.

<span class="xp">(a)</span> The sorted lists `[11, 31, 40, 41, 49]` and `[5, 13, 38, 42, 48]` are merged by repeatedly comparing the two front items and moving the smaller one to the output. When one list is empty, the rest of the other is copied without comparisons. How many comparisons are made? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Radix sort is used on 300000 keys of 32 bits each, with 8 bits as one digit. Each pass takes n + b steps, where b is the number of different digit values. How many steps are needed in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **balanced trees and heaps**.

<span class="xp">(a)</span> A B-tree has minimum degree t = 396, so every node except the root has at least t - 1 keys and no node has more than 2t - 1 keys. What is the smallest number of keys in a node that is not the root? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> What is the greatest possible height of an AVL tree with 14 nodes? (Height is counted in edges, so one node has height 0.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The keys 11, 32, 22, 43, 52, 40, 28 are inserted in this order into an empty binary search tree with no balancing. What is the height of the tree, counted in edges (a single node has height 0)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **building a CPU**.

<span class="xp">(a)</span> A program executes 40% ALU instructions (1 cycle each), 40% loads and stores (3 cycles each) and 20% branches (2 cycles each). It executes 7 x 10^9 instructions on a 2 GHz processor. How many seconds does it take? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The RISC-V I format is immediate (12 bits), rs1 (5), funct3 (3), rd (5), opcode (7), from bit 31 down to bit 0. What is the destination register number rd in the I format instruction 0x4595EE93? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In a single-cycle processor the instruction memory takes 170 ps, a register file read or write 110 ps, the ALU 170 ps and the data memory 340 ps. Other delays are ignored. The clock period is set by `lw`. How many picoseconds of each cycle are wasted when `add` runs? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **counting and probability**.

<span class="xp">(a)</span> In how many different ways can the letters of COOKIE be arranged? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Each attempt to connect succeeds with probability 0.3, independently. What is the expected number of attempts up to and including the first success? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 17 keys are hashed independently and uniformly into 100 slots. What is the probability that at least two keys share a slot? Give 3 significant figures (work it out exactly, not with the approximation). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> How many 4-element subsets does a set of 14 elements have? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **memory, references and pointers**.

<span class="xp">(a)</span> Part of a memory is shown as address: contents. 0: 44, 8: 60, 36: 8, 44: 36, 60: 162. A program starts with the pointer 0 and loads a value from that address. It uses each loaded value as the next address. What value is loaded by load number 2? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The 32-bit value 0x93743EBB is stored from address 0xBE0 on a little-endian machine. Which byte (two hex digits) is at address 0xBE0? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```python
x = [[2], [15]]
y = list(x)
x[1][0] = 17
x.append([6])
print(y)
```
What does this program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> An array of 8-byte items starts at address 5672. What is the address of the item with index 4? (Indices start at 0.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **lists, amortisation and hash tables**.

<span class="xp">(a)</span> A dynamic array starts empty with capacity 1. When an append finds it full, its capacity is multiplied by 2 and every item is copied. How many item copies are made in total during 385 appends? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A hash table with chaining has 11 slots and uses h(k) = k mod 11. The keys 36, 46, 70, 56, 25, 44, 45, 80, 103, 116, 76, 72 are inserted. How many keys are in the longest chain? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A binary counter holds 125, which is 1111101 in binary. How many bits change when 1 is added? Count a new leading 1 as a change. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A chained hash table has 1000 slots and holds 678 keys. Under simple uniform hashing, what is the expected number of keys looked at in an unsuccessful search? Give 3 significant figures. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A string hash starts with h = 0. For each character in turn it sets h = (h × 5 + v) mod 101, where v is 1 for a, 2 for b, and so on. What is the hash of "dbdc"? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question is about **logic, sets and relations**.

<span class="xp">(a)</span> The truth table of $(\neg (P \land Q)) \land R$ has 8 rows. In how many of them is the formula true? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> $\lvert A \rvert = 42$, $\lvert B \rvert = 53$ and $\lvert A \cap B \rvert = 17$. Find $\lvert A \cup B \rvert$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> $A = \{1, 2, 4, 5, 7, 11\}$, $B = \{2, 5, 6, 10, 11\}$ and $C = \{2, 4, 5, 6, 8, 11\}$. List the members of $(A \cup B) \setminus C$ in ascending order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> R is the relation {(1, 2), (2, 3), (4, 1), (4, 3)} on the integers from 1 to 4. How many pairs are in its transitive closure? Count pairs such as (1, 1) if they are in it. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">10</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A program must keep a changing set of a million records. Discuss when you would choose a hash table, a red-black tree, a B-tree or a binary heap. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
