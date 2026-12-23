---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y2-03"
marks: 80
type: "paper"
markscheme: "Y2-03 Mark Scheme"
chapters: [29, 30, 31, 32, 35, 36, 37, 38]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-03"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-03 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y2-03 · University computer science, second year
> **University Year 2 examination · Paper 3**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y2-03 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y2-03 Paper.md", "code": "Y2-03", "mins": 120, "qs": [[1, 6], [2, 7], [3, 7], [4, 8], [5, 11], [6, 12], [7, 12], [8, 12], [9, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y2-03", "paper": "06 Exam Prep/Practice Papers/Y2-03 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-03", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y2-03 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y2-03 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y2-03 Mark Scheme.md", "code": "Y2-03", "marks": 80})
```

<span class="xq">1</span> This question is about **TCP and UDP**.

<span class="xp">(a)</span> A TCP sender sends 6 segments of 1000 bytes, the first with sequence number 4501. Segment number 3 is lost and the others arrive in order. The receiver keeps out-of-order data and sends one ACK for each segment that arrives. List the acknowledgement numbers it sends. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A TCP connection has a window of 64000 bytes and a round-trip time of 200 ms on a path whose slowest link is 100 Mbit/s. With no loss and no header overhead, what is its maximum throughput in Mbit/s? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **dynamic programming**.

<span class="xp">(a)</span> What is the edit distance between `stack` and `graph`? Insertions, deletions and substitutions of one character each cost 1. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A robot climbs 9 stairs. Each move goes up by 2 or 3 stairs. In how many different ways can it reach the top exactly? (The order of the moves matters.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **graph algorithms**.

<span class="xp">(a)</span> An undirected graph has the edges AB, AE, BC, CD, CE, CF. A recursive depth-first search starts at D and tries neighbours in alphabetical order. List the vertices in the order they are finished (when the call for that vertex returns), separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A graph has these weighted edges: AB 24, AC 6, AF 26, BC 8, BD 28, BE 2, BF 1, CD 22, CE 15. What is the total weight of its minimum spanning tree? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **processes and system calls**.

<span class="xp">(a)</span> 
```python
import os
total = 0
for i in range(5):
    if os.fork() == 0:
        os._exit(i * 4 + 3)
for i in range(5):
    pid, status = os.wait()
    total += os.waitstatus_to_exitcode(status)
print(total)
```
All the forks succeed. What does the program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A program copies 735626 bytes from a file with read system calls that each return up to 8192 bytes, and each call fills the buffer except possibly the last. How many of these calls return data? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 
```python
import os
x = 2
pid = os.fork()
if pid == 0:
    x = x * 3
else:
    os.wait()
    x = x + 6
x = x + 3
print(x)
```
The fork succeeds. Give the two numbers in the order in which they appear on the screen, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **routing and the network layer**.

<span class="xp">(a)</span> A host has the address 10.48.203.242/17. What is the broadcast address of its subnet? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A link state router A has this map (undirected links with costs): A-B 9, A-D 3, B-C 3, C-D 2, C-E 5. What is the least cost from A to E? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> How many usable host addresses are there in the subnet 192.168.12.0/22? (Leave out the network and broadcast addresses.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Router X has neighbours A (link cost 2), B (link cost 6), C (link cost 4), D (link cost 9). Their advertised distances to network Z are A: 5, B: 10, C: 2, D: 9. What is X's new distance to Z? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A forwarding table has these rows: 0.0.0.0/0 to C; 10.0.0.0/8 to E; 10.198.64.0/24 to D; 10.198.64.0/19 to F; 10.198.0.0/16 to G. To which output is a packet for 10.198.64.149 sent? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **greedy algorithms**.

<span class="xp">(a)</span> One machine runs these jobs from time 0 without gaps, given as (length, deadline): (3, 10), (4, 18), (4, 11), (5, 8), (4, 14). The lateness of a job is its finish time minus its deadline, or 0 if it is not late. What is the smallest possible value of the largest lateness? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The symbols A, B, C, D, E occur 9, 19, 12, 2, 6 times in a message (in that order). How many bits does the message need with a Huffman code (not counting the code table)? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A bag holds 31 kg. The goods can be divided: A has 10 kg worth 130 in total, B has 9 kg worth 99 in total, C has 4 kg worth 24 in total, D has 12 kg worth 60 in total. What is the greatest total value that fits? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **file systems and storage**.

<span class="xp">(a)</span> 12 disks of 8 TB each are combined using RAID 0. What is the usable capacity in TB? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Garbage collection on an SSD always reclaims blocks in which 50% of the pages are still live. Using $W = 1/(1-u)$, find the write amplification. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Blocks are 1024 bytes, pointers are 4 bytes, and an inode has 10 direct pointers, then one single and one double indirect pointer. The inode is already in memory and nothing else is cached. How many disk blocks must be read to fetch the byte at offset 13102002 of the file (count the data block)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A hard disk spins at 15000 RPM with an average seek time of 10 ms and a transfer rate of 250 MB/s. Find the average time in ms to read one random block of 2000 kB. (1 kB = 1000 bytes, 1 MB = 1000000 bytes.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> Part of a file allocation table is `{2: 11, 6: 18, 8: -1, 10: 16, 11: -1, 16: 2, 18: 8}`, where each entry gives the next cluster and -1 marks the end of a file. A file starts at cluster 10. List its clusters in order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **concurrency and synchronisation**.

<span class="xp">(a)</span> 8 threads share a pool of identical resources. Each thread needs 2 of them to finish and takes them one at a time, keeping the ones it has while it waits. Finished threads return everything. What is the smallest number of resources that makes deadlock impossible? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A bounded buffer has room for 3 items and is empty at the start. These calls are made in order, each by a different thread: put, get, get, put, put, put, put. A put waits while the buffer is full and a get waits while it is empty. Waiting threads finish as soon as they can. How many items are in the buffer at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In a program with the threads T1, T2, T3, T4, T5, T1 waits for T3, T2 waits for T4, T3 waits for T4, T5 waits for T4. T4 is not waiting. How many threads are in a cycle of waiting? (Answer 0 if there is no deadlock.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A semaphore starts at 2. These calls happen in order: T1 acquire, T2 acquire, T1 release, T2 release, T3 acquire, T3 release, T4 acquire, T4 release, T5 acquire. A release wakes the thread that has waited longest, if there is one, and otherwise adds 1 to the counter. How many threads are waiting at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A delivery company models a city as a directed graph in which some roads give a refund, so their cost is negative. Evaluate the choice of algorithm for finding the cheapest routes. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
