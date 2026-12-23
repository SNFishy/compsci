---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 42
page: "paper"
paper: "CH42"
marks: 59
type: "paper"
markscheme: "42 Mark Scheme"
chapters: [42]
tags: ["oc/paper", "oc/ch42"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 42"]]})
```

> [!tabs]
> [[42 Source Notes|Source]] [[42 Simple Notes|Simple]] [[42 Derivations|Proofs]] [[42 Flashcards|Flashcards]] [[42 Practice Questions|Questions]] **Paper** [[42 Mark Scheme|Mark scheme]] [[42 Definitions|Defs]] [[42 Equations|Eqns]] [[41 Exam Paper|◀ 41]] [[43 Exam Paper|43 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/42 Caches and pipelining/42 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH42 · Chapter paper
> **Chapter 42: Caches and pipelining**
> Time allowed: **1 hour** · Total: **59 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[42 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/42 Caches and pipelining/42 Exam Paper.md", "code": "CH42", "mins": 60, "qs": [[1, 10], [2, 10], [3, 11], [4, 11], [5, 11], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH42", "paper": "01 Chapters/42 Caches and pipelining/42 Exam Paper.md", "marks": 59, "mins": 60, "chapter": 42})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH42", "where": "paper", "marks": 59, "ms": "01 Chapters/42 Caches and pipelining/42 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/42 Caches and pipelining/42 Exam Paper.md", "ms": "01 Chapters/42 Caches and pipelining/42 Mark Scheme.md", "code": "CH42", "marks": 59})
```

<span class="xq">1</span> This question is about **average memory access time**.

<span class="xp">(a)</span> A cache has a hit time of 1 cycles and a miss rate of 8%. A miss costs a further 250 cycles. What is the average memory access time in cycles? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> This code runs on the classic five-stage pipeline (IF, ID, EX, MEM, WB). The first register named is the destination.
```text
add  r3, r7, r5
load r2, 0(r3)
load r4, 0(r6)
```
There is no forwarding. Registers are written in the first half of a cycle and read in the second half, so an instruction directly after the one it depends on waits 2 cycles, and one with a single instruction in between waits 1 cycle. How many stall cycles are needed in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A cache has 4 sets and 16-byte blocks. For the byte address 1670 (decimal), what is the block offset, in decimal? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> The stages of a pipeline take 170, 80, 210, 250, 210 ps, and the registers between stages add 20 ps to each cycle. Without a pipeline an instruction takes the sum of the stage times. What speedup does the pipeline approach for a very long program with no stalls? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **tag, index and offset**.

<span class="xp">(a)</span> A 32 KiB 2-way set-associative cache has 64-byte blocks. Addresses have 32 bits and 1 KiB = 1024 bytes. How many bits are in the offset field? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A cache has 4 sets and 8-byte blocks. For the byte address 1074 (decimal), what is the set index, in decimal? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A program runs 2 billion instructions (1 billion = 1000000000) with a CPI of 1.5 on a 4 GHz processor. How many seconds does it take? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> This code runs on the classic five-stage pipeline (IF, ID, EX, MEM, WB). The first register named is the destination.
```text
sub  r2, r7, r5
load r2, 0(r6)
add  r4, r2, r8
```
Results are forwarded, so only an instruction that uses a loaded value straight after the load must wait (1 cycle). How many stall cycles are needed in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **average memory access time**.

<span class="xp">(a)</span> L1 has a hit time of 2 cycles and a miss rate of 5%. L2 has a hit time of 16 cycles, and 40% of the accesses that reach it miss. Memory takes a further 300 cycles. What is the average memory access time in cycles? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A cache has 4 sets and 32-byte blocks. For the byte address 503 (decimal), what is the set index, in decimal? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> This code runs on the classic five-stage pipeline (IF, ID, EX, MEM, WB). The first register named is the destination.
```text
load r4, 0(r5)
sub  r3, r4, r1
add  r2, r3, r6
```
Results are forwarded, so only an instruction that uses a loaded value straight after the load must wait (1 cycle). How many stall cycles are needed in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A 64 KiB 8-way set-associative cache has 16-byte blocks. Addresses have 48 bits and 1 KiB = 1024 bytes. How many bits are in the index field? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **tag, index and offset**.

<span class="xp">(a)</span> A 4 KiB 2-way set-associative cache has 32-byte blocks. Addresses have 32 bits and 1 KiB = 1024 bytes. How many bits are in the index field? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> This code runs on the classic five-stage pipeline (IF, ID, EX, MEM, WB). The first register named is the destination.
```text
sub  r3, r7, r6
load r4, 0(r6)
load r1, 0(r4)
sub  r2, r6, r8
```
Results are forwarded, so only an instruction that uses a loaded value straight after the load must wait (1 cycle). How many stall cycles are needed in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> L1 has a hit time of 1 cycles and a miss rate of 2%. L2 has a hit time of 12 cycles, and 40% of the accesses that reach it miss. Memory takes a further 100 cycles. What is the average memory access time in cycles? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A program runs 10 billion instructions (1 billion = 1000000000) with a CPI of 1.8 on a 2.5 GHz processor. How many seconds does it take? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **pipeline timing**.

<span class="xp">(a)</span> The stages of a pipeline take 260, 240, 190, 200, 130 ps, and the registers between stages add 5 ps to each cycle. Without a pipeline an instruction takes the sum of the stage times. What speedup does the pipeline approach for a very long program with no stalls? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A 64 KiB direct-mapped cache has 128-byte blocks. Addresses have 32 bits and 1 KiB = 1024 bytes. How many bits are in the tag field? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> This code runs on the classic five-stage pipeline (IF, ID, EX, MEM, WB). The first register named is the destination.
```text
sub  r1, r8, r3
load r4, 0(r8)
load r3, 0(r4)
```
There is no forwarding. Registers are written in the first half of a cycle and read in the second half, so an instruction directly after the one it depends on waits 2 cycles, and one with a single instruction in between waits 1 cycle. How many stall cycles are needed in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A cache has a hit time of 3 cycles and a miss rate of 3%. A miss costs a further 100 cycles. What is the average memory access time in cycles? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A program multiplies two large matrices with three nested loops and runs far slower than the number of arithmetic operations suggests. Explain why, and discuss what a programmer could do. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
