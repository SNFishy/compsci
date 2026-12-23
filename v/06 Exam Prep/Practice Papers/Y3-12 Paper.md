---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y3-12"
marks: 80
type: "paper"
markscheme: "Y3-12 Mark Scheme"
chapters: [39, 40, 41, 42, 43, 44, 45, 46]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y3-12"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y3-12 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y3-12 · University computer science, third year
> **University Year 3 examination · Paper 12**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y3-12 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y3-12 Paper.md", "code": "Y3-12", "mins": 120, "qs": [[1, 6], [2, 7], [3, 7], [4, 7], [5, 9], [6, 9], [7, 9], [8, 10], [9, 10], [10, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y3-12", "paper": "06 Exam Prep/Practice Papers/Y3-12 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y3-12", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y3-12 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y3-12 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y3-12 Mark Scheme.md", "code": "Y3-12", "marks": 80})
```

<span class="xq">1</span> This question is about **kernels, protection and virtualisation**.

<span class="xp">(a)</span> A file has mode 516, and its group is sales. Can cy, who owns the file and is in group sales, write it? Only the first matching class (owner, group, others) is checked, and nobody is the superuser. Answer yes or no. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A program creates a directory asking for mode 777, and its umask is 027. Every bit set in the umask is cleared from the mode. What mode does the directory get, as three octal digits? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A server handles 5000 virtual machine exits per second, and each costs 1 microseconds of overhead. Batching cuts their number to one quarter. What percentage of one core is then lost? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **kernels, protection and virtualisation**.

<span class="xp">(a)</span> A guest uses 5-level page tables and the host uses 3-level nested page tables. With no caching of any kind, how many memory references does one address translation need? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A server handles 200000 system calls per second, and each costs 0.5 microseconds of overhead. What percentage of one core is lost? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A file has mode 313, and its group is dev. Can ana, who is not the owner but is in group dev, write it? Only the first matching class (owner, group, others) is checked, and nobody is the superuser. Answer yes or no. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **cryptography and network security**.

<span class="xp">(a)</span> Two messages were wrongly encrypted with the same one-time pad key. The ciphertexts are `01011011` and `01000100`, and the first message is known to be `00000101`. Find the second message. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An attacker tests $10^{9}$ keys per second. How many seconds, on average, does it take to find a 56-bit key by brute force? (On average, half of the keys are tried.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> In a Diffie-Hellman exchange $p = 23$ and $g = 5$. Alice's secret is 11. What public value does she send? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **caches and pipelining**.

<span class="xp">(a)</span> A 4-stage pipeline runs 200 instructions with 25 stall cycles in total. How many cycles does it take from the first fetch to the end of the last instruction? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A cache has 4 sets and 32-byte blocks. For the byte address 2326 (decimal), what is the block offset, in decimal? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> This code runs on the classic five-stage pipeline (IF, ID, EX, MEM, WB). The first register named is the destination.
```text
sub  r2, r7, r2
load r4, 0(r8)
load r3, 0(r4)
```
Results are forwarded, so only an instruction that uses a loaded value straight after the load must wait (1 cycle). How many stall cycles are needed in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **automata and computability**.

<span class="xp">(a)</span> An NFA has start state A and these moves: A on 0 to B; A on 1 to B or C; B on 0 to C; B on 1 to nowhere; C on 0 to nowhere; C on 1 to nowhere. The subset construction is applied, starting from {A}. How many states can be reached in the DFA? Count the empty set if it is reached. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An NFA has start state A and these moves: A on 0 to A; A on 1 to C; B on 0 to A or B; B on 1 to A; C on 0 to B or C; C on 1 to A or B. List, in alphabetical order, all the states it could be in after reading 0111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A DFA reads a binary number, most significant bit first. Its state is the remainder modulo 6, starting at 0, and on bit $b$ it moves from $r$ to $(2r + b) \bmod 6$. In which state does it finish on input 10110011? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **multicore and parallel performance**.

<span class="xp">(a)</span> A job takes 60 s on one core and 12 s on 64 cores. What is its efficiency as a percentage? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 30% of a program's running time is serial. What is the limit on its speedup for a fixed problem size, however many cores are used? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A program has a measured speedup of 6.9 on 20 cores. Use Amdahl's law to estimate its serial fraction as a percentage. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A computation has work 1200 and span 20 (in steps). What is its parallelism, the largest speedup possible with any number of cores? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **network flow and matching**.

<span class="xp">(a)</span> Some edges of a network are given as flow/capacity: s to d: 1/15; c to d: 4/8; c to a: 7/14; a to t: 9/16. By how much can the flow be increased along the residual path s, d, c, a, t? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Edmonds-Karp is run on this network, searching neighbours in alphabetical order: s to a: 13, s to b: 5, s to d: 4, a to b: 7, a to c: 4, a to d: 6, a to t: 5, b to c: 7, b to d: 8, c to d: 3, c to t: 13, d to t: 3. List the amount added by each augmenting path, in order. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A flow network has these edges and capacities: s to a: 7, s to b: 3, a to b: 2, a to t: 6, b to a: 3, b to t: 8. What is the capacity of the cut with S = {a, s} and T = {b, t}? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **P, NP and NP-completeness**.

<span class="xp">(a)</span> A graph has 11 vertices, and its smallest vertex cover has 4 vertices. How many vertices are in its largest independent set? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The 2-approximation for vertex cover takes edges in this order: (3,4), (5,6), (3,5), (6,8), (4,7), (1,8). Whenever neither end of an edge is in the cover, it adds both. List the vertices of the cover in increasing order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The formula $(x_1 \lor \lnot x_2 \lor x_3) \land (x_2 \lor \lnot x_3 \lor x_4) \land (x_1 \lor \lnot x_3 \lor \lnot x_4) \land (\lnot x_1 \lor x_3 \lor x_4)$ is reduced to independent set: one triangle for each clause, plus an edge between every pair of opposite literals. How many edges does the graph have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Take the formula $(\lnot x_1 \lor \lnot x_3 \lor x_4) \land (x_1 \lor x_3 \lor x_4) \land (\lnot x_1 \lor \lnot x_2 \lor \lnot x_4) \land (x_1 \lor \lnot x_3 \lor \lnot x_4) \land (x_1 \lor \lnot x_2 \lor \lnot x_4)$ and the assignment $x_1 = 0$, $x_2 = 0$, $x_3 = 1$, $x_4 = 1$ (1 is true). How many of the clauses are satisfied? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question is about **distributed systems**.

<span class="xp">(a)</span> Three processes keep vector clocks (P1, P2, P3), all starting at 0, 0, 0. A process adds 1 to its own entry for every event. A receive first takes the larger value in each position. Events in order: a: P1 sends m1 to P3; b: P3 receives m1; c: P1 sends m2 to P3; d: P3 sends m3 to P2; e: P2 receives m3; f: P3 receives m2. Give the vector timestamp of event f as three numbers separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A client sends a request at 184 ms and gets the reply at 206 ms (client clock). The server receives the request at 136 ms and replies at 142 ms (server clock). What is the total network delay for the round trip, in ms, not counting the server's own time? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Each replica works with probability 0.9, independently of the others. A service has 3 replicas and needs only one of them. What is its availability as a percentage? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A Raft group has 5 servers. The leader's log ends at entry 25. The highest entry known to match on each follower is 21, 23, 25, 25. All these entries are from the leader's current term. What is the highest entry that is committed? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">10</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A university must assign students to projects. Each student lists acceptable projects, and each project has a limit on numbers. Explain how to solve this with maximum flow and why the answer is correct. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
