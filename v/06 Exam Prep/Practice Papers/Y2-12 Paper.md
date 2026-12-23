---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y2-12"
marks: 80
type: "paper"
markscheme: "Y2-12 Mark Scheme"
chapters: [29, 30, 32, 33, 34, 37, 38]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-12"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-12 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y2-12 · University computer science, second year
> **University Year 2 examination · Paper 12**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y2-12 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y2-12 Paper.md", "code": "Y2-12", "mins": 120, "qs": [[1, 6], [2, 7], [3, 10], [4, 11], [5, 12], [6, 13], [7, 16], [8, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y2-12", "paper": "06 Exam Prep/Practice Papers/Y2-12 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-12", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y2-12 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y2-12 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y2-12 Mark Scheme.md", "code": "Y2-12", "marks": 80})
```

<span class="xq">1</span> This question is about **virtual memory**.

<span class="xp">(a)</span> A memory access normally takes 100 ns. One access in 200000 causes a page fault, which takes 10 ms to service in total. What is the effective access time in ns, to 3 significant figures? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A system has pages of 100 bytes. Page 7 is stored in frame 13. What is the physical address, in decimal, for the virtual address 729? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **processes and system calls**.

<span class="xp">(a)</span> 
```python
import os
total = 0
for i in range(5):
    if os.fork() == 0:
        os._exit(i * 4 + 4)
for i in range(5):
    pid, status = os.wait()
    total += os.waitstatus_to_exitcode(status)
print(total)
```
All the forks succeed. What does the program print? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Each time slice lasts 4000 microseconds and is followed by a context switch of 3 microseconds. Every slice is fully used. What percentage of the total time is spent on context switches? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A program copies 36619 bytes from a file with read system calls that each return up to 512 bytes, and each call fills the buffer except possibly the last. How many of these calls return data? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **graph algorithms**.

<span class="xp">(a)</span> During the Floyd-Warshall algorithm the current distance from 2 to 4 is 8, from 2 to 3 is 4, from 3 to 4 is 15 and from 4 to 2 is 9. Vertex 3 is now allowed as an intermediate vertex. What is the new distance from 2 to 4? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A graph has these weighted edges: AB 25, AC 14, AD 15, AE 11, BC 4, CE 26, CF 3, DE 21, EF 2. What is the total weight of its minimum spanning tree? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A directed graph has the vertices A, B, C, D, E and the edges B to A, B to C, C to D, E to A, E to D. Kahn's algorithm repeatedly removes a vertex with in-degree 0, choosing the first in alphabetical order when there are several. Give the topological order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **routing and the network layer**.

<span class="xp">(a)</span> A host has the address 10.113.239.23/26. What is the network address of its subnet? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Router X has neighbours A (link cost 3), B (link cost 4), C (link cost 1), D (link cost 3). Their advertised distances to network Z are A: 6, B: 10, C: 14, D: 9. Which neighbour does X choose as its next hop to Z? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> An IPv4 packet of 1620 bytes, including a 20-byte header, must cross a link with an MTU of 800 bytes. Every fragment also has a 20-byte header. All fragments except the last are as large as possible. List the values of the fragment offset field, in units of 8 bytes. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A forwarding table has these rows: 10.177.192.0/24 to F; 10.0.0.0/8 to B; 10.177.0.0/16 to A; 10.177.192.0/18 to G; 0.0.0.0/0 to E. To which output is a packet for 10.177.192.225 sent? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A subnet must hold 200 hosts. What is the longest prefix length that has room for them? Give just the number after the slash. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **greedy algorithms**.

<span class="xp">(a)</span> Requests for a room are given as (start, finish): (5, 8), (10, 14), (10, 13), (0, 6), (12, 18), (6, 9). A request may start exactly when another ends. What is the largest number of requests that can be accepted? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The symbols A, B, C, D occur 13, 15, 17, 4 times in a message (in that order). How many bits does a Huffman code save compared with a fixed-length code of 2 bits per symbol (ignore the code table)? <span class="xm">[5]</span>

> [!answerlines|6]
>

<span class="xp">(c)</span> A machine has coins of 1, 5, 11. It pays 18 by always using the largest coin that fits. How many more coins does it use than the best possible payment? (Answer 0 if it is already the best.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **TCP and UDP**.

<span class="xp">(a)</span> Packets of 1500 bytes are sent over a 1 Mbit/s link with a round-trip time of 100 ms, using stop-and-wait. The time to send ACKs is ignored and nothing is lost. What percentage of the time is the link busy? Use $U = N(L/R)/(RTT + L/R)$, up to 100%. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A TCP sender sends 5 segments of 500 bytes, the first with sequence number 4601. Segment number 3 is lost and the others arrive in order. The receiver keeps out-of-order data and sends one ACK for each segment that arrives. List the acknowledgement numbers it sends. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A TCP sender has SRTT = 200 ms and RTTVAR = 20 ms. A new sample of 96 ms arrives. Update RTTVAR first with $\beta = 1/4$ (using the old SRTT), then SRTT with $\alpha = 1/8$. What is the new RTO = SRTT + 4 × RTTVAR in ms, ignoring any minimum? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A path has a rate of 100 Mbit/s and a round-trip time of 20 ms. What window, in bytes, is needed to keep it full? (1 Mbit = 1000000 bits.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A client opens a TCP connection with a SYN that has sequence number 6864. It then sends 3 segments with 1100, 700, 900 bytes of data. Everything arrives. What acknowledgement number does the server finally send? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **CPU scheduling**.

<span class="xp">(a)</span> A job arrives at time 9 ms, first runs at 9 ms and finishes at 15 ms. It needs 4 ms of CPU time and does no input or output. What is its waiting time in ms? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A scheduler predicts CPU bursts with an exponential average and alpha = 0.25. The first estimate is 8 ms, and the measured bursts are then 23, 19, 5 ms. What is the estimate for the next burst, in ms? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> These jobs arrive at the times shown: A (arrival 0, burst 1), B (arrival 2, burst 8), C (arrival 3, burst 6), D (arrival 5, burst 5), E (arrival 8, burst 7). Non-pre-emptive shortest job first is used, and context switches take no time. Ties go to the job that arrived first, then to alphabetical order. What is the average turnaround time? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A round robin scheduler has a quantum of 50 ms and a context switch time of 0.1 ms. 11 CPU-bound processes always use their full quantum. What percentage of the time does the CPU do useful work? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> These jobs arrive at the times shown: A (arrival 0, burst 7), B (arrival 3, burst 2), C (arrival 4, burst 3), D (arrival 8, burst 3). Shortest remaining time first (pre-emptive) is used, and context switches take no time. Ties go to the job that arrived first. What is the average turnaround time? <span class="xm">[5]</span>

> [!answerlines|6]
>

<span class="xq">8</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A delivery company models a city as a directed graph in which some roads give a refund, so their cost is negative. Evaluate the choice of algorithm for finding the cheapest routes. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
