---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y1-11"
marks: 80
type: "paper"
markscheme: "Y1-11 Mark Scheme"
chapters: [19, 20, 21, 22, 23, 24, 25, 27, 28]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y1-11"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y1-11 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y1-11 · University computer science, first year
> **University Year 1 examination · Paper 11**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y1-11 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y1-11 Paper.md", "code": "Y1-11", "mins": 120, "qs": [[1, 6], [2, 6], [3, 6], [4, 7], [5, 7], [6, 8], [7, 10], [8, 11], [9, 13], [10, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y1-11", "paper": "06 Exam Prep/Practice Papers/Y1-11 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y1-11", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y1-11 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y1-11 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y1-11 Mark Scheme.md", "code": "Y1-11", "marks": 80})
```

<span class="xq">1</span> This question is about **logic, sets and relations**.

<span class="xp">(a)</span> R is the relation {(1, 2), (1, 3), (1, 4), (3, 1)} on the integers from 1 to 4. How many pairs are in its transitive closure? Count pairs such as (1, 1) if they are in it. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> $\lvert A \rvert = 4$ and $\lvert B \rvert = 3$. How many different functions are there from A to B? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **asymptotic analysis and recurrences**.

<span class="xp">(a)</span> $T(n) = T(n/2) + n^2$ for $n > 1$, and $T(1) = 4$. Find $T(8)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> To show that $5n + 45 = O(n)$ with the constant $c = 7$, you need $5n + 45 \le 7n$ for all $n \ge n_0$. What is the smallest integer $n_0$ that works? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find the critical exponent $\log_b a$ used in the master theorem for $T(n) = 28T(n/4) + f(n)$. Give 3 significant figures. <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **sorting in depth**.

<span class="xp">(a)</span> A comparison-based algorithm sorts 12 distinct items. Use a decision tree to find the smallest whole number of comparisons that the worst case can have according to this argument. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Radix sort is used on 100000 keys of 32 bits each, with 16 bits as one digit. Each pass takes n + b steps, where b is the number of different digit values. How many steps are needed in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **proof and induction for algorithms**.

<span class="xp">(a)</span> Someone claims that $2^n \le 39n$ for every integer $n \ge 1$. Find the smallest n that is a counterexample. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Postage is made up from 4p and 5p stamps, as many as you like of each. Find the smallest n such that every amount of n pence or more can be made. (This n is where the base cases of a strong induction start.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **combinational and sequential logic**.

<span class="xp">(a)</span> A 5-bit register holds 0. At every rising clock edge it loads its own output plus 1, and any carry out of the top bit is lost. What value (in decimal) does it hold after 24 edges? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A memory has 32 words of 9 bits. A decoder selects one word line from the binary address. How many address bits does the decoder need? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A circuit must choose one of 128 words of 1 bit each. It is built only from 1-bit 2-to-1 multiplexers arranged as a tree for each bit. How many 2-to-1 multiplexers are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **lists, amortisation and hash tables**.

<span class="xp">(a)</span> A binary counter starts at 0 and 1 is added 162 times. How many bit changes are there in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A hash table with chaining has 11 slots and uses h(k) = k mod 11. The keys 61, 94, 69, 83, 54, 50, 102, 48, 73, 71, 35, 115 are inserted. How many pairs of keys collide (have the same slot)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A dynamic array starts empty with capacity 1. When an append finds it full, its capacity is multiplied by 2. What is its capacity after 564 appends? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **counting and probability**.

<span class="xp">(a)</span> 56 keys are hashed independently and uniformly into 18 slots. What is the expected number of empty slots? Give 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 4% of emails are spam. A check flags 90% of those that are spam and 3% of those that are not. One of the emails is flagged. What is the probability that it is spam? Give a decimal to 3 significant figures. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 7 keys are hashed independently and uniformly into 200 slots. What is the probability that at least two keys share a slot? Give 3 significant figures (work it out exactly, not with the approximation). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **balanced trees and heaps**.

<span class="xp">(a)</span> A B-tree has minimum degree t = 173, so every node except the root has at least t - 1 keys and no node has more than 2t - 1 keys. What is the greatest number of keys in any node? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A binary min-heap is stored in the list `[33, 36, 40, 51, 67, 46, 41, 66, 72, 82]` with its root at index 0. The minimum is removed: the last item is moved to the root and sifted down. Give the new list, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The keys 23, 66, 63, 38, 15 are inserted in this order into an empty AVL tree, which is rebalanced after each insertion. List the keys of the final tree in level order (top to bottom, left to right), separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A large binary heap is stored in a list with its root at index 0. What is the index of the left child of the item at index 190? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question is about **building a CPU**.

<span class="xp">(a)</span> In a single-cycle processor the instruction memory takes 280 ps, a register file read or write 120 ps, the ALU 210 ps and the data memory 250 ps. Other delays are ignored. The clock period is set by `lw`. How many picoseconds of each cycle are wasted when `add` runs? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The RISC-V R format is funct7 (7 bits), rs2 (5), rs1 (5), funct3 (3), rd (5), opcode (7), from bit 31 down to bit 0. For `or`, funct7 = 0000000, funct3 = 110 and opcode = 0110011. Encode `or x12, x18, x11` as 8 hex digits. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A single-cycle RISC-V processor executes `beq x5, x6, offset` at address 0x600, where the offset is 68 bytes. Register x5 holds 6 and x6 holds 3. What is the next value of the PC, in hex? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 90% of a program's running time is made 4 times faster. The rest does not change. What is the overall speedup, to 3 significant figures? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">10</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain how you would find the running time of a new divide and conquer algorithm, and what the result does and does not tell you about its speed in practice. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
