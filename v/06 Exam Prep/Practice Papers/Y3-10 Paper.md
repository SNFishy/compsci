---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y3-10"
marks: 80
type: "paper"
markscheme: "Y3-10 Mark Scheme"
chapters: [39, 40, 41, 42, 43, 44, 45]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y3-10"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y3-10 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y3-10 · University computer science, third year
> **University Year 3 examination · Paper 10**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y3-10 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y3-10 Paper.md", "code": "Y3-10", "mins": 120, "qs": [[1, 7], [2, 10], [3, 10], [4, 11], [5, 11], [6, 12], [7, 13], [8, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y3-10", "paper": "06 Exam Prep/Practice Papers/Y3-10 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y3-10", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y3-10 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y3-10 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y3-10 Mark Scheme.md", "code": "Y3-10", "marks": 80})
```

<span class="xq">1</span> This question is about **network flow and matching**.

<span class="xp">(a)</span> Edmonds-Karp is run on this network, searching neighbours in alphabetical order: s to a: 8, s to b: 5, s to c: 6, a to b: 3, a to c: 7, b to c: 8, b to d: 6, b to t: 11, c to t: 3, d to t: 4. List the amount added by each augmenting path, in order. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Each worker can do these jobs: Ana: 2; Ben: 2, 4, 5; Cy: 1, 3, 4; Dee: 3; Eli: 4. Each worker takes at most one job and each job at most one worker. What is the size of the largest matching? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **cryptography and network security**.

<span class="xp">(a)</span> In a Diffie-Hellman exchange $p = 29$ and $g = 10$. Alice's secret is 2, and she receives 3 from Bob. What is the shared secret? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 114 people each want a separate secret key with every other person, using symmetric encryption only. How many keys are needed in total? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> An ideal hash function has 64-bit digests. Finding a collision (any two inputs with the same digest) takes about $2^k$ tries. What is $k$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Encrypt the message $m = 78$ with the RSA public key $n = 253$, $e = 17$ (no padding). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **automata and computability**.

<span class="xp">(a)</span> How many binary strings of length 5 start and end with the same symbol? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An NFA has start state A and these moves: A on 0 to B or C; A on 1 to B; B on 0 to nowhere; B on 1 to nowhere; C on 0 to A; C on 1 to A or C. List, in alphabetical order, all the states it could be in after reading 010. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A DFA reads a binary number, most significant bit first. Its state is the remainder modulo 11, starting at 0, and on bit $b$ it moves from $r$ to $(2r + b) \bmod 11$. In which state does it finish on input 10111010? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A DFA has start state 0 and these moves: from 0: on 0 to 2, on 1 to 2; from 1: on 0 to 0, on 1 to 2; from 2: on 0 to 0, on 1 to 1; from 3: on 0 to 3, on 1 to 0. List the states it visits on input 101011, including the start state. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **multicore and parallel performance**.

<span class="xp">(a)</span> An array of 24 counters, 16 bytes each, starts at the beginning of a 32-byte cache block. Each thread updates its own counter. How many different cache blocks hold the counters? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 3 cores follow the MESI protocol. One block starts Invalid in every cache. These accesses to it happen in order: core 2 reads, core 1 reads, core 2 reads, core 2 reads, core 2 writes. A block changed by one core and read by another becomes Shared in both. Give the final state in each core, in the order core 0, core 1, core 2, as letters separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A computation has work 800 and span 20 (in steps). What is its parallelism, the largest speedup possible with any number of cores? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> On 10 cores, a program spends 20% of its time in serial code and the rest with all the cores busy. What scaled speedup does Gustafson's law give? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> 95% of a program's running time can be divided perfectly among cores, and the rest is serial. What speedup does Amdahl's law give for 6 cores? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **kernels, protection and virtualisation**.

<span class="xp">(a)</span> A program creates a file asking for mode 666, and its umask is 007. Every bit set in the umask is cleared from the mode. What mode does the file get, as three octal digits? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A guest uses 3-level page tables and the host uses 2-level nested page tables. With no caching of any kind, how many memory references does one address translation need? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A file has mode 756, and its group is sales. Can cy, who owns the file and is in group sales, execute it? Only the first matching class (owner, group, others) is checked, and nobody is the superuser. Answer yes or no. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A server handles 200000 system calls per second, and each costs 1.5 microseconds of overhead. Batching cuts their number to one fifth. What percentage of one core is then lost? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A file has the octal mode 470. Write the mode as nine binary digits (owner, group, others). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **caches and pipelining**.

<span class="xp">(a)</span> A 128 KiB 4-way set-associative cache has 16-byte blocks. Addresses have 32 bits and 1 KiB = 1024 bytes. How many bits are in the tag field? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> L1 has a hit time of 1 cycles and a miss rate of 4%. L2 has a hit time of 12 cycles, and 25% of the accesses that reach it miss. Memory takes a further 200 cycles. What is the average memory access time in cycles? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A direct-mapped cache with 4 lines has 32-byte blocks and starts empty. The byte addresses 64, 64, 352, 176, 704, 708, 356, 720 are read in that order. Write H for a hit or M for a miss for each access, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A 6-stage pipeline runs 20 instructions with 40 stall cycles in total. How many cycles does it take from the first fetch to the end of the last instruction? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **P, NP and NP-completeness**.

<span class="xp">(a)</span> How many of the 8 assignments to $x_1, x_2, x_3$ satisfy $(x_1 \lor x_2) \land (\lnot x_2 \lor x_3) \land (x_2 \lor x_3)$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A graph on vertices 1 to 8 has the edges (4,5), (5,6), (2,6), (1,4), (1,2), (3,7). How many vertices are in a smallest vertex cover? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The formula $(\lnot x_1 \lor \lnot x_2 \lor x_4) \land (\lnot x_1 \lor \lnot x_2 \lor x_5) \land (\lnot x_2 \lor \lnot x_4 \lor \lnot x_5) \land (x_2 \lor \lnot x_3 \lor x_5)$ is reduced to independent set: one triangle for each clause, plus an edge between every pair of opposite literals. How many edges does the graph have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Take the formula $(x_2 \lor \lnot x_3 \lor \lnot x_4) \land (\lnot x_1 \lor \lnot x_3 \lor x_4) \land (x_2 \lor x_3 \lor x_4) \land (\lnot x_1 \lor \lnot x_2 \lor \lnot x_3)$ and the assignment $x_1 = 0$, $x_2 = 1$, $x_3 = 0$, $x_4 = 1$ (1 is true). How many of the clauses are satisfied? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A program tests all subsets for a set of 30 items for subset sum, checking ten million per second. How many seconds does the full search take? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A delivery company asks for a program that always finds the shortest round trip through 200 addresses, and quickly. Discuss what you would tell them and what you would offer. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
