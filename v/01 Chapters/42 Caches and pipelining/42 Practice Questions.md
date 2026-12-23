---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 42
page: "questions"
tags: ["oc/ch42", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 42"]]})
```

> [!tabs]
> [[42 Source Notes|Source]] [[42 Simple Notes|Simple]] [[42 Derivations|Proofs]] [[42 Flashcards|Flashcards]] **Questions** [[42 Exam Paper|Paper]] [[42 Definitions|Defs]] [[42 Equations|Eqns]] [[41 Practice Questions|◀ 41]] [[43 Practice Questions|43 ▶]]

# 42 · Practice Questions

> [!lede]
> 30 questions for chapter 42

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 42})
```

> [!list]- Show all 30 questions as one long list (for searching or printing)
> ### Question 42-1
> State what is meant by temporal and spatial locality, with an example of each. [4]
>
> > [!mine]- Mark scheme
> > - temporal locality means that recently used data is likely to be used again soon ✓
> > - for example, a loop counter ✓
> > - spatial locality means that data near a recent access is likely to be used soon ✓
> > - for example, the next element of an array ✓
>
>
> ### Question 42-2
> Compare write-through and write-back caches. [4]
>
> > [!mine]- Mark scheme
> > - write-through sends every write to the next level at once ✓
> > - write-back updates only the cache and marks the line dirty ✓
> > - write-back uses less bandwidth when a block is written many times ✓
> > - write-through keeps the next level up to date, which is simpler ✓
>
>
> ### Question 42-3
> A 64 KiB, 4-way cache has 32-byte blocks, and addresses have 32 bits. Calculate the number of offset, index and tag bits. [3]
>
> > [!mine]- Mark scheme
> > - the offset has 5 bits, since 32 is 2 to the power 5 ✓
> > - there are 65536 / (32 × 4) = 512 sets, so the index has 9 bits ✓
> > - the tag has 32 - 9 - 5 = 18 bits ✓
>
>
> ### Question 42-4
> Explain how forwarding reduces stalls and state one case that it cannot fix. [3]
>
> > [!mine]- Mark scheme
> > - a result is sent directly from the output of a later stage to the input of the execute stage ✓
> > - so the next instruction need not wait for the value to be written to the register file ✓
> > - a load followed directly by an instruction that uses the value still needs one stall ✓
>
>
> ### Question 42-5
> Why are data moved in blocks and not single bytes? [2]
>
> > [!mine]- Model answer
> > Programs have spatial locality, so nearby bytes are likely to be needed soon, and one long transfer is cheaper than many short ones.
>
>
> ### Question 42-6
> Why does each cache line store a tag? [2]
>
> > [!mine]- Model answer
> > Many memory blocks map to the same set, so the tag is needed to tell which one is present.
>
>
> ### Question 42-7
> Why can a load-use hazard not be removed by forwarding alone? [2]
>
> > [!mine]- Model answer
> > The loaded value exists only at the end of the memory stage, but the next instruction needs it at the start of its execute stage, one cycle earlier.
>
>
> ### Question 42-8
> Why does a write-back cache use less bandwidth than a write-through cache? [2]
>
> > [!mine]- Model answer
> > Several writes to the same block are combined into one transfer when the block is evicted.
>
>
> ### Question 42-9
> Why does a 2-bit predictor beat a 1-bit predictor on loops? [3]
>
> > [!mine]- Model answer
> > One unusual outcome at the loop exit does not change its strong prediction, so it is still right when the loop is next entered.
>
>
> ### Question 42-10
> True or false? A larger block size always lowers the miss rate. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Beyond a point there are too few blocks, and useful data is evicted.
>
>
> ### Question 42-11
> True or false? Pipelining shortens the time for one instruction. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It raises throughput. A single instruction takes slightly longer because of the register overhead.
>
>
> ### Question 42-12
> True or false? In a direct-mapped cache there is no choice of which line to evict. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Each block has exactly one place to go.
>
>
> ### Question 42-13
> True or false? A cache with a 99% hit rate has a third as many misses as one with 97%. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The miss rates are 1% and 3%.
>
>
> ### Question 42-14
> True or false? The tag is the lowest part of the address. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The tag is the highest part. The offset is the lowest.
>
>
> ### Question 42-15
> True or false? Fully associative caches have no conflict misses. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Any block can go in any line, so misses are compulsory or capacity misses.
>
>
> ### Question 42-16
> True or false? With forwarding, no data hazard ever causes a stall. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** An instruction that uses a value loaded by the one before it still waits one cycle.
>
>
> ### Question 42-17
> An 8 KiB 8-way set-associative cache has 64-byte blocks. Addresses have 32 bits and 1 KiB = 1024 bytes. How many bits are in the tag field? [3]
>
> > [!mine]- Worked answer
> > Offset: 64 = $2^{6}$, so 6 bits.
> > Sets: 8192 / (64 × 8) = 16 = $2^{4}$, so the index has 4 bits.
> > Tag: 32 - 4 - 6 = 22 bits.
> > The tag field has 22 bits.
> > **Answer: $22$**
>
>
> ### Question 42-18
> A cache has 16 sets and 32-byte blocks. For the byte address 4033 (decimal), what is the tag, in decimal? [2]
>
> > [!mine]- Worked answer
> > Block number: 4033 // 32 = 126, with offset 1.
> > Set index: 126 mod 16 = 14.
> > Tag: 126 // 16 = 7.
> > The tag is 7.
> > **Answer: $7$**
>
>
> ### Question 42-19
> A direct-mapped cache with 4 lines has 16-byte blocks and starts empty. The byte addresses 236, 380, 220, 368, 360, 228, 372, 220 are read in that order. Write H for a hit or M for a miss for each access, separated by commas. [4]
>
> > [!mine]- Worked answer
> > Block numbers: 14, 23, 13, 23, 22, 14, 23, 13.
> > Set for each (block mod 4): 2, 3, 1, 3, 2, 2, 3, 1.
> > Result of each access: M, M, M, H, M, M, H, H.
> > **Answer: $\texttt{M,\ M,\ M,\ H,\ M,\ M,\ H,\ H}$**
>
>
> ### Question 42-20
> L1 has a hit time of 2 cycles and a miss rate of 3%. L2 has a hit time of 12 cycles, and 50% of the accesses that reach it miss. Memory takes a further 100 cycles. What is the average memory access time in cycles? [3]
>
> > [!mine]- Worked answer
> > L2: 12 + 0.5 × 100 = 62 cycles.
> > L1: 2 + 0.03 × 62.
> > AMAT = 3.86 cycles.
> > **Answer: $3.86$**
>
>
> ### Question 42-21
> The stages of a pipeline take 190, 140, 230, 180 ps, and the registers between stages add 20 ps to each cycle. Without a pipeline an instruction takes the sum of the stage times. What speedup does the pipeline approach for a very long program with no stalls? [3]
>
> > [!mine]- Worked answer
> > Without a pipeline: 740 ps per instruction.
> > Clock period: 230 + 20 = 250 ps.
> > Speedup: 740 / 250 = 2.96.
> > **Answer: $2.96$**
>
>
> ### Question 42-22
> This code runs on the classic five-stage pipeline (IF, ID, EX, MEM, WB). The first register named is the destination.
> ```text
> load r1, 0(r8)
> sub  r1, r8, r7
> load r3, 0(r1)
> add  r4, r3, r3
> ```
> Results are forwarded, so only an instruction that uses a loaded value straight after the load must wait (1 cycle). How many stall cycles are needed in total? [3]
>
> > [!mine]- Worked answer
> > Instruction 4 waits 1 cycle for a register.
> > Total stalls: 1.
> > **Answer: $1$**
>
>
> ### Question 42-23
> A program runs 4 billion instructions (1 billion = 1000000000) with a CPI of 1.2 on a 4 GHz processor. How many seconds does it take? [2]
>
> > [!mine]- Worked answer
> > Cycles: 4 × 1.2 = 4.8 billion.
> > Divide by 4 billion cycles per second.
> > Time = 1.2 s.
> > **Answer: $1.2\text{ s}$**
>
>
> ### Question 42-24
> A 2-bit counter (0 to 3) predicts taken when it is 2 or 3. It rises by 1 after a taken branch and falls by 1 after one that is not taken, staying between 0 and 3. It starts at 1. The outcomes of one branch are N, T, T, N, N, T, T, T (T = taken, N = not taken). How many predictions are wrong? [3]
>
> > [!mine]- Worked answer
> > Predictions: N, N, N, T, N, N, N, T.
> > Outcomes: N, T, T, N, N, T, T, T.
> > They differ in 5 places.
> > **Answer: $5$**
>
>
> ### Question 42-25
> A 32 KiB 2-way set-associative cache has 16-byte blocks. Addresses have 32 bits and 1 KiB = 1024 bytes. How many bits are in the index field? [3]
>
> > [!mine]- Worked answer
> > Offset: 16 = $2^{4}$, so 4 bits.
> > Sets: 32768 / (16 × 2) = 1024 = $2^{10}$, so the index has 10 bits.
> > Tag: 32 - 10 - 4 = 18 bits.
> > The index field has 10 bits.
> > **Answer: $10$**
>
>
> ### Question 42-26
> A cache has 32 sets and 32-byte blocks. For the byte address 2288 (decimal), what is the set index, in decimal? [2]
>
> > [!mine]- Worked answer
> > Block number: 2288 // 32 = 71, with offset 16.
> > Set index: 71 mod 32 = 7.
> > Tag: 71 // 32 = 2.
> > The set index is 7.
> > **Answer: $7$**
>
>
> ### Question 42-27
> A direct-mapped cache with 4 lines has 8-byte blocks and starts empty. The byte addresses 164, 24, 24, 88, 28, 24, 164 are read in that order. How many of the accesses are hits? [4]
>
> > [!mine]- Worked answer
> > Block numbers: 20, 3, 3, 11, 3, 3, 20.
> > Set for each (block mod 4): 0, 3, 3, 3, 3, 3, 0.
> > Result of each access: M, M, H, M, M, H, H.
> > Hits: 3.
> > **Answer: $3$**
>
>
> ### Question 42-28
> L1 has a hit time of 4 cycles and a miss rate of 8%. L2 has a hit time of 10 cycles, and 10% of the accesses that reach it miss. Memory takes a further 200 cycles. What is the average memory access time in cycles? [3]
>
> > [!mine]- Worked answer
> > L2: 10 + 0.1 × 200 = 30 cycles.
> > L1: 4 + 0.08 × 30.
> > AMAT = 6.4 cycles.
> > **Answer: $6.4$**
>
>
> ### Question 42-29
> The stages of a pipeline take 180, 270, 140, 200, 260 ps, and the registers between stages add 20 ps to each cycle. Without a pipeline an instruction takes the sum of the stage times. What speedup does the pipeline approach for a very long program with no stalls? [3]
>
> > [!mine]- Worked answer
> > Without a pipeline: 1050 ps per instruction.
> > Clock period: 270 + 20 = 290 ps.
> > Speedup: 1050 / 290 = 3.621.
> > **Answer: $3.621$**
>
>
> ### Question 42-30
> This code runs on the classic five-stage pipeline (IF, ID, EX, MEM, WB). The first register named is the destination.
> ```text
> add  r3, r6, r4
> load r4, 0(r3)
> add  r3, r8, r5
> ```
> There is no forwarding. Registers are written in the first half of a cycle and read in the second half, so an instruction directly after the one it depends on waits 2 cycles, and one with a single instruction in between waits 1 cycle. How many stall cycles are needed in total? [3]
>
> > [!mine]- Worked answer
> > Instruction 2 waits 2 cycles for a register.
> > Total stalls: 2.
> > **Answer: $2$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
