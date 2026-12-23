---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y2-13"
marks: 80
type: "paper"
markscheme: "Y2-13 Mark Scheme"
chapters: [29, 30, 31, 33, 34, 36, 37, 38]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-13"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-13 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y2-13 · University computer science, second year
> **University Year 2 examination · Paper 13**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y2-13 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y2-13 Paper.md", "code": "Y2-13", "mins": 120, "qs": [[1, 7], [2, 8], [3, 9], [4, 9], [5, 9], [6, 10], [7, 11], [8, 12], [9, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y2-13", "paper": "06 Exam Prep/Practice Papers/Y2-13 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-13", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y2-13 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y2-13 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y2-13 Mark Scheme.md", "code": "Y2-13", "marks": 80})
```

<span class="xq">1</span> This question is about **graph algorithms**.

<span class="xp">(a)</span> A directed graph has the vertices A, B, C, D, E, F and the edges A to F, B to C, B to D, B to E, C to A, C to E, D to A, D to E, F to C. How many strongly connected components does it have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A graph has these weighted edges: AB 27, AC 29, AD 15, AF 7, BE 23, CF 9, DF 19, EF 12. What is the total weight of its minimum spanning tree? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **TCP and UDP**.

<span class="xp">(a)</span> A TCP sender sends 5 segments of 200 bytes, the first with sequence number 5501. Segment number 3 is lost and the others arrive in order. The receiver keeps out-of-order data and sends one ACK for each segment that arrives. List the acknowledgement numbers it sends. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A path has a rate of 200 Mbit/s and a round-trip time of 150 ms. What window, in bytes, is needed to keep it full? (1 Mbit = 1000000 bits.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A TCP connection has a window of 32000 bytes and a round-trip time of 20 ms on a path whose slowest link is 10 Mbit/s. With no loss and no header overhead, what is its maximum throughput in Mbit/s? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **virtual memory**.

<span class="xp">(a)</span> A system has pages of 256 bytes. Page 8 is stored in frame 18. What is the physical address, in decimal, for the virtual address 2176? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Pages are 4 KiB (4096 bytes). The page table maps pages 0 to 7 to frames 0x6, 0x8, 0xE, 0xB, 0xD, 0x4, 0x9, 0x1 in that order. What is the physical address, in hex, for the virtual address 0x7FC1? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A memory access normally takes 100 ns. One access in 100000 causes a page fault, which takes 4 ms to service in total. What is the effective access time in ns, to 3 significant figures? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **file systems and storage**.

<span class="xp">(a)</span> Blocks are 4096 bytes, pointers are 4 bytes, and an inode has 12 direct pointers, then one single and one double indirect pointer. The inode is already in memory and nothing else is cached. How many disk blocks must be read to fetch the byte at offset 33306 of the file (count the data block)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Garbage collection on an SSD always reclaims blocks in which 80% of the pages are still live. Using $W = 1/(1-u)$, find the write amplification. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Part of a file allocation table is `{3: 7, 4: -1, 7: 23, 9: 3, 10: 9, 15: 21, 18: -1, 21: 18, 23: 4}`, where each entry gives the next cluster and -1 marks the end of a file. A file starts at cluster 10. List its clusters in order. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 10 disks of 10 TB each are combined using RAID 0. What is the usable capacity in TB? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **routing and the network layer**.

<span class="xp">(a)</span> Router X has neighbours A (link cost 3), B (link cost 1), C (link cost 4). Their advertised distances to network Z are A: 10, B: 1, C: 10. What is X's new distance to Z? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A subnet must hold 900 hosts. What is the longest prefix length that has room for them? Give just the number after the slash. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> An IPv4 packet of 4000 bytes, including a 20-byte header, must cross a link with an MTU of 1200 bytes. Every fragment also has a 20-byte header. How many fragments are needed? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A forwarding table has these rows: 10.0.0.0/8 to D; 10.38.0.0/16 to C; 0.0.0.0/0 to G; 10.38.64.0/19 to A; 10.38.65.0/24 to B. To which output is a packet for 10.20.209.65 sent? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **CPU scheduling**.

<span class="xp">(a)</span> 10 processes share one CPU by round robin with a quantum of 5 ms. Each switch from one process to the next takes 0.5 ms, and every process always uses its full quantum. How many milliseconds pass between the end of one turn of a process and the start of its next turn? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> These jobs arrive at the times shown: A (arrival 0, burst 2), B (arrival 2, burst 5), C (arrival 3, burst 2), D (arrival 8, burst 9). Shortest remaining time first (pre-emptive) is used, and context switches take no time. Ties go to the job that arrived first. What is the average turnaround time? <span class="xm">[5]</span>

> [!answerlines|6]
>

<span class="xp">(c)</span> A job arrives at time 7 ms, first runs at 13 ms and finishes at 17 ms. It needs 4 ms of CPU time and does no input or output. What is its turnaround time in ms? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **dynamic programming**.

<span class="xp">(a)</span> Numbers are chosen from the list `[18, 2, 14, 13, 8, 12, 6, 12]` so that no two chosen numbers are next to each other in the list. What is the largest possible sum? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> What is the edit distance between `rain` and `cable`? Insertions, deletions and substitutions of one character each cost 1. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A bag can carry 6 kg. The items, given as (value, weight in kg), are (10, 1), (9, 6), (20, 3), (8, 3). Each can be taken whole at most once. What is the greatest total value? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **greedy algorithms**.

<span class="xp">(a)</span> A bag holds 15 kg. The goods can be divided: A has 12 kg worth 72 in total, B has 8 kg worth 24 in total, C has 12 kg worth 96 in total. What is the greatest total value that fits? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> One machine runs these jobs from time 0 without gaps, given as (length, deadline): (2, 15), (2, 16), (5, 17), (4, 14), (3, 19). The lateness of a job is its finish time minus its deadline, or 0 if it is not late. What is the smallest possible value of the largest lateness? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The symbols A, B, C, D, E occur 29, 18, 10, 14, 23 times in a message (in that order). How many bits does the message need with a Huffman code (not counting the code table)? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Discuss when dynamic programming is a better choice than a greedy algorithm or plain recursion. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
