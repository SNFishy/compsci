---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 43
page: "questions"
tags: ["oc/ch43", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 43"]]})
```

> [!tabs]
> [[43 Source Notes|Source]] [[43 Simple Notes|Simple]] [[43 Derivations|Proofs]] [[43 Flashcards|Flashcards]] **Questions** [[43 Exam Paper|Paper]] [[43 Definitions|Defs]] [[43 Equations|Eqns]] [[42 Practice Questions|◀ 42]] [[44 Practice Questions|44 ▶]]

# 43 · Practice Questions

> [!lede]
> 28 questions for chapter 43

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 12 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 43})
```

> [!list]- Show all 28 questions as one long list (for searching or printing)
> ### Question 43-1
> A program has a serial fraction of 0.05. Calculate its speedup on 10 cores and its maximum possible speedup. [3]
>
> > [!mine]- Mark scheme
> > - S = 1 / (0.05 + 0.95/10) ✓
> > - S = 1 / 0.145 = 6.90 ✓
> > - the maximum is 1 / 0.05 = 20 ✓
>
>
> ### Question 43-2
> Explain what false sharing is and give one way to avoid it. [3]
>
> > [!mine]- Mark scheme
> > - threads on different cores write to different variables in the same cache block ✓
> > - each write invalidates the block in the other cores, so it moves back and forth ✓
> > - padding variables to separate blocks, or using local copies, avoids it ✓
>
>
> ### Question 43-3
> Compare Amdahl's law and Gustafson's law. [3]
>
> > [!mine]- Mark scheme
> > - Amdahl keeps the problem size fixed ✓
> > - Gustafson lets the problem grow with the number of cores ✓
> > - Amdahl gives a hard limit of one over the serial fraction, while Gustafson's speedup keeps growing with p ✓
>
>
> ### Question 43-4
> Describe what happens in MESI when core 1 reads and then writes a block that nobody else holds. [3]
>
> > [!mine]- Mark scheme
> > - the read miss loads the block in the Exclusive state ✓
> > - the write changes it to Modified ✓
> > - no message to other caches is needed for the write ✓
>
>
> ### Question 43-5
> Why does adding cores give less and less benefit under Amdahl's law? [3]
>
> > [!mine]- Model answer
> > The parallel part shrinks but the serial part stays the same, so it takes up more and more of the remaining time.
>
>
> ### Question 43-6
> Why did processor designers turn from higher clock rates to more cores? [3]
>
> > [!mine]- Model answer
> > Power rises with frequency and with the square of the voltage, and the voltage could not be cut much further, so faster clocks produced too much heat.
>
>
> ### Question 43-7
> Why can two threads that share no variables still slow each other down? [2]
>
> > [!mine]- Model answer
> > Their variables may lie in the same cache block, so each write invalidates the other core's copy.
>
>
> ### Question 43-8
> Why does the MESI protocol have an Exclusive state? [2]
>
> > [!mine]- Model answer
> > A core that reads and then writes private data can go to Modified with no message, because it knows that nobody else has a copy.
>
>
> ### Question 43-9
> Why does the GIL not remove the need for locks? [2]
>
> > [!mine]- Model answer
> > An operation such as adding to a shared counter is several bytecode steps, and a thread switch can happen between them.
>
>
> ### Question 43-10
> True or false? With 10% serial work, 1000 cores can give a speedup of 50. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The limit is 1/0.1 = 10.
>
>
> ### Question 43-11
> True or false? Two caches can hold the same line in the Modified state at once. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Modified means that it is the only valid copy.
>
>
> ### Question 43-12
> True or false? Gustafson's law shows that Amdahl's law is wrong. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** They answer different questions: a fixed problem size and a growing one.
>
>
> ### Question 43-13
> True or false? Speedup can sometimes be greater than the number of cores. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Splitting the data may let it fit into caches.
>
>
> ### Question 43-14
> True or false? Cache coherence alone guarantees sequential consistency. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Coherence concerns one location. Store buffers can still reorder operations on different ones.
>
>
> ### Question 43-15
> True or false? A program with no data races behaves as if sequentially consistent in languages that promise this. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** C++, Java and others give this guarantee for correctly synchronised programs.
>
>
> ### Question 43-16
> True or false? In standard CPython, threads never improve performance. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** They help when threads wait for input or output, or run extension code that releases the GIL.
>
>
> ### Question 43-17
> 99% of a program's running time can be divided perfectly among cores, and the rest is serial. What speedup does Amdahl's law give for 64 cores? [2]
>
> > [!mine]- Worked answer
> > Serial fraction: 0.01.
> > S = 1 / (0.01 + 0.99 / 64).
> > S = 39.26.
> > **Answer: $39.26$**
>
>
> ### Question 43-18
> A function takes 50% of a program's running time. It is rewritten to run 5 times as fast and nothing else changes. What is the speedup of the whole program? [2]
>
> > [!mine]- Worked answer
> > New time: 0.5 + 0.5 / 5 = 0.6 of the old time.
> > Speedup: 1 / 0.6 = 1.667.
> > **Answer: $1.667$**
>
>
> ### Question 43-19
> A job takes 120 s on one core and 30 s on 64 cores. What is its efficiency as a percentage? [2]
>
> > [!mine]- Worked answer
> > Speedup: 120 / 30 = 4.
> > Efficiency: 4 / 64 = 6.25%.
> > **Answer: $6.25$**
>
>
> ### Question 43-20
> 64 numbers are added using a balanced tree of additions, each taking 1 step. What is the span, in steps? [2]
>
> > [!mine]- Worked answer
> > Each level of the tree halves the number of values.
> > 64 = $2^{6}$, so there are 6 levels, and the span is 6 steps.
> > **Answer: $6$**
>
>
> ### Question 43-21
> 3 cores follow the MESI protocol. One block starts Invalid in every cache. These accesses to it happen in order: core 0 writes, core 1 reads, core 1 reads, core 0 reads, core 1 writes. A block changed by one core and read by another becomes Shared in both. Give the final state in each core, in the order core 0, core 1, core 2, as letters separated by commas. [3]
>
> > [!mine]- Worked answer
> > After core 0 writes: M, I, I.
> > After core 1 reads: S, S, I.
> > After core 1 reads: S, S, I.
> > After core 0 reads: S, S, I.
> > After core 1 writes: I, M, I.
> > Final states: I, M, I.
> > **Answer: $\texttt{I,\ M,\ I}$**
>
>
> ### Question 43-22
> An array of 4-byte integers starts at the beginning of a 64-byte cache block. Thread 1 keeps writing element 8 and thread 2 keeps writing element 15. Do they suffer from false sharing? Answer yes or no. [2]
>
> > [!mine]- Worked answer
> > Element 8 starts at byte 32, in block 0.
> > Element 15 starts at byte 60, in block 0.
> > The blocks are the same, so the answer is yes.
> > **Answer: $\text{yes}$**
>
>
> ### Question 43-23
> 10% of a program's running time is serial. What is the limit on its speedup for a fixed problem size, however many cores are used? [2]
>
> > [!mine]- Worked answer
> > With many cores the parallel part tends to 0.
> > Limit: 1 / 0.1 = 10.
> > **Answer: $10$**
>
>
> ### Question 43-24
> A program has a measured speedup of 8.47 on 50 cores. Use Amdahl's law to estimate its serial fraction as a percentage. [3]
>
> > [!mine]- Worked answer
> > s = (1/S - 1/p) / (1 - 1/p) with S = 8.47 and p = 50.
> > 1/S = 0.1181 and 1/p = 0.02.
> > s = 0.1001, which is 10.01%.
> > **Answer: $10.01$**
>
>
> ### Question 43-25
> On 8 cores, a program spends 25% of its time in serial code and the rest with all the cores busy. What scaled speedup does Gustafson's law give? [2]
>
> > [!mine]- Worked answer
> > S = p - s(p - 1) with s = 0.25 and p = 8.
> > S = 8 - 0.25 × 7 = 6.25.
> > **Answer: $6.25$**
>
>
> ### Question 43-26
> A computation has work 6000 and span 40 (in steps). What upper bound does Brent's theorem give for its time on 8 cores with a greedy scheduler? [2]
>
> > [!mine]- Worked answer
> > $T_p \le T_1/p + T_\infty$.
> > 6000 / 8 + 40 = 790 steps.
> > **Answer: $790$**
>
>
> ### Question 43-27
> 3 cores follow the MESI protocol. One block starts Invalid in every cache. These accesses to it happen in order: core 1 reads, core 2 reads, core 2 reads, core 2 reads, core 0 writes. A block changed by one core and read by another becomes Shared in both. Give the final state in each core, in the order core 0, core 1, core 2, as letters separated by commas. [3]
>
> > [!mine]- Worked answer
> > After core 1 reads: I, E, I.
> > After core 2 reads: I, S, S.
> > After core 2 reads: I, S, S.
> > After core 2 reads: I, S, S.
> > After core 0 writes: M, I, I.
> > Final states: M, I, I.
> > **Answer: $\texttt{M,\ I,\ I}$**
>
>
> ### Question 43-28
> An array of 32 counters, 16 bytes each, starts at the beginning of a 64-byte cache block. Each thread updates its own counter. How many different cache blocks hold the counters? [2]
>
> > [!mine]- Worked answer
> > Total size: 32 × 16 = 512 bytes.
> > 512 / 64, rounded up, is 8, so up to 4 threads share one block: 8 blocks.
> > **Answer: $8$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
