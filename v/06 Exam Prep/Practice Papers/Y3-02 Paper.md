---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y3-02"
marks: 80
type: "paper"
markscheme: "Y3-02 Mark Scheme"
chapters: [39, 40, 41, 42, 43, 44, 45, 46]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y3-02"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y3-02 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y3-02 · University computer science, third year
> **University Year 3 examination · Paper 2**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y3-02 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y3-02 Paper.md", "code": "Y3-02", "mins": 120, "qs": [[1, 4], [2, 6], [3, 7], [4, 7], [5, 8], [6, 8], [7, 10], [8, 11], [9, 13], [10, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y3-02", "paper": "06 Exam Prep/Practice Papers/Y3-02 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y3-02", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y3-02 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y3-02 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y3-02 Mark Scheme.md", "code": "Y3-02", "marks": 80})
```

<span class="xq">1</span> This question is about **multicore and parallel performance**.

<span class="xp">(a)</span> 25% of a program's running time is serial. What is the limit on its speedup for a fixed problem size, however many cores are used? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 512 numbers are added using a balanced tree of additions, each taking 1 step. What is the span, in steps? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **cryptography and network security**.

<span class="xp">(a)</span> An attacker tests $10^{12}$ keys per second. How many seconds, on average, does it take to find a 48-bit key by brute force? (On average, half of the keys are tried.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> In a Diffie-Hellman exchange $p = 29$ and $g = 2$. Alice's secret is 15. What public value does she send? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Encrypt the message `01000110` with the one-time pad key `00011111`. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **caches and pipelining**.

<span class="xp">(a)</span> A program runs 4 billion instructions (1 billion = 1000000000) with a CPI of 2.5 on a 2.5 GHz processor. How many seconds does it take? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A cache has 16 sets and 16-byte blocks. For the byte address 937 (decimal), what is the set index, in decimal? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> L1 has a hit time of 2 cycles and a miss rate of 8%. L2 has a hit time of 12 cycles, and 30% of the accesses that reach it miss. Memory takes a further 250 cycles. What is the average memory access time in cycles? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **network flow and matching**.

<span class="xp">(a)</span> A flow network has these edges and capacities: s to a: 3, s to b: 4, a to t: 14, b to t: 11. Find the value of the maximum flow from s to t. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Each worker can do these jobs: Ana: 1, 2; Ben: 2, 3, 4; Cy: 4, 5; Dee: 2, 3, 4; Eli: 1, 4. Each worker takes at most one job and each job at most one worker. What is the size of the largest matching? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **automata and computability**.

<span class="xp">(a)</span> An NFA has start state A and these moves: A on 0 to nowhere; A on 1 to B or C; B on 0 to A; B on 1 to B; C on 0 to B or C; C on 1 to A. List, in alphabetical order, all the states it could be in after reading 11111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A DFA has start state 0 and these moves: from 0: on 0 to 1, on 1 to 2; from 1: on 0 to 0, on 1 to 2; from 2: on 0 to 2, on 1 to 1. List the states it visits on input 10110, including the start state. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> How many binary strings of length 5 have exactly two 1s? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **kernels, protection and virtualisation**.

<span class="xp">(a)</span> A file has the octal mode 511. Write the mode as nine binary digits (owner, group, others). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A server handles 100000 virtual machine exits per second, and each costs 1 microseconds of overhead. Batching cuts their number to one fifth. What percentage of one core is then lost? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A program creates a file asking for mode 666, and its umask is 077. Every bit set in the umask is cleared from the mode. What mode does the file get, as three octal digits? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A file has mode 027, and its group is dev. Can ben, who owns the file and is in group dev, execute it? Only the first matching class (owner, group, others) is checked, and nobody is the superuser. Answer yes or no. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **P, NP and NP-completeness**.

<span class="xp">(a)</span> The formula $(\lnot x_2 \lor \lnot x_3 \lor x_5) \land (x_1 \lor x_3 \lor \lnot x_5) \land (\lnot x_1 \lor x_2 \lor x_4) \land (\lnot x_1 \lor \lnot x_4 \lor x_5)$ is reduced to independent set: one triangle for each clause, plus an edge between every pair of opposite literals. How many edges does the graph have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> How many of the 8 assignments to $x_1, x_2, x_3$ satisfy $(x_1 \lor \lnot x_2) \land (x_1 \lor x_2) \land (x_1 \lor \lnot x_3)$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> To reduce independent set to clique, a graph with 21 vertices and 49 edges is replaced by its complement (no self-loops). How many edges does the complement have? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Take the formula $(x_1 \lor x_3 \lor \lnot x_4) \land (x_1 \lor x_2 \lor \lnot x_3) \land (x_1 \lor x_2 \lor x_4) \land (x_1 \lor \lnot x_3 \lor \lnot x_4) \land (\lnot x_1 \lor x_2 \lor x_3)$ and the assignment $x_1 = 1$, $x_2 = 0$, $x_3 = 0$, $x_4 = 1$ (1 is true). How many of the clauses are satisfied? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **multicore and parallel performance**.

<span class="xp">(a)</span> A function takes 80% of a program's running time. It is rewritten to run 2 times as fast and nothing else changes. What is the speedup of the whole program? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 2048 numbers are added using a balanced tree of additions, each taking 1 step. What is the span, in steps? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 3 cores follow the MESI protocol. One block starts Invalid in every cache. These accesses to it happen in order: core 2 reads, core 2 reads, core 1 reads, core 2 reads, core 0 reads. A block changed by one core and read by another becomes Shared in both. Give the final state in each core, in the order core 0, core 1, core 2, as letters separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 80% of a program's running time can be divided perfectly among cores, and the rest is serial. What speedup does Amdahl's law give for 4 cores? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> An array of 24 counters, 4 bytes each, starts at the beginning of a 32-byte cache block. Each thread updates its own counter. How many different cache blocks hold the counters? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question is about **distributed systems**.

<span class="xp">(a)</span> All Lamport clocks start at 0. Every event (local, send or receive) adds 1, and a receive first takes the larger of the two values. Events in order: a: P2 sends m1 to P3; b: P3 receives m1; c: P1 does a local step; d: P1 sends m2 to P3; e: P3 receives m2; f: P1 sends m3 to P2; g: P3 sends m4 to P1. List the Lamport timestamps of the events in the order given. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Three processes keep vector clocks (P1, P2, P3), all starting at 0, 0, 0. A process adds 1 to its own entry for every event. A receive first takes the larger value in each position. Events in order: a: P2 sends m1 to P1; b: P1 receives m1; c: P1 does a local step; d: P2 sends m2 to P3; e: P3 receives m2; f: P2 sends m3 to P1; g: P3 sends m4 to P2. Give the vector timestamp of event e as three numbers separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A client sends a request at 694 ms and gets the reply at 768 ms (client clock). The server receives the request at 709 ms and replies at 713 ms (server clock). What is the total network delay for the round trip, in ms, not counting the server's own time? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Each replica works with probability 0.99, independently of the others. A service has 2 replicas and needs only one of them. What is its availability as a percentage? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A consensus group has 6 servers. What is the largest number of crash faults it can survive, using majority quorums? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">10</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company advertises a tool that reads any program and always reports correctly whether it contains an infinite loop. Explain why the claim cannot be true, and what a useful tool can do. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
