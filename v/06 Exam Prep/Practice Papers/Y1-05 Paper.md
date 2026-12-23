---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y1-05"
marks: 80
type: "paper"
markscheme: "Y1-05 Mark Scheme"
chapters: [19, 20, 21, 23, 24, 25, 26, 27, 28]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y1-05"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y1-05 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y1-05 · University computer science, first year
> **University Year 1 examination · Paper 5**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y1-05 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y1-05 Paper.md", "code": "Y1-05", "mins": 120, "qs": [[1, 5], [2, 6], [3, 7], [4, 10], [5, 10], [6, 11], [7, 12], [8, 13], [9, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y1-05", "paper": "06 Exam Prep/Practice Papers/Y1-05 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y1-05", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y1-05 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y1-05 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y1-05 Mark Scheme.md", "code": "Y1-05", "marks": 80})
```

<span class="xq">1</span> This question is about **lists, amortisation and hash tables**.

<span class="xp">(a)</span> A binary counter starts at 0 and 1 is added 72 times. How many bit changes are there in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A hash table with chaining has 8 slots and uses h(k) = k mod 8. The keys 48, 40, 52, 18, 35, 45, 77, 65 are inserted. How many keys are in the longest chain? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **building a CPU**.

<span class="xp">(a)</span> The RISC-V R format is funct7 (7 bits), rs2 (5), rs1 (5), funct3 (3), rd (5), opcode (7), from bit 31 down to bit 0. For `add`, funct7 = 0000000, funct3 = 000 and opcode = 0110011. Encode `add x12, x4, x26` as 8 hex digits. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> In a single-cycle processor the instruction memory takes 210 ps, a register file read or write 50 ps, the ALU 160 ps and the data memory 210 ps. Other delays are ignored. What is the shortest clock period in picoseconds if the processor must support `add`, `lw`, `sw` and `beq`? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **sorting in depth**.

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
Give the list `a = [15, 47, 24, 32, 48, 31, 36, 8]` after `partition(a)`, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The sorted lists `[9, 16, 33, 35, 37, 40]` and `[22, 38, 48]` are merged by repeatedly comparing the two front items and moving the smaller one to the output. When one list is empty, the rest of the other is copied without comparisons. How many comparisons are made? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **counting and probability**.

<span class="xp">(a)</span> In how many different ways can the letters of MEMORY be arranged? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 19 keys are hashed independently and uniformly into 100 slots. What is the probability that at least two keys share a slot? Give 3 significant figures (work it out exactly, not with the approximation). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Items are placed in 4 boxes. What is the smallest number of items that guarantees that some box holds at least 3, however they are placed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A code uses 5 different symbols chosen from 7, and order matters. How many codes are there? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **balanced trees and heaps**.

<span class="xp">(a)</span> A binary min-heap is stored in the list `[13, 29, 49, 38, 41, 66, 64, 58, 78, 42]` with its root at index 0. The minimum is removed: the last item is moved to the root and sifted down. Give the new list, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The list `[8, 22, 14, 46, 39, 28, 1]` is turned into a min-heap by the bottom-up method: sift down each index from 2 to 0, always swapping with the smaller child. Give the final list, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> What is the greatest possible height of an AVL tree with 92 nodes? (Height is counted in edges, so one node has height 0.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **memory, references and pointers**.

<span class="xp">(a)</span> A record has fields of 2, 4, 2, 4, 8 bytes in this order. Each field starts at a multiple of its own size, and the total size is rounded up to a multiple of the largest field. How many bytes of padding does the record contain? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
def f(p):
    p = p[:]
    p[0] = 9
    p.append(19)

x = [12, 14]
f(x)
print(x)
```
What does this program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Part of a memory is shown as address: contents. 4: 32, 32: 48, 40: 768, 48: 40, 52: 4. A program starts with the pointer 52 and loads a value from that address. It uses each loaded value as the next address. What value is loaded by load number 4? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> The 32-bit value 0x9F60868F is stored from address 0xE28 on a little-endian machine. Which byte (two hex digits) is at address 0xE29? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **logic, sets and relations**.

<span class="xp">(a)</span> The truth table of $(P \leftrightarrow Q) \lor \neg R$ has 8 rows. In how many of them is the formula true? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> R is the relation {(2, 3), (3, 1), (3, 2)} on the integers from 1 to 4. How many pairs are in its transitive closure? Count pairs such as (1, 1) if they are in it. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> $\lvert A \rvert = 42$, $\lvert B \rvert = 27$ and $\lvert A \cap B \rvert = 8$. Find $\lvert A \cup B \rvert$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> On the set of integers from 0 to 21, let a R b when a - b is a multiple of 4. How many equivalence classes does R have? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> $A = \{4, 6, 8, 9, 10, 12\}$, $B = \{1, 7, 11, 12\}$ and $C = \{1, 2, 5, 7, 11\}$. List the members of $(A \cap B) \cup C$ in ascending order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **combinational and sequential logic**.

<span class="xp">(a)</span> In a 32-bit ripple-carry adder the first stage produces its carry out 40 ps after the inputs arrive. Every later stage produces its carry out 20 ps after its carry in is ready. How many picoseconds pass before the final carry out is ready? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A 5-bit adder and subtractor has a control line M (0 = add, 1 = subtract). Its inputs are A = 11001, B = 10000 and M = 0. What is the 5-bit result? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A 4-bit register holds 5. At every rising clock edge it loads its own output plus 3, and any carry out of the top bit is lost. What value (in decimal) does it hold after 20 edges? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A memory has 512 words of 40 bits. A decoder selects one word line from the binary address. How many address bits does the decoder need? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> An SR latch starts with Q = 0. Its inputs take these values of (S, R) in order: (0, 0), (0, 0), (1, 0), (0, 0), (0, 0), (1, 0), (0, 1), (0, 1). Give Q after each one, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain how you would prove that insertion sort is totally correct. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
