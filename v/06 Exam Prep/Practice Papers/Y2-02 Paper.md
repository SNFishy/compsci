---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y2-02"
marks: 80
type: "paper"
markscheme: "Y2-02 Mark Scheme"
chapters: [29, 30, 31, 32, 34, 35, 36, 37, 38]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-02"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-02 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y2-02 · University computer science, second year
> **University Year 2 examination · Paper 2**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y2-02 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y2-02 Paper.md", "code": "Y2-02", "mins": 120, "qs": [[1, 7], [2, 8], [3, 8], [4, 8], [5, 9], [6, 9], [7, 12], [8, 13], [9, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y2-02", "paper": "06 Exam Prep/Practice Papers/Y2-02 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-02", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y2-02 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y2-02 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y2-02 Mark Scheme.md", "code": "Y2-02", "marks": 80})
```

<span class="xq">1</span> This question is about **file systems and storage**.

<span class="xp">(a)</span> Part of a file allocation table is `{7: 18, 8: 13, 13: 17, 14: 7, 16: 8, 17: -1, 18: -1}`, where each entry gives the next cluster and -1 marks the end of a file. A file starts at cluster 16. List its clusters in order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> In a RAID 5 stripe the old parity is `001010`. A data block changes from `001001` to `110100`. What is the new parity? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A hard disk spins at 7200 RPM with an average seek time of 5 ms and a transfer rate of 250 MB/s. Find the average time in ms to read one random block of 500 kB. (1 kB = 1000 bytes, 1 MB = 1000000 bytes.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **dynamic programming**.

<span class="xp">(a)</span> A bag can carry 8 kg. The items, given as (value, weight in kg), are (3, 2), (6, 1), (7, 5), (6, 6). Each can be taken whole at most once. What is the greatest total value? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> There are plenty of coins of 1, 3, 8. What is the smallest number of coins that make 9? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **processes and system calls**.

<span class="xp">(a)</span> A system makes 200 context switches per second, and each takes 5 microseconds. How many milliseconds of each second are spent on switching? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 
```python
import os
x = 9
pid = os.fork()
if pid == 0:
    x = x - 4
else:
    os.wait()
    x = x + 8
x = x + 2
print(x)
```
The fork succeeds. Give the two numbers in the order in which they appear on the screen, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A program writes 66000 records. Each write system call has an overhead of 200 ns. With buffering, one call writes 100 records. How many milliseconds of overhead does buffering save? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **greedy algorithms**.

<span class="xp">(a)</span> A bag holds 8 kg. The goods can be divided: A has 2 kg worth 24 in total, B has 5 kg worth 25 in total, C has 8 kg worth 104 in total, D has 2 kg worth 14 in total. What is the greatest total value that fits? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> One machine runs these jobs from time 0 without gaps, given as (length, deadline): (5, 15), (4, 5), (6, 9), (4, 8), (5, 16). The lateness of a job is its finish time minus its deadline, or 0 if it is not late. What is the smallest possible value of the largest lateness? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **routing and the network layer**.

<span class="xp">(a)</span> An IPv4 packet of 3300 bytes, including a 20-byte header, must cross a link with an MTU of 1500 bytes. Every fragment also has a 20-byte header. How many fragments are needed? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Router X has neighbours A (link cost 3), B (link cost 4), C (link cost 4), D (link cost 4). Their advertised distances to network Z are A: 12, B: 12, C: 4, D: 1. What is X's new distance to Z? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A host has the address 192.168.190.110/25. What is the network address of its subnet? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A forwarding table has these rows: 172.32.65.0/24 to E; 172.0.0.0/8 to B; 0.0.0.0/0 to D; 172.32.0.0/16 to G; 172.32.64.0/20 to F. To which output is a packet for 172.56.148.237 sent? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **graph algorithms**.

<span class="xp">(a)</span> A directed graph has these weighted edges: S to A (7), S to C (8), D to B (-2), A to D (-1), A to C (-2), C to D (9). Give the shortest distances from S to A, B, C and D in that order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> During the Floyd-Warshall algorithm the current distance from 2 to 4 is infinity, from 2 to 1 is 4, from 1 to 4 is 5 and from 4 to 2 is 2. Vertex 1 is now allowed as an intermediate vertex. What is the new distance from 2 to 4? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> An undirected graph has the edges AB, AC, AG, BD, CG, DE, DF. What is the smallest number of edges on a path from B to F? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **concurrency and synchronisation**.

<span class="xp">(a)</span> 8 threads share a pool of identical resources. Each thread needs 4 of them to finish and takes them one at a time, keeping the ones it has while it waits. Finished threads return everything. What is the smallest number of resources that makes deadlock impossible? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A bounded buffer has room for 2 items and is empty at the start. These calls are made in order, each by a different thread: put, get, put, put, get, put, get, put, put, put. A put waits while the buffer is full and a get waits while it is empty. Waiting threads finish as soon as they can. How many items are in the buffer at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A semaphore starts at 2. These calls happen in order: T1 acquire, T1 release, T2 acquire, T3 acquire, T4 acquire, T5 acquire. A release wakes the thread that has waited longest, if there is one, and otherwise adds 1 to the counter. How many threads are waiting at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A semaphore starts at 3. These calls happen in order: T1 acquire, T2 acquire, T3 acquire, T1 release, T3 release, T4 acquire. A release wakes the thread that has waited longest, if there is one, and otherwise adds 1 to the counter. What is the value of the counter at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **TCP and UDP**.

<span class="xp">(a)</span> Packets of 500 bytes are sent over a 5 Mbit/s link with a round-trip time of 10 ms, using a sliding window of 8 packets. The time to send ACKs is ignored and nothing is lost. What percentage of the time is the link busy? Use $U = N(L/R)/(RTT + L/R)$, up to 100%. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A TCP connection has a window of 32000 bytes and a round-trip time of 10 ms on a path whose slowest link is 100 Mbit/s. With no loss and no header overhead, what is its maximum throughput in Mbit/s? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A client opens a TCP connection with a SYN that has sequence number 5861. It then sends 1 segment with 500 bytes of data. Everything arrives. What acknowledgement number does the server finally send? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A TCP sender has SRTT = 160 ms and RTTVAR = 4 ms. A new sample of 152 ms arrives. Update RTTVAR first with $\beta = 1/4$ (using the old SRTT), then SRTT with $\alpha = 1/8$. What is the new RTO = SRTT + 4 × RTTVAR in ms, ignoring any minimum? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> A path has a rate of 1000 Mbit/s and a round-trip time of 150 ms. What window, in bytes, is needed to keep it full? (1 Mbit = 1000000 bits.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Discuss the advantages and costs of virtual memory. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
