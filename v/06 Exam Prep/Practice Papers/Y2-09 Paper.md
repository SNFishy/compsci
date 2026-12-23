---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y2-09"
marks: 80
type: "paper"
markscheme: "Y2-09 Mark Scheme"
chapters: [31, 32, 33, 34, 35, 36, 38]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-09"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-09 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y2-09 · University computer science, second year
> **University Year 2 examination · Paper 9**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y2-09 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y2-09 Paper.md", "code": "Y2-09", "mins": 120, "qs": [[1, 6], [2, 8], [3, 11], [4, 11], [5, 12], [6, 13], [7, 13], [8, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y2-09", "paper": "06 Exam Prep/Practice Papers/Y2-09 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-09", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y2-09 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y2-09 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y2-09 Mark Scheme.md", "code": "Y2-09", "marks": 80})
```

<span class="xq">1</span> This question is about **routing and the network layer**.

<span class="xp">(a)</span> Router X has neighbours A (link cost 7), B (link cost 5), C (link cost 1), D (link cost 2). Their advertised distances to network Z are A: 14, B: 1, C: 4, D: 4. Which neighbour does X choose as its next hop to Z? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A host has the address 192.168.195.13/26. What is the network address of its subnet? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A subnet must hold 120 hosts. What is the longest prefix length that has room for them? Give just the number after the slash. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **concurrency and synchronisation**.

<span class="xp">(a)</span> A bounded buffer has room for 3 items and is empty at the start. These calls are made in order, each by a different thread: put, put, put, put, put, put, put, put. A put waits while the buffer is full and a get waits while it is empty. Waiting threads finish as soon as they can. How many items are in the buffer at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A semaphore starts at 1. These calls happen in order: T1 acquire, T2 acquire, T3 acquire, T4 acquire, T5 acquire, T6 acquire, T1 release, T2 release, T7 acquire. A release wakes the thread that has waited longest, if there is one, and otherwise adds 1 to the counter. How many threads are waiting at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Thread 1 runs 3 atomic steps and thread 2 runs 2 atomic steps. The steps of each thread stay in their own order. In how many different orders can all the steps be interleaved? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **processes and system calls**.

<span class="xp">(a)</span> A program writes 22000 records. Each write system call has an overhead of 100 ns. With buffering, one call writes 100 records. How many milliseconds of overhead does buffering save? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
import os
for i in range(3):
    os.fork()
if os.fork() == 0:
    os.fork()
    os.fork()
    os.fork()
print('x')
```
All calls to fork succeed. How many new processes are created, not counting the original? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
import os
x = 16
pid = os.fork()
if pid == 0:
    x = x * 9
else:
    os.wait()
    x = x + 6
x = x + 2
print(x)
```
The fork succeeds. Give the two numbers in the order in which they appear on the screen, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A program copies 3275 bytes from a file with read system calls that each return up to 4096 bytes, and each call fills the buffer except possibly the last. How many of these calls return data? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **file systems and storage**.

<span class="xp">(a)</span> Part of a file allocation table is `{2: 9, 3: -1, 5: -1, 7: 3, 9: 5, 14: 7, 20: 2}`, where each entry gives the next cluster and -1 marks the end of a file. A file starts at cluster 20. List its clusters in order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The disk head is at track 147. Requests arrive in this order: 129, 56, 81, 174, 133, 136. They are served in order of arrival (FCFS). List the tracks in the order they are served. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 12 disks of 4 TB each are combined using RAID 1 (mirrored pairs). What is the usable capacity in TB? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> An inode has 10 direct pointers, one single indirect pointer and one double indirect pointer. Blocks are 2048 bytes and each pointer is 8 bytes. How many data blocks can the largest file have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> Garbage collection on an SSD always reclaims blocks in which 50% of the pages are still live. Using $W = 1/(1-u)$, find the write amplification. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **dynamic programming**.

<span class="xp">(a)</span> In how many different ways can the amount 13 be made from coins of 1, 6, 8? There are plenty of each coin, and the order does not matter. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> What is the edit distance between `print` and `stone`? Insertions, deletions and substitutions of one character each cost 1. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Requests are given as (start, finish) with a value: (6, 10) value 6, (9, 15) value 5, (11, 16) value 12, (12, 17) value 5, (16, 19) value 6. Chosen requests must not overlap, but one may start exactly when another ends. What is the largest total value? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **CPU scheduling**.

<span class="xp">(a)</span> A scheduler predicts CPU bursts with an exponential average and alpha = 0.2. The first estimate is 8 ms, and the measured bursts are then 18, 21 ms. What is the estimate for the next burst, in ms? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> These jobs arrive at the times shown: A (arrival 0, burst 9), B (arrival 3, burst 4), C (arrival 6, burst 1). Shortest remaining time first (pre-emptive) is used, and context switches take no time. Ties go to the job that arrived first. What is the average waiting time? <span class="xm">[5]</span>

> [!answerlines|6]
>

<span class="xp">(c)</span> 5 processes share one CPU by round robin with a quantum of 20 ms. Each switch from one process to the next takes 0.2 ms, and every process always uses its full quantum. How many milliseconds pass between the end of one turn of a process and the start of its next turn? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A job arrives at time 20 ms, first runs at 20 ms and finishes at 34 ms. It needs 8 ms of CPU time and does no input or output. What is its response time in ms? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **virtual memory**.

<span class="xp">(a)</span> A 39-bit virtual address is split into three 9-bit indices (level 1 first, from the most significant end) and a 12-bit offset. For the address 0x36518DFA5, what is the level 3 index in decimal? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A memory access normally takes 80 ns. One access in 200000 causes a page fault, which takes 1 ms to service in total. What is the effective access time in ns, to 3 significant figures? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A TLB lookup takes 3 ns and a memory access takes 80 ns. The page table has 3 levels, each needing one memory access on a TLB miss. The TLB hit rate is 80% and there are no page faults or data caches. What is the effective access time in ns? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A TLB has 512 entries and pages are 2048 KiB. What is the TLB reach in KiB? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Virtual addresses have 36 bits and pages are 4 KiB (1 KiB = 1024 bytes). How many bits of the address are the virtual page number? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Discuss whether a small company should use RAID 5, RAID 1 or RAID 0 for a database that performs many small random writes. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
