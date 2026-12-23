---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y2-07"
marks: 80
type: "paper"
markscheme: "Y2-07 Mark Scheme"
chapters: [29, 30, 31, 32, 33, 34, 35, 36, 37]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-07"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-07 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y2-07 · University computer science, second year
> **University Year 2 examination · Paper 7**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y2-07 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y2-07 Paper.md", "code": "Y2-07", "mins": 120, "qs": [[1, 3], [2, 7], [3, 7], [4, 8], [5, 9], [6, 9], [7, 9], [8, 11], [9, 11], [10, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y2-07", "paper": "06 Exam Prep/Practice Papers/Y2-07 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-07", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y2-07 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y2-07 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y2-07 Mark Scheme.md", "code": "Y2-07", "marks": 80})
```

<span class="xq">1</span> This question is about **greedy algorithms**.

<span class="xp">(a)</span> Requests for a room are given as (start, finish): (3, 4), (1, 5), (4, 9), (10, 13), (14, 15), (5, 12). A request may start exactly when another ends. What is the largest number of requests that can be accepted? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **graph algorithms**.

<span class="xp">(a)</span> An undirected graph has the edges AB, AC, AD, AE, AF, DE, EG, FG. A recursive depth-first search starts at E and tries neighbours in alphabetical order. List the vertices in the order they are first visited, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A directed graph has the vertices A, B, C, D, E, F and the edges B to C, B to E, B to F, D to C, E to C, E to D, E to F, F to A, F to C. Kahn's algorithm repeatedly removes a vertex with in-degree 0, choosing the first in alphabetical order when there are several. Give the topological order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **CPU scheduling**.

<span class="xp">(a)</span> These jobs arrive at the times shown: A (arrival 0, burst 5), B (arrival 1, burst 1), C (arrival 2, burst 3), D (arrival 6, burst 9). Shortest remaining time first (pre-emptive) is used, and context switches take no time. Ties go to the job that arrived first. What is the average turnaround time? <span class="xm">[5]</span>

> [!answerlines|6]
>

<span class="xp">(b)</span> A job arrives at time 20 ms, first runs at 22 ms and finishes at 41 ms. It needs 11 ms of CPU time and does no input or output. What is its waiting time in ms? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **file systems and storage**.

<span class="xp">(a)</span> A hard disk spins at 15000 RPM with an average seek time of 4 ms and a transfer rate of 160 MB/s. Find the average time in ms to read one random block of 500 kB. (1 kB = 1000 bytes, 1 MB = 1000000 bytes.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A computer writes 400 GB to an SSD. Garbage collection copies a further 120 GB inside the drive. What is the write amplification? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> An inode has 14 direct pointers, one single indirect pointer. Blocks are 8192 bytes and each pointer is 8 bytes. How many data blocks can the largest file have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **TCP and UDP**.

<span class="xp">(a)</span> A TCP Reno connection starts with `cwnd` = 1 and `ssthresh` = 16 segments. In slow start `cwnd` doubles each round trip but does not go above `ssthresh`. After that it rises by 1 each round trip. At the end of round trip 7, three duplicate ACKs arrive. List `cwnd` for round trips 1 to 11. (After duplicate ACKs, `cwnd` continues from the new `ssthresh`. After a timeout it restarts at 1.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A TCP sender has SRTT = 120 ms and RTTVAR = 20 ms. A new sample of 240 ms arrives. Update RTTVAR first with $\beta = 1/4$ (using the old SRTT), then SRTT with $\alpha = 1/8$. What is the new RTO = SRTT + 4 × RTTVAR in ms, ignoring any minimum? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A path has a rate of 1000 Mbit/s and a round-trip time of 150 ms. What window, in bytes, is needed to keep it full? (1 Mbit = 1000000 bits.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **processes and system calls**.

<span class="xp">(a)</span> 
```python
import os
total = 0
for i in range(3):
    if os.fork() == 0:
        os._exit(i * 6 + 3)
for i in range(3):
    pid, status = os.wait()
    total += os.waitstatus_to_exitcode(status)
print(total)
```
All the forks succeed. What does the program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
import os
x = 13
pid = os.fork()
if pid == 0:
    x = x - 7
else:
    os.wait()
    x = x + 4
x = x + 3
print(x)
```
The fork succeeds. Give the two numbers in the order in which they appear on the screen, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
import os
for i in range(5):
    os.fork()
if os.fork() == 0:
    os.fork()
print('x')
```
All calls to fork succeed. How many new processes are created, not counting the original? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **virtual memory**.

<span class="xp">(a)</span> Pages are 4 KiB (4096 bytes). The page table maps pages 0 to 7 to frames 0xB, 0xE, 0x5, 0x9, 0x4, 0x2, 0xF, 0xC in that order. What is the physical address, in hex, for the virtual address 0x5562? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A memory access normally takes 80 ns. One access in 200000 causes a page fault, which takes 4 ms to service in total. What is the effective access time in ns, to 3 significant figures? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A 39-bit virtual address is split into three 9-bit indices (level 1 first, from the most significant end) and a 12-bit offset. For the address 0x589C8E0C5, what is the level 2 index in decimal? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **dynamic programming**.

<span class="xp">(a)</span> There are plenty of coins of 1, 3, 5. What is the smallest number of coins that make 16? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> What is the length of the longest common subsequence of `CCDDD` and `DACBCDD`? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Numbers are chosen from the list `[16, 3, 17, 15, 6, 13]` so that no two chosen numbers are next to each other in the list. What is the largest possible sum? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question is about **concurrency and synchronisation**.

<span class="xp">(a)</span> In a program with the threads T1, T2, T3, T4, T5, T1 waits for T4, T2 waits for T4, T3 waits for T1, T4 waits for T2, T5 waits for T4. How many threads are in a cycle of waiting? (Answer 0 if there is no deadlock.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A semaphore starts at 3. These calls happen in order: T1 acquire, T2 acquire, T3 acquire, T4 acquire, T1 release, T4 release, T3 release, T2 release. A release wakes the thread that has waited longest, if there is one, and otherwise adds 1 to the counter. What is the value of the counter at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The shared variable x is 20. Thread A runs `x += 22` once and thread B runs `x += 3` once, without a lock. Each statement is a read of x followed by a write. What is the largest possible final value of x? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Thread 1 runs 5 atomic steps and thread 2 runs 2 atomic steps. The steps of each thread stay in their own order. In how many different orders can all the steps be interleaved? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">10</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Discuss whether a small company should use RAID 5, RAID 1 or RAID 0 for a database that performs many small random writes. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
