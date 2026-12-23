---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y2-04"
marks: 80
type: "paper"
markscheme: "Y2-04 Mark Scheme"
chapters: [29, 30, 31, 32, 33, 34, 35, 36, 37, 38]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-04"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-04 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y2-04 · University computer science, second year
> **University Year 2 examination · Paper 4**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y2-04 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y2-04 Paper.md", "code": "Y2-04", "mins": 120, "qs": [[1, 6], [2, 6], [3, 7], [4, 7], [5, 7], [6, 9], [7, 10], [8, 11], [9, 12], [10, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y2-04", "paper": "06 Exam Prep/Practice Papers/Y2-04 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-04", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y2-04 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y2-04 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y2-04 Mark Scheme.md", "code": "Y2-04", "marks": 80})
```

<span class="xq">1</span> This question is about **virtual memory**.

<span class="xp">(a)</span> Pages are 4 KiB (4096 bytes). The page table maps pages 0 to 7 to frames 0x6, 0xF, 0x2, 0x1, 0x9, 0xD, 0x3, 0x5 in that order. What is the physical address, in hex, for the virtual address 0x2898? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A memory access normally takes 50 ns. One access in 50000 causes a page fault, which takes 2 ms to service in total. What is the effective access time in ns, to 3 significant figures? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **processes and system calls**.

<span class="xp">(a)</span> 
```python
import os
for i in range(2):
    if os.fork() != 0:
        break
print('x')
```
All calls to fork succeed. How many times is x printed? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```python
import os
x = 10
pid = os.fork()
if pid == 0:
    x = x + 8
else:
    os.wait()
    x = x + 2
x = x + 2
print(x)
```
The fork succeeds. Give the two numbers in the order in which they appear on the screen, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **CPU scheduling**.

<span class="xp">(a)</span> A job arrives at time 7 ms, first runs at 9 ms and finishes at 23 ms. It needs 10 ms of CPU time and does no input or output. What is its turnaround time in ms? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A scheduler predicts CPU bursts with an exponential average and alpha = 0.25. The first estimate is 9 ms, and the measured bursts are then 21, 11 ms. What is the estimate for the next burst, in ms? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A round robin scheduler has a quantum of 5 ms and a context switch time of 0.1 ms. 4 CPU-bound processes always use their full quantum. What percentage of the time does the CPU do useful work? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **TCP and UDP**.

<span class="xp">(a)</span> A TCP sender sends 5 segments of 1000 bytes, the first with sequence number 5901. Segment number 2 is lost and the others arrive in order. The receiver keeps out-of-order data and sends one ACK for each segment that arrives. List the acknowledgement numbers it sends. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A path has a rate of 20 Mbit/s and a round-trip time of 40 ms. What window, in bytes, is needed to keep it full? (1 Mbit = 1000000 bits.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A client opens a TCP connection with a SYN that has sequence number 6310. It then sends 2 segments with 900, 300 bytes of data, followed by a FIN with no data. Everything arrives. What acknowledgement number does the server finally send? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **dynamic programming**.

<span class="xp">(a)</span> What is the edit distance between `stone` and `trace`? Insertions, deletions and substitutions of one character each cost 1. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Numbers are chosen from the list `[7, 2, 2, 9, 12]` so that no two chosen numbers are next to each other in the list. What is the largest possible sum? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **file systems and storage**.

<span class="xp">(a)</span> Blocks are 1024 bytes, pointers are 4 bytes, and an inode has 10 direct pointers, then one single and one double indirect pointer. The inode is already in memory and nothing else is cached. How many disk blocks must be read to fetch the byte at offset 32311354 of the file (count the data block)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A hard disk spins at 6000 RPM with an average seek time of 10 ms and a transfer rate of 100 MB/s. Find the average time in ms to read one random block of 4 kB. (1 kB = 1000 bytes, 1 MB = 1000000 bytes.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An inode has 10 direct pointers, one single indirect pointer and one double indirect pointer. Blocks are 2048 bytes and each pointer is 8 bytes. How many data blocks can the largest file have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **routing and the network layer**.

<span class="xp">(a)</span> A link state router A has this map (undirected links with costs): A-B 3, A-C 9, A-E 11, B-C 8, B-E 5, C-D 6, D-E 6, E-F 3. What is the least cost from A to D? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An IPv4 packet of 3620 bytes, including a 20-byte header, must cross a link with an MTU of 620 bytes. Every fragment also has a 20-byte header. All fragments except the last are as large as possible. How many bytes of data are in the last fragment? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A host has the address 10.231.143.178/18. What is the broadcast address of its subnet? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Router X has neighbours A (link cost 8), B (link cost 7), C (link cost 7), D (link cost 8). Their advertised distances to network Z are A: 9, B: 5, C: 10, D: 13. Which neighbour does X choose as its next hop to Z? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **concurrency and synchronisation**.

<span class="xp">(a)</span> A semaphore starts at 3. These calls happen in order: T1 acquire, T1 release, T2 acquire, T3 acquire, T4 acquire, T5 acquire, T6 acquire, T7 acquire. A release wakes the thread that has waited longest, if there is one, and otherwise adds 1 to the counter. What is the value of the counter at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 5 threads share a pool of identical resources. Each thread needs 4 of them to finish and takes them one at a time, keeping the ones it has while it waits. Finished threads return everything. What is the smallest number of resources that makes deadlock impossible? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A bounded buffer has room for 3 items and is empty at the start. These calls are made in order, each by a different thread: get, put, put, put, put, get, put. A put waits while the buffer is full and a get waits while it is empty. Waiting threads finish as soon as they can. How many items are in the buffer at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Thread 1 runs 3 atomic steps and thread 2 runs 4 atomic steps. The steps of each thread stay in their own order. In how many different orders can all the steps be interleaved? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question is about **greedy algorithms**.

<span class="xp">(a)</span> The symbols A, B, C, D occur 16, 16, 21, 16 times in a message (in that order). How many bits does a Huffman code save compared with a fixed-length code of 2 bits per symbol (ignore the code table)? <span class="xm">[5]</span>

> [!answerlines|6]
>

<span class="xp">(b)</span> A machine has coins of 1, 6, 11. It pays 28 by always using the largest coin that fits. How many more coins does it use than the best possible payment? (Answer 0 if it is already the best.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Requests for a room are given as (start, finish): (5, 8), (7, 10), (0, 3), (15, 20), (7, 12), (15, 18). A request may start exactly when another ends. The earliest-finish-time algorithm is used. Give the finish times of the accepted requests in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">10</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A delivery company models a city as a directed graph in which some roads give a refund, so their cost is negative. Evaluate the choice of algorithm for finding the cheapest routes. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
