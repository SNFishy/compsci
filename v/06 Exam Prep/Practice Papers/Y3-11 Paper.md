---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y3-11"
marks: 80
type: "paper"
markscheme: "Y3-11 Mark Scheme"
chapters: [39, 40, 41, 42, 43, 44, 45, 46]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y3-11"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y3-11 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y3-11 · University computer science, third year
> **University Year 3 examination · Paper 11**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y3-11 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y3-11 Paper.md", "code": "Y3-11", "mins": 120, "qs": [[1, 7], [2, 7], [3, 9], [4, 9], [5, 10], [6, 10], [7, 11], [8, 11], [9, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y3-11", "paper": "06 Exam Prep/Practice Papers/Y3-11 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y3-11", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y3-11 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y3-11 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y3-11 Mark Scheme.md", "code": "Y3-11", "marks": 80})
```

<span class="xq">1</span> This question is about **P, NP and NP-completeness**.

<span class="xp">(a)</span> A program tests all assignments for a formula with 24 variables, checking one hundred million per second. How many seconds does the full search take? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A graph has 10 vertices, and its largest independent set has 7 vertices. How many vertices are in its smallest vertex cover? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> The 2-approximation for vertex cover takes edges in this order: (1,3), (1,4), (3,6), (3,4), (1,2), (2,8). Whenever neither end of an edge is in the cover, it adds both. List the vertices of the cover in increasing order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **multicore and parallel performance**.

<span class="xp">(a)</span> A computation has work 1200 and span 40 (in steps). What upper bound does Brent's theorem give for its time on 10 cores with a greedy scheduler? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 2 cores follow the MESI protocol. One block starts Invalid in every cache. These accesses to it happen in order: core 1 reads, core 0 writes, core 1 reads. A block changed by one core and read by another becomes Shared in both. Give the final state in each core, in the order core 0, core 1, as letters separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 96% of a program's running time can be divided perfectly among cores, and the rest is serial. What speedup does Amdahl's law give for 16 cores? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **network flow and matching**.

<span class="xp">(a)</span> A flow network has these edges and capacities: s to a: 7, s to b: 14, a to b: 9, a to t: 8, b to a: 4, b to t: 11. What is the capacity of the cut with S = {a, s} and T = {b, t}? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Some edges of a network are given as flow/capacity: s to d: 9/12; d to c: 4/7; b to c: 6/7; b to t: 13/17. By how much can the flow be increased along the residual path s, d, c, b, t? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Edmonds-Karp is run on this network, searching neighbours in alphabetical order: s to a: 11, s to b: 3, a to b: 7, a to c: 7, b to t: 6, c to t: 9. List the amount added by each augmenting path, in order. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **distributed systems**.

<span class="xp">(a)</span> Three processes keep vector clocks (P1, P2, P3), all starting at 0, 0, 0. A process adds 1 to its own entry for every event. A receive first takes the larger value in each position. Events in order: a: P2 sends m1 to P1; b: P3 sends m2 to P2; c: P1 receives m1; d: P1 sends m3 to P2; e: P2 receives m2; f: P1 does a local step; g: P1 does a local step. Give the vector timestamp of event e as three numbers separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A client sends a request at 529 ms and gets the reply at 579 ms (client clock). The server receives the request at 496 ms and replies at 504 ms (server clock). What is the total network delay for the round trip, in ms, not counting the server's own time? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A consensus group has 12 servers. What is the largest number of Byzantine (arbitrary) faults it can survive, with no signatures? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A store keeps 5 copies and uses R = 4 and W = 3. How many copies can fail with both reads and writes still possible? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **caches and pipelining**.

<span class="xp">(a)</span> A 32 KiB 2-way set-associative cache has 128-byte blocks. Addresses have 32 bits and 1 KiB = 1024 bytes. How many bits are in the tag field? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The stages of a pipeline take 260, 170, 90, 130, 210 ps, and the registers between stages add 10 ps to each cycle. Without a pipeline an instruction takes the sum of the stage times. What speedup does the pipeline approach for a very long program with no stalls? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A 2-way set-associative cache with 4 sets and LRU replacement has 16-byte blocks and starts empty. The byte addresses 204, 176, 104, 300, 188, 184, 300 are read in that order. Write H for a hit or M for a miss for each access, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **cryptography and network security**.

<span class="xp">(a)</span> Encrypt the message $m = 63$ with the RSA public key $n = 253$, $e = 17$ (no padding). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> In a Diffie-Hellman exchange $p = 23$ and $g = 5$. Alice's secret is 3, and she receives 4 from Bob. What is the shared secret? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An ideal hash function has 40-bit digests. Finding a preimage (an input with one given digest) takes about $2^k$ tries. What is $k$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 50 people each want a separate secret key with every other person, using symmetric encryption only. How many keys are needed in total? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **automata and computability**.

<span class="xp">(a)</span> An NFA has start state A and these moves: A on 0 to A; A on 1 to A or B; B on 0 to B or C; B on 1 to B or C; C on 0 to C; C on 1 to A. The subset construction is applied, starting from {A}. How many states can be reached in the DFA? Count the empty set if it is reached. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A DFA reads a binary number, most significant bit first. Its state is the remainder modulo 9, starting at 0, and on bit $b$ it moves from $r$ to $(2r + b) \bmod 9$. In which state does it finish on input 11010101? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> How many binary strings of length 6 contain at least one 1? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> An NFA has start state A and these moves: A on 0 to C; A on 1 to A or C; B on 0 to B; B on 1 to B; C on 0 to A or B; C on 1 to C. List, in alphabetical order, all the states it could be in after reading 000. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **kernels, protection and virtualisation**.

<span class="xp">(a)</span> A guest uses 2-level page tables and the host uses 5-level nested tables. 2% of memory accesses miss the TLB, and each miss needs a full nested walk with no caching, at 80 ns for each reference. How many ns does translation add to an average access? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A server handles 100000 interrupts per second, and each costs 1 microseconds of overhead. What percentage of one core is lost? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A file has mode 526, and its group is dev. Can ben, who is not the owner and is only in group admin, write it? Only the first matching class (owner, group, others) is checked, and nobody is the superuser. Answer yes or no. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A file's permissions are shown as `r-x-----x` (owner, group, others). What is the mode as three octal digits? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A program creates a file asking for mode 666, and its umask is 007. Every bit set in the umask is cleared from the mode. What mode does the file get, as three octal digits? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company runs one database server and wants the service to survive the loss of a whole data centre. Discuss how to replicate the data and what trade-offs it faces. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
