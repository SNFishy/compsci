---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y2-15"
marks: 80
type: "paper"
markscheme: "Y2-15 Mark Scheme"
chapters: [29, 30, 31, 32, 33, 35, 36, 38]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-15"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-15 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y2-15 · University computer science, second year
> **University Year 2 examination · Paper 15**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y2-15 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y2-15 Paper.md", "code": "Y2-15", "mins": 120, "qs": [[1, 6], [2, 7], [3, 8], [4, 9], [5, 10], [6, 10], [7, 11], [8, 13], [9, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y2-15", "paper": "06 Exam Prep/Practice Papers/Y2-15 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-15", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y2-15 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y2-15 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y2-15 Mark Scheme.md", "code": "Y2-15", "marks": 80})
```

<span class="xq">1</span> This question is about **concurrency and synchronisation**.

<span class="xp">(a)</span> A semaphore starts at 1. These calls happen in order: T1 acquire, T2 acquire, T3 acquire, T4 acquire, T5 acquire, T6 acquire, T7 acquire, T8 acquire. A release wakes the thread that has waited longest, if there is one, and otherwise adds 1 to the counter. How many threads are waiting at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The shared variable x is 32. Thread A runs `x -= 1` and thread B runs `x += 9` without a lock. Each statement is a read of x followed by a write of the new value. The steps happen in this order: A reads, B reads, B writes, A writes. What is the final value of x? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **greedy algorithms**.

<span class="xp">(a)</span> A machine has coins of 1, 4, 14. It pays 13 by always using the largest coin that fits. How many more coins does it use than the best possible payment? (Answer 0 if it is already the best.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Requests for a room are given as (start, finish): (9, 10), (9, 16), (15, 21), (0, 4), (5, 9), (13, 15), (8, 11), (16, 23). A request may start exactly when another ends. What is the largest number of requests that can be accepted? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **graph algorithms**.

<span class="xp">(a)</span> During the Floyd-Warshall algorithm the current distance from 4 to 1 is infinity, from 4 to 2 is 2, from 2 to 1 is 6 and from 1 to 4 is 4. Vertex 2 is now allowed as an intermediate vertex. What is the new distance from 4 to 1? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An undirected graph has the edges AB, AC, BD, BF, DE, EF, EG. Breadth-first search starts at F and adds neighbours to the queue in alphabetical order. List the vertices in the order they are visited, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A directed graph has the vertices A, B, C, D, E and the edges A to B, A to C, A to D, B to A, B to D, D to C, E to C. How many strongly connected components does it have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **routing and the network layer**.

<span class="xp">(a)</span> Router X has neighbours A (link cost 9), B (link cost 2), C (link cost 1). Their advertised distances to network Z are A: 13, B: 1, C: 12. Which neighbour does X choose as its next hop to Z? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> How many usable host addresses are there in the subnet 172.26.246.144/28? (Leave out the network and broadcast addresses.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A forwarding table has these rows: 192.32.132.0/24 to E; 192.32.0.0/16 to B; 192.32.128.0/20 to C; 0.0.0.0/0 to D; 192.0.0.0/8 to G. To which output is a packet for 192.111.61.2 sent? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> An IPv4 packet of 2620 bytes, including a 20-byte header, must cross a link with an MTU of 1000 bytes. Every fragment also has a 20-byte header. All fragments except the last are as large as possible. List the values of the fragment offset field, in units of 8 bytes. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **file systems and storage**.

<span class="xp">(a)</span> Garbage collection on an SSD always reclaims blocks in which 50% of the pages are still live. Using $W = 1/(1-u)$, find the write amplification. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A hard disk spins at 6000 RPM with an average seek time of 4 ms and a transfer rate of 250 MB/s. Find the average time in ms to read one random block of 8 kB. (1 kB = 1000 bytes, 1 MB = 1000000 bytes.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The disk head is at track 138. Requests arrive in this order: 107, 63, 194, 110, 54, 70. They are served with shortest seek time first (SSTF). List the tracks in the order they are served. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> An inode has 14 direct pointers, one single indirect pointer and one double indirect pointer. Blocks are 4096 bytes and each pointer is 8 bytes. How many data blocks can the largest file have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **CPU scheduling**.

<span class="xp">(a)</span> 3 processes share one CPU by round robin with a quantum of 5 ms. Each switch from one process to the next takes 0.2 ms, and every process always uses its full quantum. How many milliseconds pass between the end of one turn of a process and the start of its next turn? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> These jobs arrive at the times shown: A (arrival 0, burst 6), B (arrival 7, burst 8), C (arrival 8, burst 9). Round robin is used with a quantum of 2, and context switches take no time. A job that arrives exactly when a quantum ends joins the queue before the job that was stopped. What is the average response time? <span class="xm">[5]</span>

> [!answerlines|6]
>

<span class="xp">(c)</span> A job arrives at time 16 ms, first runs at 18 ms and finishes at 35 ms. It needs 7 ms of CPU time and does no input or output. What is its turnaround time in ms? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **dynamic programming**.

<span class="xp">(a)</span> What is the length of the longest common subsequence of `ADADB` and `CDAAB`? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> There are plenty of coins of 1, 3, 5. What is the smallest number of coins that make 17? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Numbers are chosen from the list `[6, 6, 9, 14, 4, 11]` so that no two chosen numbers are next to each other in the list. What is the largest possible sum? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **processes and system calls**.

<span class="xp">(a)</span> 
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

<span class="xp">(b)</span> 
```python
import os
total = 0
for i in range(5):
    if os.fork() == 0:
        os._exit(i * 3 + 8)
for i in range(5):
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
x = 11
pid = os.fork()
if pid == 0:
    x = x - 4
else:
    os.wait()
    x = x + 4
x = x + 3
print(x)
```
The fork succeeds. Give the two numbers in the order in which they appear on the screen, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A program copies 663199 bytes from a file with read system calls that each return up to 1 byte, and each call fills the buffer except possibly the last. How many of these calls return data? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A system makes 4000 context switches per second, and each takes 10 microseconds. How many milliseconds of each second are spent on switching? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Discuss why the internet uses one kind of routing protocol inside a network and a different kind between networks. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
