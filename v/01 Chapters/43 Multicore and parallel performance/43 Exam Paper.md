---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 43
page: "paper"
paper: "CH43"
marks: 60
type: "paper"
markscheme: "43 Mark Scheme"
chapters: [43]
tags: ["oc/paper", "oc/ch43"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 43"]]})
```

> [!tabs]
> [[43 Source Notes|Source]] [[43 Simple Notes|Simple]] [[43 Derivations|Proofs]] [[43 Flashcards|Flashcards]] [[43 Practice Questions|Questions]] **Paper** [[43 Mark Scheme|Mark scheme]] [[43 Definitions|Defs]] [[43 Equations|Eqns]] [[42 Exam Paper|◀ 42]] [[44 Exam Paper|44 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/43 Multicore and parallel performance/43 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH43 · Chapter paper
> **Chapter 43: Multicore and parallel performance**
> Time allowed: **1 hour** · Total: **60 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[43 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/43 Multicore and parallel performance/43 Exam Paper.md", "code": "CH43", "mins": 60, "qs": [[1, 11], [2, 11], [3, 10], [4, 11], [5, 11], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH43", "paper": "01 Chapters/43 Multicore and parallel performance/43 Exam Paper.md", "marks": 60, "mins": 60, "chapter": 43})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH43", "where": "paper", "marks": 60, "ms": "01 Chapters/43 Multicore and parallel performance/43 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/43 Multicore and parallel performance/43 Exam Paper.md", "ms": "01 Chapters/43 Multicore and parallel performance/43 Mark Scheme.md", "code": "CH43", "marks": 60})
```

<span class="xq">1</span> This question is about **using Amdahl backwards**.

<span class="xp">(a)</span> A function takes 20% of a program's running time. It is rewritten to run 5 times as fast and nothing else changes. What is the speedup of the whole program? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An array of 12 counters, 4 bytes each, starts at the beginning of a 128-byte cache block. Each thread updates its own counter. How many different cache blocks hold the counters? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 3 cores follow the MESI protocol. One block starts Invalid in every cache. These accesses to it happen in order: core 1 reads, core 2 reads, core 1 reads, core 1 writes, core 1 writes. A block changed by one core and read by another becomes Shared in both. Give the final state in each core, in the order core 0, core 1, core 2, as letters separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 92% of a program's running time can be divided perfectly among cores, and the rest is serial. What speedup does Amdahl's law give for 32 cores? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A job takes 60 s on one core and 15 s on 4 cores. What is its efficiency as a percentage? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **MESI states**.

<span class="xp">(a)</span> 2 cores follow the MESI protocol. One block starts Invalid in every cache. These accesses to it happen in order: core 1 reads, core 0 writes, core 1 reads, core 1 reads. A block changed by one core and read by another becomes Shared in both. Give the final state in each core, in the order core 0, core 1, as letters separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> On 32 cores, a program spends 25% of its time in serial code and the rest with all the cores busy. What scaled speedup does Gustafson's law give? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 8% of a program's running time is serial. What is the limit on its speedup for a fixed problem size, however many cores are used? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> An array of 20 counters, 8 bytes each, starts at the beginning of a 32-byte cache block. Each thread updates its own counter. How many different cache blocks hold the counters? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A function takes 75% of a program's running time. It is rewritten to run 10 times as fast and nothing else changes. What is the speedup of the whole program? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **gustafson's law and efficiency**.

<span class="xp">(a)</span> A job takes 240 s on one core and 10 s on 64 cores. What is its efficiency as a percentage? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A function takes 60% of a program's running time. It is rewritten to run 5 times as fast and nothing else changes. What is the speedup of the whole program? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> An array of 20 counters, 16 bytes each, starts at the beginning of a 128-byte cache block. Each thread updates its own counter. How many different cache blocks hold the counters? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 256 numbers are added using a balanced tree of additions, each taking 1 step. What is the span, in steps? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> 25% of a program's running time is serial. What is the limit on its speedup for a fixed problem size, however many cores are used? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **false sharing**.

<span class="xp">(a)</span> An array of 16-byte integers starts at the beginning of a 64-byte cache block. Thread 1 keeps writing element 12 and thread 2 keeps writing element 26. Do they suffer from false sharing? Answer yes or no. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 256 numbers are added using a balanced tree of additions, each taking 1 step. What is the span, in steps? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 3 cores follow the MESI protocol. One block starts Invalid in every cache. These accesses to it happen in order: core 1 writes, core 2 reads, core 0 writes, core 1 writes. A block changed by one core and read by another becomes Shared in both. Give the final state in each core, in the order core 0, core 1, core 2, as letters separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A job takes 120 s on one core and 25 s on 64 cores. What is its efficiency as a percentage? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> 92% of a program's running time can be divided perfectly among cores, and the rest is serial. What speedup does Amdahl's law give for 32 cores? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **gustafson's law and efficiency**.

<span class="xp">(a)</span> A job takes 240 s on one core and 30 s on 20 cores. What is its efficiency as a percentage? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 99% of a program's running time can be divided perfectly among cores, and the rest is serial. What speedup does Amdahl's law give for 8 cores? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> An array of 16 counters, 4 bytes each, starts at the beginning of a 32-byte cache block. Each thread updates its own counter. How many different cache blocks hold the counters? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A program has a measured speedup of 10.26 on 20 cores. Use Amdahl's law to estimate its serial fraction as a percentage. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> 64 numbers are added using a balanced tree of additions, each taking 1 step. What is the span, in steps? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A team runs its program on a 32-core server and sees a speedup of only 5. Explain what might be limiting it, and how they could find out. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
