---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y2-01"
marks: 80
type: "paper"
markscheme: "Y2-01 Mark Scheme"
chapters: [29, 30, 31, 32, 33, 34, 35, 37, 38]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-01"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-01 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y2-01 · University computer science, second year
> **University Year 2 examination · Paper 1**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y2-01 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y2-01 Paper.md", "code": "Y2-01", "mins": 120, "qs": [[1, 3], [2, 6], [3, 7], [4, 7], [5, 7], [6, 9], [7, 11], [8, 11], [9, 13], [10, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y2-01", "paper": "06 Exam Prep/Practice Papers/Y2-01 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-01", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y2-01 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y2-01 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y2-01 Mark Scheme.md", "code": "Y2-01", "marks": 80})
```

<span class="xq">1</span> This question is about **virtual memory**.

<span class="xp">(a)</span> Pages are 4 KiB (4096 bytes). The page table maps pages 0 to 7 to frames 0x5, 0xF, 0x9, 0x7, 0x6, 0xE, 0xD, 0x1 in that order. What is the physical address, in hex, for the virtual address 0x27B7? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **greedy algorithms**.

<span class="xp">(a)</span> A bag holds 19 kg. The goods can be divided: A has 12 kg worth 36 in total, B has 5 kg worth 40 in total, C has 6 kg worth 72 in total. What is the greatest total value that fits? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A machine has coins of 1, 11, 13. It pays 22 by always using the largest coin that fits. How many coins does it use? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **routing and the network layer**.

<span class="xp">(a)</span> An IPv4 packet of 3520 bytes, including a 20-byte header, must cross a link with an MTU of 1000 bytes. Every fragment also has a 20-byte header. How many fragments are needed? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A subnet must hold 50 hosts. What is the longest prefix length that has room for them? Give just the number after the slash. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A forwarding table has these rows: 203.93.0.0/20 to G; 203.93.4.0/24 to D; 203.0.0.0/8 to F; 203.93.0.0/16 to B; 0.0.0.0/0 to A. To which output is a packet for 203.15.32.13 sent? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **dynamic programming**.

<span class="xp">(a)</span> Requests are given as (start, finish) with a value: (3, 5) value 8, (9, 12) value 2, (12, 18) value 10, (15, 22) value 3. Chosen requests must not overlap, but one may start exactly when another ends. What is the largest total value? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Numbers are chosen from the list `[16, 7, 13, 8, 17, 2, 16, 3]` so that no two chosen numbers are next to each other in the list. What is the largest possible sum? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **TCP and UDP**.

<span class="xp">(a)</span> A TCP Reno connection starts with `cwnd` = 1 and `ssthresh` = 4 segments. In slow start `cwnd` doubles each round trip but does not go above `ssthresh`. After that it rises by 1 each round trip. At the end of round trip 7, a timeout occurs. List `cwnd` for round trips 1 to 11. (After duplicate ACKs, `cwnd` continues from the new `ssthresh`. After a timeout it restarts at 1.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A TCP sender has SRTT = 160 ms and RTTVAR = 10 ms. A new sample of 180 ms arrives. Update RTTVAR first with $\beta = 1/4$ (using the old SRTT), then SRTT with $\alpha = 1/8$. What is the new RTO = SRTT + 4 × RTTVAR in ms, ignoring any minimum? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **graph algorithms**.

<span class="xp">(a)</span> An undirected graph has the edges AB, AC, AD, AF, BE, BG, DE, EG. A recursive depth-first search starts at C and tries neighbours in alphabetical order. List the vertices in the order they are first visited, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> During the Floyd-Warshall algorithm the current distance from 4 to 3 is 7, from 4 to 2 is 1, from 2 to 3 is 11 and from 3 to 4 is 13. Vertex 2 is now allowed as an intermediate vertex. What is the new distance from 4 to 3? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A directed graph has these weighted edges: S to D (5), S to C (3), B to D (1), A to B (-2), D to B (7), C to A (8), D to C (5). Give the shortest distances from S to A, B, C and D in that order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **CPU scheduling**.

<span class="xp">(a)</span> These jobs all arrive at time 0, in the order shown: A (burst 7), B (burst 8), C (burst 8). Round robin is used with a quantum of 1, and context switches take no time. What is the average waiting time? <span class="xm">[5]</span>

> [!answerlines|6]
>

<span class="xp">(b)</span> 12 processes share one CPU by round robin with a quantum of 5 ms. Each switch from one process to the next takes 0.1 ms, and every process always uses its full quantum. How many milliseconds pass between the end of one turn of a process and the start of its next turn? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A scheduler predicts CPU bursts with an exponential average and alpha = 0.25. The first estimate is 16 ms, and the measured bursts are then 6, 22, 15 ms. What is the estimate for the next burst, in ms? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **concurrency and synchronisation**.

<span class="xp">(a)</span> 7 threads share a pool of identical resources. Each thread needs 2 of them to finish and takes them one at a time, keeping the ones it has while it waits. Finished threads return everything. What is the smallest number of resources that makes deadlock impossible? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The shared variable x is 14. Thread A runs `x += 7` and thread B runs `x += 20` without a lock. Each statement is a read of x followed by a write of the new value. The steps happen in this order: A reads, A writes, B reads, B writes. What is the final value of x? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A semaphore starts at 1. These calls happen in order: T1 acquire, T2 acquire, T3 acquire, T4 acquire, T1 release, T5 acquire, T2 release. A release wakes the thread that has waited longest, if there is one, and otherwise adds 1 to the counter. What is the value of the counter at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Thread 1 runs 6 atomic steps and thread 2 runs 5 atomic steps. The steps of each thread stay in their own order. In how many different orders can all the steps be interleaved? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question is about **processes and system calls**.

<span class="xp">(a)</span> Each time slice lasts 200 microseconds and is followed by a context switch of 4 microseconds. Every slice is fully used. What percentage of the total time is spent on context switches? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 
```python
import os
x = 20
pid = os.fork()
if pid == 0:
    x = x * 5
else:
    os.wait()
    x = x + 9
x = x + 1
print(x)
```
The fork succeeds. Give the two numbers in the order in which they appear on the screen, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 
```python
import os
for i in range(3):
    os.fork()
if os.fork() == 0:
    os.fork()
    os.fork()
    os.fork()
print('x')
```
All calls to fork succeed. How many new processes are created, not counting the original? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 
```python
import os
total = 0
for i in range(5):
    if os.fork() == 0:
        os._exit(i * 4 + 7)
for i in range(5):
    pid, status = os.wait()
    total += os.waitstatus_to_exitcode(status)
print(total)
```
All the forks succeed. What does the program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> A program copies 39384 bytes from a file with read system calls that each return up to 512 bytes, and each call fills the buffer except possibly the last. How many of these calls return data? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">10</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company runs a server that handles both interactive requests and long overnight reports. Evaluate FCFS, round robin and a multi-level feedback queue for it. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
