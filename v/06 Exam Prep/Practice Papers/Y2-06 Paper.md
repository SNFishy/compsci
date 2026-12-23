---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y2-06"
marks: 80
type: "paper"
markscheme: "Y2-06 Mark Scheme"
chapters: [29, 30, 31, 32, 33, 34, 35, 36, 37]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-06"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-06 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y2-06 · University computer science, second year
> **University Year 2 examination · Paper 6**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y2-06 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y2-06 Paper.md", "code": "Y2-06", "mins": 120, "qs": [[1, 4], [2, 6], [3, 6], [4, 6], [5, 9], [6, 10], [7, 10], [8, 11], [9, 12], [10, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y2-06", "paper": "06 Exam Prep/Practice Papers/Y2-06 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-06", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y2-06 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y2-06 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y2-06 Mark Scheme.md", "code": "Y2-06", "marks": 80})
```

<span class="xq">1</span> This question is about **dynamic programming**.

<span class="xp">(a)</span> A bag can carry 6 kg. The items, given as (value, weight in kg), are (4, 5), (20, 4), (19, 4), (15, 2). Each can be taken whole at most once. What is the greatest total value? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **TCP and UDP**.

<span class="xp">(a)</span> A TCP sender has SRTT = 80 ms and RTTVAR = 4 ms. A new sample of 200 ms arrives. Update RTTVAR first with $\beta = 1/4$ (using the old SRTT), then SRTT with $\alpha = 1/8$. What is the new RTO = SRTT + 4 × RTTVAR in ms, ignoring any minimum? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A TCP connection has a window of 64000 bytes and a round-trip time of 50 ms on a path whose slowest link is 50 Mbit/s. With no loss and no header overhead, what is its maximum throughput in Mbit/s? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **virtual memory**.

<span class="xp">(a)</span> A system has pages of 1024 bytes. Page 8 is stored in frame 8. What is the physical address, in decimal, for the virtual address 9001? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A memory access normally takes 80 ns. One access in 10000 causes a page fault, which takes 2 ms to service in total. What is the effective access time in ns, to 3 significant figures? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **concurrency and synchronisation**.

<span class="xp">(a)</span> In a program with the threads T1, T2, T3, T4, T5, T6, T1 waits for T3, T2 waits for T6, T3 waits for T2, T4 waits for T2, T5 waits for T2, T6 waits for T1. How many threads are in a cycle of waiting? (Answer 0 if there is no deadlock.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A bounded buffer has room for 5 items and is empty at the start. These calls are made in order, each by a different thread: put, put, put, put, put, put, put, put. A put waits while the buffer is full and a get waits while it is empty. Waiting threads finish as soon as they can. How many items are in the buffer at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **CPU scheduling**.

<span class="xp">(a)</span> These jobs all arrive at time 0, in the order shown: A (burst 7), B (burst 4), C (burst 3). First come, first served is used, and context switches take no time. Ties go to the job that arrived first, then to alphabetical order. What is the average waiting time? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A scheduler predicts CPU bursts with an exponential average and alpha = 0.75. The first estimate is 19 ms, and the measured bursts are then 11, 10 ms. What is the estimate for the next burst, in ms? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A job arrives at time 7 ms, first runs at 14 ms and finishes at 33 ms. It needs 10 ms of CPU time and does no input or output. What is its waiting time in ms? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **file systems and storage**.

<span class="xp">(a)</span> An inode has 12 direct pointers, one single indirect pointer and one double indirect pointer. Blocks are 4096 bytes and each pointer is 4 bytes. How many data blocks can the largest file have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A hard disk spins at 6000 RPM with an average seek time of 6 ms and a transfer rate of 125 MB/s. Find the average time in ms to read one random block of 500 kB. (1 kB = 1000 bytes, 1 MB = 1000000 bytes.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In a RAID 5 stripe the old parity is `0101`. A data block changes from `1111` to `0111`. What is the new parity? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A computer writes 100 GB to an SSD. Garbage collection copies a further 300 GB inside the drive. What is the write amplification? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **processes and system calls**.

<span class="xp">(a)</span> A program copies 233587 bytes from a file with read system calls that each return up to 128 bytes, and each call fills the buffer except possibly the last. How many of these calls return data? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A program writes 22000 records. Each write system call has an overhead of 400 ns. With buffering, one call writes 200 records. How many milliseconds of overhead does buffering save? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Each time slice lasts 200 microseconds and is followed by a context switch of 1 microseconds. Every slice is fully used. What percentage of the total time is spent on context switches? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 
```python
import os
total = 0
for i in range(4):
    if os.fork() == 0:
        os._exit(i * 3 + 4)
for i in range(4):
    pid, status = os.wait()
    total += os.waitstatus_to_exitcode(status)
print(total)
```
All the forks succeed. What does the program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **graph algorithms**.

<span class="xp">(a)</span> An undirected graph has the edges AB, AC, AD, AF, BE, CE, EF. Breadth-first search starts at E and adds neighbours to the queue in alphabetical order. List the vertices in the order they are visited, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An undirected graph has the edges AB, AC, BC, BD, BF, CD, CE, CG, FG. A recursive depth-first search starts at G and tries neighbours in alphabetical order. List the vertices in the order they are finished (when the call for that vertex returns), separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> During the Floyd-Warshall algorithm the current distance from 2 to 1 is 2, from 2 to 4 is 9, from 4 to 1 is 12 and from 1 to 2 is 5. Vertex 4 is now allowed as an intermediate vertex. What is the new distance from 2 to 1? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A directed graph has the vertices A, B, C, D, E and the edges A to B, A to D, C to B, C to D, D to A, E to A, E to B, E to C. How many strongly connected components does it have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question is about **greedy algorithms**.

<span class="xp">(a)</span> A bag holds 11 kg. The goods can be divided: A has 10 kg worth 130 in total, B has 2 kg worth 24 in total, C has 10 kg worth 20 in total, D has 2 kg worth 28 in total. What is the greatest total value that fits? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> One machine runs these jobs from time 0 without gaps, given as (length, deadline): (1, 6), (3, 5), (5, 11), (4, 15). The lateness of a job is its finish time minus its deadline, or 0 if it is not late. What is the smallest possible value of the largest lateness? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The symbols A, B, C, D, E occur 23, 26, 11, 8, 5 times in a message (in that order). How many bits does the message need with a Huffman code (not counting the code table)? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">10</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Discuss how a programmer can avoid both race conditions and deadlock in a program with many threads. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
