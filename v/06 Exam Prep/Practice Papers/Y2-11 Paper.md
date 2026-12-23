---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y2-11"
marks: 80
type: "paper"
markscheme: "Y2-11 Mark Scheme"
chapters: [29, 30, 32, 33, 34, 35, 37]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-11"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-11 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y2-11 · University computer science, second year
> **University Year 2 examination · Paper 11**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y2-11 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y2-11 Paper.md", "code": "Y2-11", "mins": 120, "qs": [[1, 6], [2, 8], [3, 10], [4, 11], [5, 13], [6, 13], [7, 13], [8, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y2-11", "paper": "06 Exam Prep/Practice Papers/Y2-11 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-11", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y2-11 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y2-11 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y2-11 Mark Scheme.md", "code": "Y2-11", "marks": 80})
```

<span class="xq">1</span> This question is about **concurrency and synchronisation**.

<span class="xp">(a)</span> In a program with the threads T1, T2, T3, T4, T5, T1 waits for T2, T3 waits for T5, T4 waits for T1, T5 waits for T3. T2 is not waiting. How many threads are in a cycle of waiting? (Answer 0 if there is no deadlock.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The shared variable x is 27. Thread A runs `x += 29` once and thread B runs `x += 11` once, without a lock. Each statement is a read of x followed by a write. List all the possible final values of x from smallest to largest, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **greedy algorithms**.

<span class="xp">(a)</span> One machine runs these jobs from time 0 without gaps, given as (length, deadline): (5, 9), (3, 7), (1, 11). The lateness of a job is its finish time minus its deadline, or 0 if it is not late. What is the smallest possible value of the largest lateness? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A bag holds 14 kg. The goods can be divided: A has 4 kg worth 36 in total, B has 2 kg worth 24 in total, C has 8 kg worth 40 in total, D has 5 kg worth 15 in total. What is the greatest total value that fits? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **CPU scheduling**.

<span class="xp">(a)</span> A scheduler predicts CPU bursts with an exponential average and alpha = 0.8. The first estimate is 8 ms, and the measured bursts are then 16, 23 ms. What is the estimate for the next burst, in ms? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A round robin scheduler has a quantum of 20 ms and a context switch time of 0.2 ms. 5 CPU-bound processes always use their full quantum. What percentage of the time does the CPU do useful work? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> These jobs arrive at the times shown: A (arrival 0, burst 2), B (arrival 4, burst 9), C (arrival 5, burst 7), D (arrival 6, burst 8). Shortest remaining time first (pre-emptive) is used, and context switches take no time. Ties go to the job that arrived first. What is the average turnaround time? <span class="xm">[5]</span>

> [!answerlines|6]
>

<span class="xq">4</span> This question is about **processes and system calls**.

<span class="xp">(a)</span> A program copies 749026 bytes from a file with read system calls that each return up to 512 bytes, and each call fills the buffer except possibly the last. How many of these calls return data? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 
```python
import os
total = 0
for i in range(4):
    if os.fork() == 0:
        os._exit(i * 4 + 1)
for i in range(4):
    pid, status = os.wait()
    total += os.waitstatus_to_exitcode(status)
print(total)
```
All the forks succeed. What does the program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A program writes 52000 records. Each write system call has an overhead of 200 ns. With buffering, one call writes 10 records. How many milliseconds of overhead does buffering save? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
import os
for i in range(5):
    if os.fork() == 0:
        break
print('x')
```
All calls to fork succeed. How many new processes are created, not counting the original? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **TCP and UDP**.

<span class="xp">(a)</span> A TCP connection has a window of 8000 bytes and a round-trip time of 200 ms on a path whose slowest link is 50 Mbit/s. With no loss and no header overhead, what is its maximum throughput in Mbit/s? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A TCP sender has SRTT = 200 ms and RTTVAR = 8 ms. A new sample of 140 ms arrives. Update RTTVAR first with $\beta = 1/4$ (using the old SRTT), then SRTT with $\alpha = 1/8$. What is the new RTO = SRTT + 4 × RTTVAR in ms, ignoring any minimum? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Packets of 1500 bytes are sent over a 2 Mbit/s link with a round-trip time of 30 ms, using a sliding window of 4 packets. The time to send ACKs is ignored and nothing is lost. What percentage of the time is the link busy? Use $U = N(L/R)/(RTT + L/R)$, up to 100%. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A TCP Reno connection starts with `cwnd` = 1 and `ssthresh` = 8 segments. In slow start `cwnd` doubles each round trip but does not go above `ssthresh`. After that it rises by 1 each round trip. At the end of round trip 6, a timeout occurs. List `cwnd` for round trips 1 to 10. (After duplicate ACKs, `cwnd` continues from the new `ssthresh`. After a timeout it restarts at 1.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **graph algorithms**.

<span class="xp">(a)</span> A graph has these weighted edges: AB 26, AC 18, AE 27, BC 5, BD 13, CF 24, DE 3, DF 23, EF 17. What is the total weight of its minimum spanning tree? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A directed graph has the vertices A, B, C, D, E, F, G and the edges B to D, C to A, E to A, E to C, F to A, F to G, G to A. Kahn's algorithm repeatedly removes a vertex with in-degree 0, choosing the first in alphabetical order when there are several. Give the topological order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A directed graph has the vertices A, B, C, D, E, F, G and the edges B to D, D to C, D to F, E to B, E to F, F to A, F to B, G to D. How many strongly connected components does it have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> During the Floyd-Warshall algorithm the current distance from 1 to 4 is 5, from 1 to 2 is 6, from 2 to 4 is 6 and from 4 to 1 is 6. Vertex 2 is now allowed as an intermediate vertex. What is the new distance from 1 to 4? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **virtual memory**.

<span class="xp">(a)</span> A system has pages of 128 bytes. Page 9 is stored in frame 17. What is the physical address, in decimal, for the virtual address 1159? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A TLB has 48 entries and pages are 16 KiB. What is the TLB reach in KiB? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A 39-bit virtual address is split into three 9-bit indices (level 1 first, from the most significant end) and a 12-bit offset. For the address 0x5709199E9, what is the level 1 index in decimal? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A memory access normally takes 50 ns. One access in 100000 causes a page fault, which takes 5 ms to service in total. What is the effective access time in ns, to 3 significant figures? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> A system has pages of 100 bytes. What is the page offset of the virtual address 683? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Discuss the advantages and costs of virtual memory. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
