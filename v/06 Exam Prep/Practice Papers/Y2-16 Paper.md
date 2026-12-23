---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y2-16"
marks: 80
type: "paper"
markscheme: "Y2-16 Mark Scheme"
chapters: [29, 31, 32, 33, 34, 35, 36, 37, 38]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-16"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-16 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y2-16 · University computer science, second year
> **University Year 2 examination · Paper 16**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y2-16 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y2-16 Paper.md", "code": "Y2-16", "mins": 120, "qs": [[1, 6], [2, 6], [3, 8], [4, 10], [5, 11], [6, 11], [7, 11], [8, 12], [9, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y2-16", "paper": "06 Exam Prep/Practice Papers/Y2-16 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-16", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y2-16 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y2-16 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y2-16 Mark Scheme.md", "code": "Y2-16", "marks": 80})
```

<span class="xq">1</span> This question is about **virtual memory**.

<span class="xp">(a)</span> Pages are 4 KiB (4096 bytes). The page table maps pages 0 to 7 to frames 0x9, 0x0, 0x5, 0x1, 0xD, 0x8, 0xF, 0xA in that order. What is the physical address, in hex, for the virtual address 0x2A70? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A 39-bit virtual address is split into three 9-bit indices (level 1 first, from the most significant end) and a 12-bit offset. For the address 0x9F932C35A, what is the level 2 index in decimal? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **concurrency and synchronisation**.

<span class="xp">(a)</span> A bounded buffer has room for 2 items and is empty at the start. These calls are made in order, each by a different thread: get, get, get, put, put, get, put. A put waits while the buffer is full and a get waits while it is empty. Waiting threads finish as soon as they can. How many items are in the buffer at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The shared variable x is 28. Thread A runs `x += 6` once and thread B runs `x += 23` once, without a lock. Each statement is a read of x followed by a write. What is the largest possible final value of x? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **TCP and UDP**.

<span class="xp">(a)</span> A TCP sender sends 6 segments of 500 bytes, the first with sequence number 2301. Segment number 3 is lost and the others arrive in order. The receiver keeps out-of-order data and sends one ACK for each segment that arrives. List the acknowledgement numbers it sends. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A TCP sender has SRTT = 200 ms and RTTVAR = 20 ms. A new sample of 72 ms arrives. Update RTTVAR first with $\beta = 1/4$ (using the old SRTT), then SRTT with $\alpha = 1/8$. What is the new RTO = SRTT + 4 × RTTVAR in ms, ignoring any minimum? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A path has a rate of 100 Mbit/s and a round-trip time of 40 ms. What window, in bytes, is needed to keep it full? (1 Mbit = 1000000 bits.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **file systems and storage**.

<span class="xp">(a)</span> The disk head is at track 107. Requests arrive in this order: 123, 21, 42, 8, 25, 163. They are served in order of arrival (FCFS). List the tracks in the order they are served. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A computer writes 500 GB to an SSD. Garbage collection copies a further 450 GB inside the drive. What is the write amplification? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Part of a file allocation table is `{7: 18, 8: -1, 15: 16, 16: 7, 18: 20, 19: -1, 20: 19, 21: 22, 22: 8}`, where each entry gives the next cluster and -1 marks the end of a file. A file starts at cluster 15. List its clusters in order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> One disk in a RAID 5 array has failed. The surviving data blocks in a stripe are `11101100`, `01011100` and the parity is `00001101`. Find the missing block. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> 10 disks of 12 TB each are combined using RAID 6. What is the usable capacity in TB? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **dynamic programming**.

<span class="xp">(a)</span> A bag can carry 7 kg. The items, given as (value, weight in kg), are (13, 1), (18, 5), (7, 1), (18, 1). Each can be taken whole at most once. What is the greatest total value? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> What is the length of the longest common subsequence of `CCCBADD` and `CBAACD`? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A robot climbs 7 stairs. Each move goes up by 2 or 3 or 4 stairs. In how many different ways can it reach the top exactly? (The order of the moves matters.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **CPU scheduling**.

<span class="xp">(a)</span> A job arrives at time 20 ms, first runs at 21 ms and finishes at 30 ms. It needs 7 ms of CPU time and does no input or output. What is its waiting time in ms? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> These jobs arrive at the times shown: A (arrival 0, burst 9), B (arrival 3, burst 6), C (arrival 4, burst 2), D (arrival 5, burst 8), E (arrival 6, burst 1). Non-pre-emptive shortest job first is used, and context switches take no time. Ties go to the job that arrived first, then to alphabetical order. What is the average turnaround time? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> These jobs arrive at the times shown: A (arrival 0, burst 8), B (arrival 3, burst 2), C (arrival 4, burst 7). Shortest remaining time first (pre-emptive) is used, and context switches take no time. Ties go to the job that arrived first. What is the average waiting time? <span class="xm">[5]</span>

> [!answerlines|6]
>

<span class="xq">7</span> This question is about **processes and system calls**.

<span class="xp">(a)</span> A program writes 54000 records. Each write system call has an overhead of 150 ns. With buffering, one call writes 100 records. How many milliseconds of overhead does buffering save? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
import os
total = 0
for i in range(5):
    if os.fork() == 0:
        os._exit(i * 4 + 6)
for i in range(5):
    pid, status = os.wait()
    total += os.waitstatus_to_exitcode(status)
print(total)
```
All the forks succeed. What does the program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A program copies 109516 bytes from a file with read system calls that each return up to 1 byte, and each call fills the buffer except possibly the last. How many of these calls return data? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A program writes 52000 records. Each write system call has an overhead of 400 ns. With buffering, one call writes 100 records. How many milliseconds of overhead does buffering save? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **routing and the network layer**.

<span class="xp">(a)</span> A forwarding table has these rows: 10.180.194.0/24 to D; 10.180.0.0/16 to F; 10.0.0.0/8 to B; 0.0.0.0/0 to C; 10.180.192.0/20 to G. To which output is a packet for 10.180.204.240 sent? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A host has the address 10.48.77.175/27. What is the broadcast address of its subnet? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Router X has neighbours A (link cost 7), B (link cost 4), C (link cost 8), D (link cost 7). Their advertised distances to network Z are A: 9, B: 1, C: 13, D: 8. What is X's new distance to Z? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> An IPv4 packet of 2620 bytes, including a 20-byte header, must cross a link with an MTU of 576 bytes. Every fragment also has a 20-byte header. All fragments except the last are as large as possible. List the values of the fragment offset field, in units of 8 bytes. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> A link state router A has this map (undirected links with costs): A-B 4, A-C 11, A-D 10, B-C 7, B-D 5, C-D 11, C-E 4. What is the least cost from A to E? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A delivery company models a city as a directed graph in which some roads give a refund, so their cost is negative. Evaluate the choice of algorithm for finding the cheapest routes. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
