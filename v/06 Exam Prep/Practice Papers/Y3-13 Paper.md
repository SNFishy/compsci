---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y3-13"
marks: 80
type: "paper"
markscheme: "Y3-13 Mark Scheme"
chapters: [39, 40, 41, 42, 43, 44, 45, 46]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y3-13"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y3-13 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y3-13 · University computer science, third year
> **University Year 3 examination · Paper 13**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y3-13 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y3-13 Paper.md", "code": "Y3-13", "mins": 120, "qs": [[1, 9], [2, 9], [3, 9], [4, 11], [5, 11], [6, 12], [7, 13], [8, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y3-13", "paper": "06 Exam Prep/Practice Papers/Y3-13 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y3-13", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y3-13 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y3-13 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y3-13 Mark Scheme.md", "code": "Y3-13", "marks": 80})
```

<span class="xq">1</span> This question is about **automata and computability**.

<span class="xp">(a)</span> How many binary strings of length 5 have an even number of 1s (zero is even)? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An NFA has start state A and these moves: A on 0 to C; A on 1 to nowhere; B on 0 to A; B on 1 to B or C; C on 0 to nowhere; C on 1 to C. The subset construction is applied, starting from {A}. How many states can be reached in the DFA? Count the empty set if it is reached. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A DFA has start state 0 and these moves: from 0: on 0 to 1, on 1 to 2; from 1: on 0 to 0, on 1 to 0; from 2: on 0 to 2, on 1 to 2. List the states it visits on input 00111, including the start state. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **kernels, protection and virtualisation**.

<span class="xp">(a)</span> A program creates a file asking for mode 666, and its umask is 002. Every bit set in the umask is cleared from the mode. What mode does the file get, as three octal digits? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A server handles 100000 system calls per second, and each costs 2 microseconds of overhead. Batching cuts their number to one fifth. What percentage of one core is then lost? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A file has mode 062, and its group is sales. Can ben, who is not the owner and is only in group dev, execute it? Only the first matching class (owner, group, others) is checked, and nobody is the superuser. Answer yes or no. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A guest uses 5-level page tables and the host uses 4-level nested tables. 5% of memory accesses miss the TLB, and each miss needs a full nested walk with no caching, at 80 ns for each reference. How many ns does translation add to an average access? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **network flow and matching**.

<span class="xp">(a)</span> A flow network has these edges and capacities: s to a: 11, s to b: 8, s to c: 12, a to d: 7, a to t: 11, b to c: 5, b to d: 5, c to t: 4, d to t: 3. Find the value of the maximum flow from s to t. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Each worker can do these jobs: Ana: 2, 5; Ben: 1, 2; Cy: 1; Dee: 1, 3; Eli: 1, 5. Each worker takes at most one job and each job at most one worker. What is the size of the largest matching? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A flow network has these edges and capacities: s to a: 14, s to b: 7, a to t: 7, b to a: 9, b to t: 11. What is the capacity of the cut with S = {b, s} and T = {a, t}? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **cryptography and network security**.

<span class="xp">(a)</span> In a Diffie-Hellman exchange $p = 31$ and $g = 11$. Alice's secret is 17. What public value does she send? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Two messages were wrongly encrypted with the same one-time pad key. The ciphertexts are `11011101` and `10111011`, and the first message is known to be `00010010`. Find the second message. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An ideal hash function has 256-bit digests. Finding a collision (any two inputs with the same digest) takes about $2^k$ tries. What is $k$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 24 people each want a separate secret key with every other person, using symmetric encryption only. How many keys are needed in total? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> An RSA key uses the primes 5 and 23. What is $\varphi(n)$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **P, NP and NP-completeness**.

<span class="xp">(a)</span> A program tests all subsets for a set of 20 items for subset sum, checking one hundred million per second. How many seconds does the full search take? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The formula $(x_1 \lor \lnot x_4 \lor x_5) \land (\lnot x_1 \lor x_2 \lor x_4) \land (x_2 \lor x_3 \lor x_5)$ is reduced to independent set: one triangle for each clause, plus an edge between every pair of opposite literals. How many edges does the graph have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The 2-approximation for vertex cover takes edges in this order: (5,6), (1,5), (2,4), (4,6), (1,4), (1,6), (4,5), (3,6). Whenever neither end of an edge is in the cover, it adds both. List the vertices of the cover in increasing order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> How many of the 8 assignments to $x_1, x_2, x_3$ satisfy $(x_1 \lor x_3) \land (\lnot x_1 \lor x_2) \land (\lnot x_2 \lor x_3) \land (\lnot x_1 \lor \lnot x_3)$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **multicore and parallel performance**.

<span class="xp">(a)</span> A program has a measured speedup of 6.9 on 10 cores. Use Amdahl's law to estimate its serial fraction as a percentage. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A job takes 240 s on one core and 30 s on 10 cores. What is its efficiency as a percentage? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A computation has work 500 and span 100 (in steps). What is its parallelism, the largest speedup possible with any number of cores? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 25% of a program's running time is serial. What is the limit on its speedup for a fixed problem size, however many cores are used? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> 2 cores follow the MESI protocol. One block starts Invalid in every cache. These accesses to it happen in order: core 0 reads, core 1 writes, core 0 reads, core 1 reads, core 0 reads. A block changed by one core and read by another becomes Shared in both. Give the final state in each core, in the order core 0, core 1, as letters separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **distributed systems**.

<span class="xp">(a)</span> Each replica works with probability 0.9, independently of the others. A service has 2 replicas and needs only one of them. What is its availability as a percentage? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A client sends a request at 614 ms and gets the reply at 635 ms (client clock). The server receives the request at 611 ms and replies at 614 ms (server clock). What is the total network delay for the round trip, in ms, not counting the server's own time? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Three processes keep vector clocks (P1, P2, P3), all starting at 0, 0, 0. A process adds 1 to its own entry for every event. A receive first takes the larger value in each position. Events in order: a: P2 does a local step; b: P3 sends m1 to P2; c: P1 sends m2 to P3; d: P2 receives m1; e: P2 sends m3 to P1; f: P3 receives m2. Give the vector timestamp of event f as three numbers separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> All Lamport clocks start at 0. Every event (local, send or receive) adds 1, and a receive first takes the larger of the two values. Events in order: a: P1 sends m1 to P2; b: P1 sends m2 to P3; c: P2 receives m1; d: P2 does a local step; e: P1 sends m3 to P2; f: P2 receives m3. List the Lamport timestamps of the events in the order given. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> How many servers does a consensus group need, at the least, to survive 2 crash faults, using majority quorums? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A program multiplies two large matrices with three nested loops and runs far slower than the number of arithmetic operations suggests. Explain why, and discuss what a programmer could do. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
