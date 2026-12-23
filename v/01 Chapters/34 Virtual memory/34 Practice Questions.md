---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 34
page: "questions"
tags: ["oc/ch34", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 34"]]})
```

> [!tabs]
> [[34 Source Notes|Source]] [[34 Simple Notes|Simple]] [[34 Derivations|Proofs]] [[34 Flashcards|Flashcards]] **Questions** [[34 Exam Paper|Paper]] [[34 Definitions|Defs]] [[34 Equations|Eqns]] [[33 Practice Questions|◀ 33]] [[35 Practice Questions|35 ▶]]

# 34 · Practice Questions

> [!lede]
> 30 questions for chapter 34

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 34})
```

> [!list]- Show all 30 questions as one long list (for searching or printing)
> ### Question 34-1
> Describe what happens when a program uses an address whose page is not in memory. [5]
>
> > [!mine]- Mark scheme
> > - The MMU finds that the valid bit is 0 and causes a page fault ✓
> > - The kernel checks that the access is legal ✓
> > - It finds a free frame, evicting a page if necessary ✓
> > - It loads the page from disk and updates the page table entry ✓
> > - The instruction is run again ✓
>
>
> ### Question 34-2
> Explain the purpose of the TLB. [3]
>
> > [!mine]- Mark scheme
> > - The page table is in main memory, so each access would need an extra memory read ✓
> > - The TLB is a small fast cache of recent translations ✓
> > - Because of locality most translations are found there, so the extra read is usually avoided ✓
>
>
> ### Question 34-3
> Compare FIFO and LRU page replacement. [3]
>
> > [!mine]- Mark scheme
> > - FIFO evicts the page that was loaded longest ago and LRU evicts the page that was used longest ago ✓
> > - LRU usually has fewer faults because it takes account of recent use ✓
> > - FIFO is simpler to implement but can show Belady's anomaly ✓
>
>
> ### Question 34-4
> State two advantages and one disadvantage of a multi-level page table. [3]
>
> > [!mine]- Mark scheme
> > - It saves memory because tables for unused regions are not created ✓
> > - Its parts can be placed in any free frames, so no large block of contiguous memory is needed ✓
> > - A TLB miss needs several memory reads ✓
>
>
> ### Question 34-5
> Why does paging protect processes from each other? [2]
>
> > [!mine]- Model answer
> > Each process has its own page table, set up by the kernel. A process can reach only the frames in its own table, and it cannot change the table in user mode.
>
>
> ### Question 34-6
> Why does a TLB work so well? [2]
>
> > [!mine]- Model answer
> > Programs have locality, so most accesses are to pages used recently. One entry covers a whole page of many addresses.
>
>
> ### Question 34-7
> Why does a multi-level table save memory? [2]
>
> > [!mine]- Model answer
> > Most of an address space is unused. One invalid entry at a high level stands for a large empty region, so no lower tables are needed for it.
>
>
> ### Question 34-8
> Why is exact LRU not used for page replacement? [3]
>
> > [!mine]- Model answer
> > It would need to update an order or a time stamp on every memory access, which is far too slow. The clock algorithm approximates it with one bit.
>
>
> ### Question 34-9
> Why does running more programs sometimes make a computer do less work? [2]
>
> > [!mine]- Model answer
> > If their working sets do not fit in memory, pages are evicted and needed again at once. The disk becomes busy and the CPU waits.
>
>
> ### Question 34-10
> True or false? A page and a page frame always have the same size. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** That is why any page fits in any frame.
>
>
> ### Question 34-11
> True or false? Every page fault means that the program has an error. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Most faults simply ask the kernel to load a page. Only illegal accesses are errors.
>
>
> ### Question 34-12
> True or false? The page offset is translated by the page table. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Only the page number is translated. The offset is copied.
>
>
> ### Question 34-13
> True or false? A larger page size increases the TLB reach. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Each entry covers more memory.
>
>
> ### Question 34-14
> True or false? LRU never causes more faults than FIFO. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** LRU is usually better, but there are reference strings where FIFO has fewer faults.
>
>
> ### Question 34-15
> True or false? Paging removes all fragmentation. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It removes external fragmentation, but the last page of a region may be partly unused.
>
>
> ### Question 34-16
> True or false? A dirty page can be evicted without writing it to disk. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Its changes would be lost, so it must be written first.
>
>
> ### Question 34-17
> Pages are 4 KiB (4096 bytes). The page table maps pages 0 to 7 to frames 0xD, 0xA, 0xE, 0x4, 0x6, 0x7, 0x1, 0x8 in that order. What is the physical address, in hex, for the virtual address 0x5E0D? [3]
>
> > [!mine]- Worked answer
> > 4 KiB pages have a 12-bit offset, which is the last 3 hex digits.
> > The page number is 5 and the offset is 0xE0D.
> > Page 5 is in frame 0x7.
> > The physical address is 0x7E0D.
> > **Answer: $\texttt{7E0D}$**
>
>
> ### Question 34-18
> A system has pages of 1000 bytes. What is the page offset of the virtual address 6993? [2]
>
> > [!mine]- Worked answer
> > The offset is the remainder when the address is divided by 1000.
> > 6993 = 6 x 1000 + 993, so the offset is 993.
> > **Answer: $993$**
>
>
> ### Question 34-19
> Virtual addresses have 34 bits, pages are 2 KiB and each page table entry takes 8 bytes. How large is a single-level page table, in MiB? (1 KiB = 1024 bytes, 1 MiB = 1024 KiB.) [3]
>
> > [!mine]- Worked answer
> > The offset has 11 bits, so there are 2^23 pages.
> > The table takes 2^23 x 8 = 67108864 bytes.
> > Divide by 2^20 = 1048576 to get 64 MiB.
> > **Answer: $64$**
>
>
> ### Question 34-20
> A TLB lookup takes 3 ns and a memory access takes 50 ns. The page table has 3 levels, each needing one memory access on a TLB miss. The TLB hit rate is 85% and there are no page faults or data caches. What is the effective access time in ns? [3]
>
> > [!mine]- Worked answer
> > A hit costs 3 + 50 = 53 ns.
> > A miss costs 3 + 3 x 50 + 50 = 203 ns.
> > 0.85 x 53 + 0.15 x 203 = 75.5 ns.
> > **Answer: $75.5\text{ ns}$**
>
>
> ### Question 34-21
> A memory access normally takes 200 ns. One access in 10000 causes a page fault, which takes 8 ms to service in total. What is the effective access time in ns, to 3 significant figures? [3]
>
> > [!mine]- Worked answer
> > 8 ms = 8000000 ns.
> > Faults add 8000000 / 10000 = 800 ns on average.
> > The rest add (1 - 1/10000) x 200, which is about 200 ns.
> > The total is about 1000 ns.
> > **Answer: $1000\text{ ns}$**
>
>
> ### Question 34-22
> A process has 3 page frames, all empty at the start, and uses pages 2, 1, 5, 4, 3, 5, 4, 3, 2, 3 in this order. How many page faults occur with first in, first out (FIFO)? [4]
>
> > [!mine]- Worked answer
> > 2: fault. 1: fault. 5: fault. 4: fault, evict 2.
> > 3: fault, evict 1. 5: hit. 4: hit. 3: hit.
> > 2: fault, evict 5. 3: hit.
> > There are 6 page faults.
> > **Answer: $6$**
>
>
> ### Question 34-23
> A 39-bit virtual address is split into three 9-bit indices (level 1 first, from the most significant end) and a 12-bit offset. For the address 0x22ACC5680, what is the level 3 index in decimal? [3]
>
> > [!mine]- Worked answer
> > In binary: 000001000 101010110 011000101 011010000000.
> > The level 3 index is 011000101.
> > In decimal this is 197.
> > **Answer: $197$**
>
>
> ### Question 34-24
> A TLB has 32 entries and pages are 16 KiB. What is the TLB reach in KiB? [2]
>
> > [!mine]- Worked answer
> > The reach is the number of entries times the page size.
> > 32 x 16 = 512 KiB.
> > **Answer: $512$**
>
>
> ### Question 34-25
> Pages are 4 KiB (4096 bytes). The page table maps pages 0 to 7 to frames 0x3, 0x6, 0x8, 0xF, 0x1, 0xD, 0x9, 0x2 in that order. What is the physical address, in hex, for the virtual address 0x3A0E? [3]
>
> > [!mine]- Worked answer
> > 4 KiB pages have a 12-bit offset, which is the last 3 hex digits.
> > The page number is 3 and the offset is 0xA0E.
> > Page 3 is in frame 0xF.
> > The physical address is 0xFA0E.
> > **Answer: $\texttt{FA0E}$**
>
>
> ### Question 34-26
> A system has pages of 100 bytes. What is the page offset of the virtual address 389? [2]
>
> > [!mine]- Worked answer
> > The offset is the remainder when the address is divided by 100.
> > 389 = 3 x 100 + 89, so the offset is 89.
> > **Answer: $89$**
>
>
> ### Question 34-27
> Virtual addresses have 32 bits and pages are 2 KiB (1 KiB = 1024 bytes). How many bits of the address are the virtual page number? [2]
>
> > [!mine]- Worked answer
> > The page size is 2^11 bytes, so the offset has 11 bits.
> > 32 - 11 = 21 bits.
> > **Answer: $21$**
>
>
> ### Question 34-28
> A TLB lookup takes 3 ns and a memory access takes 120 ns. The page table has 2 levels, each needing one memory access on a TLB miss. The TLB hit rate is 99% and there are no page faults or data caches. What is the effective access time in ns? [3]
>
> > [!mine]- Worked answer
> > A hit costs 3 + 120 = 123 ns.
> > A miss costs 3 + 2 x 120 + 120 = 363 ns.
> > 0.99 x 123 + 0.01 x 363 = 125.4 ns.
> > **Answer: $125.4\text{ ns}$**
>
>
> ### Question 34-29
> A memory access normally takes 200 ns. One access in 100000 causes a page fault, which takes 5 ms to service in total. What is the effective access time in ns, to 3 significant figures? [3]
>
> > [!mine]- Worked answer
> > 5 ms = 5000000 ns.
> > Faults add 5000000 / 100000 = 50 ns on average.
> > The rest add (1 - 1/100000) x 200, which is about 200 ns.
> > The total is about 250 ns.
> > **Answer: $250\text{ ns}$**
>
>
> ### Question 34-30
> A process has 4 page frames, all empty at the start, and uses pages 5, 1, 2, 4, 6, 3, 1, 5, 6 in this order. How many page faults occur with first in, first out (FIFO)? [4]
>
> > [!mine]- Worked answer
> > 5: fault. 1: fault. 2: fault. 4: fault.
> > 6: fault, evict 5. 3: fault, evict 1. 1: fault, evict 2. 5: fault, evict 4.
> > 6: hit.
> > There are 8 page faults.
> > **Answer: $8$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
