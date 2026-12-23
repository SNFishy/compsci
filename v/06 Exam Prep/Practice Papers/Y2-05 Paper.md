---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y2-05"
marks: 80
type: "paper"
markscheme: "Y2-05 Mark Scheme"
chapters: [29, 30, 31, 32, 33, 34, 35, 36, 38]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-05"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-05 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y2-05 · University computer science, second year
> **University Year 2 examination · Paper 5**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y2-05 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y2-05 Paper.md", "code": "Y2-05", "mins": 120, "qs": [[1, 6], [2, 7], [3, 7], [4, 8], [5, 10], [6, 12], [7, 12], [8, 13], [9, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y2-05", "paper": "06 Exam Prep/Practice Papers/Y2-05 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-05", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y2-05 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y2-05 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y2-05 Mark Scheme.md", "code": "Y2-05", "marks": 80})
```

<span class="xq">1</span> This question is about **processes and system calls**.

<span class="xp">(a)</span> 
```python
import os
x = 19
pid = os.fork()
if pid == 0:
    x = x + 5
else:
    os.wait()
    x = x + 4
x = x + 5
print(x)
```
The fork succeeds. Give the two numbers in the order in which they appear on the screen, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A program writes 50000 records. Each write system call has an overhead of 300 ns. With buffering, one call writes 200 records. How many milliseconds of overhead does buffering save? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **graph algorithms**.

<span class="xp">(a)</span> A directed graph has the vertices A, B, C, D, E, F and the edges A to B, C to A, C to E, D to C, D to F, F to A. Kahn's algorithm repeatedly removes a vertex with in-degree 0, choosing the first in alphabetical order when there are several. Give the topological order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An undirected graph has the edges AB, AD, BC, BF, CD, CE, CF, DF. A recursive depth-first search starts at F and tries neighbours in alphabetical order. List the vertices in the order they are finished (when the call for that vertex returns), separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **virtual memory**.

<span class="xp">(a)</span> A TLB lookup takes 2 ns and a memory access takes 60 ns. The page table has 1 level, each needing one memory access on a TLB miss. The TLB hit rate is 80% and there are no page faults or data caches. What is the effective access time in ns? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A process has 4 page frames, all empty at the start, and uses pages 5, 3, 2, 5, 2, 5, 1, 4, 3, 2 in this order. How many page faults occur with least recently used (LRU)? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **concurrency and synchronisation**.

<span class="xp">(a)</span> A semaphore starts at 1. These calls happen in order: T1 acquire, T1 release, T2 acquire, T2 release, T3 acquire, T3 release, T4 acquire. A release wakes the thread that has waited longest, if there is one, and otherwise adds 1 to the counter. What is the value of the counter at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Thread 1 runs 7 atomic steps and thread 2 runs 3 atomic steps. The steps of each thread stay in their own order. In how many different orders can all the steps be interleaved? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> The shared variable x is 47. Thread A runs `x += 3` and thread B runs `x += 11` without a lock. Each statement is a read of x followed by a write of the new value. The steps happen in this order: A reads, B reads, A writes, B writes. What is the final value of x? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **routing and the network layer**.

<span class="xp">(a)</span> A link state router A has this map (undirected links with costs): A-B 6, A-C 1, A-E 2, C-D 6. What is the least cost from A to D? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Router X has neighbours A (link cost 6), B (link cost 4), C (link cost 6), D (link cost 9). Their advertised distances to network Z are A: 9, B: 1, C: 2, D: 12. Which neighbour does X choose as its next hop to Z? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> An IPv4 packet of 2520 bytes, including a 20-byte header, must cross a link with an MTU of 800 bytes. Every fragment also has a 20-byte header. How many fragments are needed? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> How many usable host addresses are there in the subnet 192.168.199.48/29? (Leave out the network and broadcast addresses.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **file systems and storage**.

<span class="xp">(a)</span> 4 disks of 12 TB each are combined using RAID 1 (mirrored pairs). What is the usable capacity in TB? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> One disk in a RAID 5 array has failed. The surviving data blocks in a stripe are `01110110`, `01110100` and the parity is `11011111`. Find the missing block. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Blocks are 4096 bytes, pointers are 4 bytes, and an inode has 10 direct pointers, then one single and one double indirect pointer. The inode is already in memory and nothing else is cached. How many disk blocks must be read to fetch the byte at offset 883978418 of the file (count the data block)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> An inode has 8 direct pointers, one single indirect pointer and one double indirect pointer. Blocks are 1024 bytes and each pointer is 4 bytes. How many data blocks can the largest file have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> Garbage collection on an SSD always reclaims blocks in which 60% of the pages are still live. Using $W = 1/(1-u)$, find the write amplification. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **greedy algorithms**.

<span class="xp">(a)</span> One machine runs these jobs from time 0 without gaps, given as (length, deadline): (4, 14), (1, 16), (6, 17). The lateness of a job is its finish time minus its deadline, or 0 if it is not late. What is the smallest possible value of the largest lateness? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The symbols A, B, C, D occur 1, 21, 18, 13 times in a message (in that order). How many bits does a Huffman code save compared with a fixed-length code of 2 bits per symbol (ignore the code table)? <span class="xm">[5]</span>

> [!answerlines|6]
>

<span class="xp">(c)</span> Requests for a room are given as (start, finish): (2, 4), (13, 16), (15, 20), (15, 19), (6, 10), (3, 6), (11, 14). A request may start exactly when another ends. What is the largest number of requests that can be accepted? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **CPU scheduling**.

<span class="xp">(a)</span> These jobs arrive at the times shown: A (arrival 0, burst 1), B (arrival 2, burst 2), C (arrival 3, burst 7), D (arrival 6, burst 3). Shortest remaining time first (pre-emptive) is used, and context switches take no time. Ties go to the job that arrived first. What is the average turnaround time? <span class="xm">[5]</span>

> [!answerlines|6]
>

<span class="xp">(b)</span> A round robin scheduler has a quantum of 8 ms and a context switch time of 0.5 ms. 9 CPU-bound processes always use their full quantum. What percentage of the time does the CPU do useful work? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> These jobs all arrive at time 0, in the order shown: A (burst 4), B (burst 4), C (burst 6). First come, first served is used, and context switches take no time. Ties go to the job that arrived first, then to alphabetical order. What is the average turnaround time? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A job arrives at time 11 ms, first runs at 16 ms and finishes at 28 ms. It needs 7 ms of CPU time and does no input or output. What is its turnaround time in ms? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Discuss when dynamic programming is a better choice than a greedy algorithm or plain recursion. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
