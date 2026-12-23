---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 34
page: "paper"
paper: "CH34"
marks: 60
type: "paper"
markscheme: "34 Mark Scheme"
chapters: [34]
tags: ["oc/paper", "oc/ch34"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 34"]]})
```

> [!tabs]
> [[34 Source Notes|Source]] [[34 Simple Notes|Simple]] [[34 Derivations|Proofs]] [[34 Flashcards|Flashcards]] [[34 Practice Questions|Questions]] **Paper** [[34 Mark Scheme|Mark scheme]] [[34 Definitions|Defs]] [[34 Equations|Eqns]] [[33 Exam Paper|◀ 33]] [[35 Exam Paper|35 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/34 Virtual memory/34 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH34 · Chapter paper
> **Chapter 34: Virtual memory**
> Time allowed: **1 hour** · Total: **60 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[34 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/34 Virtual memory/34 Exam Paper.md", "code": "CH34", "mins": 60, "qs": [[1, 12], [2, 11], [3, 10], [4, 11], [5, 10], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH34", "paper": "01 Chapters/34 Virtual memory/34 Exam Paper.md", "marks": 60, "mins": 60, "chapter": 34})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH34", "where": "paper", "marks": 60, "ms": "01 Chapters/34 Virtual memory/34 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/34 Virtual memory/34 Exam Paper.md", "ms": "01 Chapters/34 Virtual memory/34 Mark Scheme.md", "code": "CH34", "marks": 60})
```

<span class="xq">1</span> This question is about **effective access time**.

<span class="xp">(a)</span> A TLB lookup takes 5 ns and a memory access takes 50 ns. The page table has 2 levels, each needing one memory access on a TLB miss. The TLB hit rate is 95% and there are no page faults or data caches. What is the effective access time in ns? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A process has 3 page frames, all empty at the start, and uses pages 3, 4, 1, 6, 3, 5, 2, 3, 4, 6 in this order. How many page faults occur with least recently used (LRU)? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A TLB has 1024 entries and pages are 8 KiB. What is the TLB reach in KiB? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Virtual addresses have 32 bits, pages are 2 KiB and each page table entry takes 4 bytes. How large is a single-level page table, in MiB? (1 KiB = 1024 bytes, 1 MiB = 1024 KiB.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **page table size**.

<span class="xp">(a)</span> Virtual addresses have 36 bits, pages are 1 KiB and each page table entry takes 8 bytes. How large is a single-level page table, in MiB? (1 KiB = 1024 bytes, 1 MiB = 1024 KiB.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A system has pages of 1024 bytes. Page 6 is stored in frame 14. What is the physical address, in decimal, for the virtual address 6252? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Pages are 4 KiB (4096 bytes). The page table maps pages 0 to 7 to frames 0xA, 0xD, 0x5, 0x7, 0xB, 0xC, 0xE, 0x6 in that order. What is the physical address, in hex, for the virtual address 0x473B? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A TLB has 1024 entries and pages are 2048 KiB. What is the TLB reach in KiB? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **effective access time**.

<span class="xp">(a)</span> A TLB lookup takes 1 ns and a memory access takes 120 ns. The page table has 3 levels, each needing one memory access on a TLB miss. The TLB hit rate is 99% and there are no page faults or data caches. What is the effective access time in ns? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Virtual addresses have 32 bits, pages are 8 KiB and each page table entry takes 4 bytes. How large is a single-level page table, in MiB? (1 KiB = 1024 bytes, 1 MiB = 1024 KiB.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A process has 3 page frames, all empty at the start, and uses pages 4, 5, 1, 2, 4, 3, 5, 2, 4, 3 in this order. How many page faults occur with least recently used (LRU)? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **page table size**.

<span class="xp">(a)</span> Virtual addresses have 38 bits and pages are 16 KiB (1 KiB = 1024 bytes). How many bits of the address are the virtual page number? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A TLB lookup takes 3 ns and a memory access takes 80 ns. The page table has 1 level, each needing one memory access on a TLB miss. The TLB hit rate is 95% and there are no page faults or data caches. What is the effective access time in ns? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A 39-bit virtual address is split into three 9-bit indices (level 1 first, from the most significant end) and a 12-bit offset. For the address 0x3D1F0D909, what is the level 3 index in decimal? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Pages are 4 KiB (4096 bytes). The page table maps pages 0 to 7 to frames 0xB, 0xD, 0xE, 0xF, 0x8, 0x3, 0x6, 0x5 in that order. What is the physical address, in hex, for the virtual address 0x4BB0? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **page replacement**.

<span class="xp">(a)</span> A process has 4 page frames, all empty at the start, and uses pages 4, 6, 1, 6, 3, 6, 5, 1, 4, 3 in this order. How many page faults occur with least recently used (LRU)? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A TLB lookup takes 3 ns and a memory access takes 50 ns. The page table has 1 level, each needing one memory access on a TLB miss. The TLB hit rate is 80% and there are no page faults or data caches. What is the effective access time in ns? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Virtual addresses have 38 bits, pages are 4 KiB and each page table entry takes 4 bytes. How large is a single-level page table, in MiB? (1 KiB = 1024 bytes, 1 MiB = 1024 KiB.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Discuss the advantages and costs of virtual memory. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
