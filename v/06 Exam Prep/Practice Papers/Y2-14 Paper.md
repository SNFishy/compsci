---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y2-14"
marks: 80
type: "paper"
markscheme: "Y2-14 Mark Scheme"
chapters: [29, 30, 31, 32, 33, 34, 35, 36, 38]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-14"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-14 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y2-14 · University computer science, second year
> **University Year 2 examination · Paper 14**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y2-14 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y2-14 Paper.md", "code": "Y2-14", "mins": 120, "qs": [[1, 6], [2, 6], [3, 7], [4, 7], [5, 8], [6, 8], [7, 9], [8, 12], [9, 12], [10, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y2-14", "paper": "06 Exam Prep/Practice Papers/Y2-14 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-14", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y2-14 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y2-14 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y2-14 Mark Scheme.md", "code": "Y2-14", "marks": 80})
```

<span class="xq">1</span> This question is about **graph algorithms**.

<span class="xp">(a)</span> An undirected graph has the edges AB, AC, AE, AG, BC, BE, BF, CD, EF. A recursive depth-first search starts at D and tries neighbours in alphabetical order. List the vertices in the order they are first visited, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A directed graph has the vertices A, B, C, D, E and the edges A to B, A to E, B to A, B to C, C to A, D to A, E to A, E to B. How many strongly connected components does it have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **concurrency and synchronisation**.

<span class="xp">(a)</span> 3 threads share a pool of identical resources. Each thread needs 3 of them to finish and takes them one at a time, keeping the ones it has while it waits. Finished threads return everything. What is the smallest number of resources that makes deadlock impossible? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The shared variable x is 8. Thread A runs `x += 8` and thread B runs `x += 7` without a lock. Each statement is a read of x followed by a write of the new value. The steps happen in this order: B reads, A reads, A writes, B writes. What is the final value of x? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **virtual memory**.

<span class="xp">(a)</span> A 39-bit virtual address is split into three 9-bit indices (level 1 first, from the most significant end) and a 12-bit offset. For the address 0x8473F71AD, what is the level 2 index in decimal? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Virtual addresses have 24 bits and pages are 8 KiB (1 KiB = 1024 bytes). How many bits of the address are the virtual page number? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A TLB has 256 entries and pages are 4 KiB. What is the TLB reach in KiB? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **dynamic programming**.

<span class="xp">(a)</span> A bag can carry 5 kg. The items, given as (value, weight in kg), are (17, 6), (15, 5), (15, 6). Each can be taken whole at most once. What is the greatest total value? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A robot climbs 10 stairs. Each move goes up by 1 or 2 or 4 stairs. In how many different ways can it reach the top exactly? (The order of the moves matters.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **processes and system calls**.

<span class="xp">(a)</span> A program copies 466537 bytes from a file with read system calls that each return up to 128 bytes, and each call fills the buffer except possibly the last. How many of these calls return data? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 
```python
import os
total = 0
for i in range(3):
    if os.fork() == 0:
        os._exit(i * 6 + 5)
for i in range(3):
    pid, status = os.wait()
    total += os.waitstatus_to_exitcode(status)
print(total)
```
All the forks succeed. What does the program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
import os
for i in range(3):
    if os.fork() != 0:
        break
print('x')
```
All calls to fork succeed. How many new processes are created, not counting the original? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **file systems and storage**.

<span class="xp">(a)</span> Blocks are 1024 bytes, pointers are 4 bytes, and an inode has 12 direct pointers, then one single and one double indirect pointer. The inode is already in memory and nothing else is cached. How many disk blocks must be read to fetch the byte at offset 11625770 of the file (count the data block)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A hard disk spins at 5400 RPM with an average seek time of 10 ms and a transfer rate of 160 MB/s. Find the average time in ms to read one random block of 2000 kB. (1 kB = 1000 bytes, 1 MB = 1000000 bytes.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Part of a file allocation table is `{2: 23, 5: 22, 6: -1, 8: 21, 12: 5, 14: 8, 21: 6, 22: -1, 23: 14}`, where each entry gives the next cluster and -1 marks the end of a file. A file starts at cluster 2. List its clusters in order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **routing and the network layer**.

<span class="xp">(a)</span> Router X has neighbours A (link cost 8), B (link cost 4), C (link cost 1). Their advertised distances to network Z are A: 3, B: 4, C: 10. What is X's new distance to Z? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An IPv4 packet of 4120 bytes, including a 20-byte header, must cross a link with an MTU of 1000 bytes. Every fragment also has a 20-byte header. How many fragments are needed? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A host has the address 172.26.8.176/22. What is the broadcast address of its subnet? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A subnet must hold 25 hosts. What is the longest prefix length that has room for them? Give just the number after the slash. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **greedy algorithms**.

<span class="xp">(a)</span> The symbols A, B, C, D, E occur 24, 11, 24, 30, 3 times in a message (in that order). How many bits does the message need with a Huffman code (not counting the code table)? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> One machine runs these jobs from time 0 without gaps, given as (length, deadline): (4, 12), (6, 16), (1, 11), (3, 19), (6, 15). The lateness of a job is its finish time minus its deadline, or 0 if it is not late. What is the smallest possible value of the largest lateness? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A machine has coins of 1, 9, 12. It pays 31 by always using the largest coin that fits. How many more coins does it use than the best possible payment? (Answer 0 if it is already the best.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question is about **CPU scheduling**.

<span class="xp">(a)</span> A round robin scheduler has a quantum of 10 ms and a context switch time of 0.2 ms. 4 CPU-bound processes always use their full quantum. What percentage of the time does the CPU do useful work? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> These jobs all arrive at time 0, in the order shown: A (burst 3), B (burst 6), C (burst 7), D (burst 4). Round robin is used with a quantum of 3, and context switches take no time. What is the average waiting time? <span class="xm">[5]</span>

> [!answerlines|6]
>

<span class="xp">(c)</span> A scheduler predicts CPU bursts with an exponential average and alpha = 0.8. The first estimate is 15 ms, and the measured bursts are then 11, 2 ms. What is the estimate for the next burst, in ms? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A job arrives at time 19 ms, first runs at 21 ms and finishes at 26 ms. It needs 5 ms of CPU time and does no input or output. What is its waiting time in ms? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">10</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Discuss how you would decide whether a greedy algorithm is suitable for a new optimisation problem. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
