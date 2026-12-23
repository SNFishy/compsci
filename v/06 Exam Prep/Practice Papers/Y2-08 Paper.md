---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y2-08"
marks: 80
type: "paper"
markscheme: "Y2-08 Mark Scheme"
chapters: [29, 31, 32, 33, 35, 36, 37, 38]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-08"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-08 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y2-08 · University computer science, second year
> **University Year 2 examination · Paper 8**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y2-08 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y2-08 Paper.md", "code": "Y2-08", "mins": 120, "qs": [[1, 3], [2, 8], [3, 8], [4, 8], [5, 11], [6, 12], [7, 12], [8, 13], [9, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y2-08", "paper": "06 Exam Prep/Practice Papers/Y2-08 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-08", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y2-08 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y2-08 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y2-08 Mark Scheme.md", "code": "Y2-08", "marks": 80})
```

<span class="xq">1</span> This question is about **concurrency and synchronisation**.

<span class="xp">(a)</span> A semaphore starts at 3. These calls happen in order: T1 acquire, T1 release, T2 acquire, T3 acquire, T3 release, T4 acquire, T5 acquire, T4 release, T5 release. A release wakes the thread that has waited longest, if there is one, and otherwise adds 1 to the counter. How many threads are waiting at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **routing and the network layer**.

<span class="xp">(a)</span> Router X has neighbours A (link cost 5), B (link cost 3), C (link cost 2). Their advertised distances to network Z are A: 4, B: 10, C: 10. Which neighbour does X choose as its next hop to Z? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An IPv4 packet of 3000 bytes, including a 20-byte header, must cross a link with an MTU of 620 bytes. Every fragment also has a 20-byte header. How many fragments are needed? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A link state router A has this map (undirected links with costs): A-B 2, A-C 1, A-D 8, A-F 3, B-C 8, B-E 3, C-F 2, D-E 2. It runs Dijkstra's algorithm from itself. List all the routers in the order their distances become final, starting with A. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **CPU scheduling**.

<span class="xp">(a)</span> A job arrives at time 3 ms, first runs at 11 ms and finishes at 20 ms. It needs 9 ms of CPU time and does no input or output. What is its waiting time in ms? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 10 processes share one CPU by round robin with a quantum of 10 ms. Each switch from one process to the next takes 0.1 ms, and every process always uses its full quantum. How many milliseconds pass between the end of one turn of a process and the start of its next turn? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A scheduler predicts CPU bursts with an exponential average and alpha = 0.25. The first estimate is 11 ms, and the measured bursts are then 7, 4, 17 ms. What is the estimate for the next burst, in ms? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **dynamic programming**.

<span class="xp">(a)</span> There are plenty of coins of 1, 4, 9. What is the smallest number of coins that make 15? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Requests are given as (start, finish) with a value: (2, 4) value 5, (2, 9) value 4, (14, 19) value 4, (15, 22) value 12. Chosen requests must not overlap, but one may start exactly when another ends. What is the largest total value? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **processes and system calls**.

<span class="xp">(a)</span> A program writes 55000 records. Each write system call has an overhead of 250 ns. With buffering, one call writes 20 records. How many milliseconds of overhead does buffering save? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
import os
x = 17
pid = os.fork()
if pid == 0:
    x = x * 5
else:
    os.wait()
    x = x + 8
x = x + 2
print(x)
```
The fork succeeds. Give the two numbers in the order in which they appear on the screen, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
import os
total = 0
for i in range(3):
    if os.fork() == 0:
        os._exit(i * 2 + 4)
for i in range(3):
    pid, status = os.wait()
    total += os.waitstatus_to_exitcode(status)
print(total)
```
All the forks succeed. What does the program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Each time slice lasts 2000 microseconds and is followed by a context switch of 4 microseconds. Every slice is fully used. What percentage of the total time is spent on context switches? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **graph algorithms**.

<span class="xp">(a)</span> A graph has these weighted edges: AB 21, AE 12, BC 29, BD 10, BE 18, CD 23, DF 2, DG 7, EF 15. What is the total weight of its minimum spanning tree? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A directed graph has these weighted edges: S to D (5), S to A (7), D to C (-2), B to C (-4), B to A (1), B to D (7), C to B (9). Give the shortest distances from S to A, B, C and D in that order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A directed graph has the vertices A, B, C, D, E, F and the edges A to C, E to A, E to F, F to A, F to B, F to C. Kahn's algorithm repeatedly removes a vertex with in-degree 0, choosing the first in alphabetical order when there are several. Give the topological order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **file systems and storage**.

<span class="xp">(a)</span> A hard disk spins at 15000 RPM with an average seek time of 9 ms and a transfer rate of 160 MB/s. Find the average time in ms to read one random block of 8 kB. (1 kB = 1000 bytes, 1 MB = 1000000 bytes.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Blocks are 4096 bytes, pointers are 4 bytes, and an inode has 12 direct pointers, then one single and one double indirect pointer. The inode is already in memory and nothing else is cached. How many disk blocks must be read to fetch the byte at offset 1121897061 of the file (count the data block)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In a RAID 5 stripe the old parity is `0011`. A data block changes from `0111` to `0010`. What is the new parity? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Garbage collection on an SSD always reclaims blocks in which 75% of the pages are still live. Using $W = 1/(1-u)$, find the write amplification. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> 4 disks of 10 TB each are combined using RAID 5. What is the usable capacity in TB? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **TCP and UDP**.

<span class="xp">(a)</span> A client opens a TCP connection with a SYN that has sequence number 5669. It then sends 3 segments with 700, 900, 700 bytes of data. Everything arrives. What acknowledgement number does the server finally send? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A path has a rate of 50 Mbit/s and a round-trip time of 20 ms. What window, in bytes, is needed to keep it full? (1 Mbit = 1000000 bits.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A TCP connection has a window of 100000 bytes and a round-trip time of 10 ms on a path whose slowest link is 10 Mbit/s. With no loss and no header overhead, what is its maximum throughput in Mbit/s? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A TCP sender has SRTT = 80 ms and RTTVAR = 4 ms. A new sample of 180 ms arrives. Update RTTVAR first with $\beta = 1/4$ (using the old SRTT), then SRTT with $\alpha = 1/8$. What is the new RTO = SRTT + 4 × RTTVAR in ms, ignoring any minimum? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> A TCP sender sends 5 segments of 200 bytes, the first with sequence number 4001. Segment number 2 is lost and the others arrive in order. The receiver keeps out-of-order data and sends one ACK for each segment that arrives. List the acknowledgement numbers it sends. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A delivery company models a city as a directed graph in which some roads give a refund, so their cost is negative. Evaluate the choice of algorithm for finding the cheapest routes. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
