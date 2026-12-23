---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y2-10"
marks: 80
type: "paper"
markscheme: "Y2-10 Mark Scheme"
chapters: [29, 31, 32, 33, 34, 35, 36, 37, 38]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-10"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-10 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y2-10 · University computer science, second year
> **University Year 2 examination · Paper 10**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y2-10 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y2-10 Paper.md", "code": "Y2-10", "mins": 120, "qs": [[1, 6], [2, 6], [3, 7], [4, 10], [5, 10], [6, 11], [7, 12], [8, 12], [9, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y2-10", "paper": "06 Exam Prep/Practice Papers/Y2-10 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-10", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y2-10 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y2-10 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y2-10 Mark Scheme.md", "code": "Y2-10", "marks": 80})
```

<span class="xq">1</span> This question is about **graph algorithms**.

<span class="xp">(a)</span> A directed graph has these weighted edges: S to B (7), S to D (3), B to C (1), C to B (3), B to D (1), A to C (-4), C to A (9). Give the shortest distances from S to A, B, C and D in that order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> During the Floyd-Warshall algorithm the current distance from 1 to 2 is 11, from 1 to 3 is 7, from 3 to 2 is 12 and from 2 to 1 is 9. Vertex 3 is now allowed as an intermediate vertex. What is the new distance from 1 to 2? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **virtual memory**.

<span class="xp">(a)</span> A TLB lookup takes 5 ns and a memory access takes 50 ns. The page table has 1 level, each needing one memory access on a TLB miss. The TLB hit rate is 85% and there are no page faults or data caches. What is the effective access time in ns? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A system has pages of 2048 bytes. Page 6 is stored in frame 8. What is the physical address, in decimal, for the virtual address 13915? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **processes and system calls**.

<span class="xp">(a)</span> A system makes 1000 context switches per second, and each takes 3 microseconds. How many milliseconds of each second are spent on switching? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A program writes 15000 records. Each write system call has an overhead of 100 ns. With buffering, one call writes 100 records. How many milliseconds of overhead does buffering save? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A program copies 745865 bytes from a file with read system calls that each return up to 128 bytes, and each call fills the buffer except possibly the last. How many of these calls return data? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **dynamic programming**.

<span class="xp">(a)</span> A bag can carry 6 kg. The items, given as (value, weight in kg), are (16, 6), (19, 1), (17, 4). Each can be taken whole at most once. What is the greatest total value? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Numbers are chosen from the list `[15, 7, 11, 1, 14]` so that no two chosen numbers are next to each other in the list. What is the largest possible sum? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A robot climbs 9 stairs. Each move goes up by 2 or 3 stairs. In how many different ways can it reach the top exactly? (The order of the moves matters.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **routing and the network layer**.

<span class="xp">(a)</span> A link state router A has this map (undirected links with costs): A-B 1, A-D 11, A-E 7, B-C 7, B-E 11. It runs Dijkstra's algorithm from itself. List all the routers in the order their distances become final, starting with A. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A forwarding table has these rows: 192.0.0.0/8 to F; 192.194.100.0/24 to D; 0.0.0.0/0 to B; 192.194.96.0/19 to C; 192.194.0.0/16 to G. To which output is a packet for 192.194.246.148 sent? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Router X has neighbours A (link cost 6), B (link cost 8), C (link cost 5). Their advertised distances to network Z are A: 9, B: 4, C: 12. What is X's new distance to Z? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> An IPv4 packet of 2120 bytes, including a 20-byte header, must cross a link with an MTU of 1200 bytes. Every fragment also has a 20-byte header. All fragments except the last are as large as possible. How many bytes of data are in the last fragment? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **concurrency and synchronisation**.

<span class="xp">(a)</span> In a program with the threads T1, T2, T3, T4, T1 waits for T2, T2 waits for T1, T3 waits for T2, T4 waits for T2. How many threads are in a cycle of waiting? (Answer 0 if there is no deadlock.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 4 threads share a pool of identical resources. Each thread needs 2 of them to finish and takes them one at a time, keeping the ones it has while it waits. Finished threads return everything. What is the smallest number of resources that makes deadlock impossible? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A bounded buffer has room for 5 items and is empty at the start. These calls are made in order, each by a different thread: put, get, put, get, put, put, put. A put waits while the buffer is full and a get waits while it is empty. Waiting threads finish as soon as they can. How many items are in the buffer at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Thread 1 runs 2 atomic steps and thread 2 runs 7 atomic steps. The steps of each thread stay in their own order. In how many different orders can all the steps be interleaved? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **file systems and storage**.

<span class="xp">(a)</span> The disk head is at track 158. Requests arrive in this order: 143, 35, 79, 179, 78, 84. They are served with shortest seek time first (SSTF). How many tracks does the head cross in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Blocks are 4096 bytes, pointers are 4 bytes, and an inode has 10 direct pointers, then one single and one double indirect pointer. The inode is already in memory and nothing else is cached. How many disk blocks must be read to fetch the byte at offset 29620 of the file (count the data block)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Part of a file allocation table is `{3: 4, 4: -1, 7: 16, 15: 3, 16: -1, 17: 18, 18: 7}`, where each entry gives the next cluster and -1 marks the end of a file. A file starts at cluster 17. List its clusters in order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Garbage collection on an SSD always reclaims blocks in which 50% of the pages are still live. Using $W = 1/(1-u)$, find the write amplification. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> 12 disks of 4 TB each are combined using RAID 0. What is the usable capacity in TB? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **CPU scheduling**.

<span class="xp">(a)</span> These jobs arrive at the times shown: A (arrival 0, burst 3), B (arrival 3, burst 9), C (arrival 4, burst 5), D (arrival 7, burst 2). Shortest remaining time first (pre-emptive) is used, and context switches take no time. Ties go to the job that arrived first. What is the average waiting time? <span class="xm">[5]</span>

> [!answerlines|6]
>

<span class="xp">(b)</span> A job arrives at time 1 ms, first runs at 6 ms and finishes at 16 ms. It needs 9 ms of CPU time and does no input or output. What is its response time in ms? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> These jobs arrive at the times shown: A (arrival 0, burst 2), B (arrival 1, burst 8), C (arrival 5, burst 8), D (arrival 8, burst 4). Round robin is used with a quantum of 2, and context switches take no time. A job that arrives exactly when a quantum ends joins the queue before the job that was stopped. What is the average waiting time? <span class="xm">[5]</span>

> [!answerlines|6]
>

<span class="xq">9</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company moves large files over a 1 Gbit/s link between London and Sydney (RTT 250 ms) but sees only a few Mbit/s on one TCP connection. Explain the possible causes and suggest remedies. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
