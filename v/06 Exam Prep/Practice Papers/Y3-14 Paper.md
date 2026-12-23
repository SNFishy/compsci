---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y3-14"
marks: 80
type: "paper"
markscheme: "Y3-14 Mark Scheme"
chapters: [39, 40, 42, 43, 44, 45, 46]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y3-14"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y3-14 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y3-14 · University computer science, third year
> **University Year 3 examination · Paper 14**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y3-14 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y3-14 Paper.md", "code": "Y3-14", "mins": 120, "qs": [[1, 8], [2, 8], [3, 9], [4, 12], [5, 12], [6, 12], [7, 13], [8, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y3-14", "paper": "06 Exam Prep/Practice Papers/Y3-14 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y3-14", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y3-14 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y3-14 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y3-14 Mark Scheme.md", "code": "Y3-14", "marks": 80})
```

<span class="xq">1</span> This question is about **multicore and parallel performance**.

<span class="xp">(a)</span> 3 cores follow the MESI protocol. One block starts Invalid in every cache. These accesses to it happen in order: core 1 reads, core 2 reads, core 1 reads, core 0 reads. A block changed by one core and read by another becomes Shared in both. Give the final state in each core, in the order core 0, core 1, core 2, as letters separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A program has a measured speedup of 13.56 on 40 cores. Use Amdahl's law to estimate its serial fraction as a percentage. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A computation has work 6000 and span 25 (in steps). What upper bound does Brent's theorem give for its time on 10 cores with a greedy scheduler? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **caches and pipelining**.

<span class="xp">(a)</span> A cache has 8 sets and 8-byte blocks. For the byte address 2959 (decimal), what is the set index, in decimal? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A 6-stage pipeline runs 100 instructions with 40 stall cycles in total. How many cycles does it take from the first fetch to the end of the last instruction? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A direct-mapped cache with 4 lines has 8-byte blocks and starts empty. The byte addresses 24, 60, 56, 24, 144, 24, 84 are read in that order. Write H for a hit or M for a miss for each access, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **kernels, protection and virtualisation**.

<span class="xp">(a)</span> A file has mode 672, and its group is sales. Can cy, who is not the owner but is in group sales, execute it? Only the first matching class (owner, group, others) is checked, and nobody is the superuser. Answer yes or no. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A server handles 200000 system calls per second, and each costs 0.5 microseconds of overhead. What percentage of one core is lost? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A program creates a directory asking for mode 777, and its umask is 072. Every bit set in the umask is cleared from the mode. What mode does the directory get, as three octal digits? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A guest uses 3-level page tables and the host uses 2-level nested page tables. With no caching of any kind, how many memory references does one address translation need? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **P, NP and NP-completeness**.

<span class="xp">(a)</span> To reduce independent set to clique, a graph with 36 vertices and 281 edges is replaced by its complement (no self-loops). How many edges does the complement have? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The formula $(\lnot x_1 \lor \lnot x_2 \lor \lnot x_4) \land (\lnot x_2 \lor \lnot x_3 \lor \lnot x_5) \land (x_1 \lor x_2 \lor x_5) \land (\lnot x_1 \lor \lnot x_3 \lor x_5)$ is reduced to independent set: one triangle for each clause, plus an edge between every pair of opposite literals. How many edges does the graph have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A program tests all subsets for a set of 50 items for subset sum, checking one billion (1000000000) per second. How many seconds does the full search take? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> The 2-approximation for vertex cover takes edges in this order: (5,6), (1,6), (2,3), (4,6), (2,4), (2,6), (3,6). Whenever neither end of an edge is in the cover, it adds both. List the vertices of the cover in increasing order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> Take the formula $(x_2 \lor x_3 \lor x_4) \land (\lnot x_1 \lor \lnot x_2 \lor x_3) \land (x_1 \lor x_2 \lor \lnot x_4) \land (x_1 \lor x_2 \lor x_3) \land (x_1 \lor \lnot x_3 \lor \lnot x_4) \land (\lnot x_1 \lor \lnot x_2 \lor x_4)$ and the assignment $x_1 = 1$, $x_2 = 0$, $x_3 = 0$, $x_4 = 1$ (1 is true). How many of the clauses are satisfied? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **distributed systems**.

<span class="xp">(a)</span> A client sends a request at 730 ms and gets the reply at 772 ms (client clock). The server receives the request at 779 ms and replies at 785 ms (server clock). Assuming equal delays each way, by how many ms is the server's clock ahead of the client's? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A store keeps 7 copies and uses R = 4 and W = 6. How many copies can fail with both reads and writes still possible? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> All Lamport clocks start at 0. Every event (local, send or receive) adds 1, and a receive first takes the larger of the two values. Events in order: a: P1 sends m1 to P2; b: P2 receives m1; c: P2 sends m2 to P3; d: P1 sends m3 to P2; e: P2 receives m3. List the Lamport timestamps of the events in the order given. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Three servers each work with probability 0.98, independently. A majority is needed. What is the availability as a percentage? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **network flow and matching**.

<span class="xp">(a)</span> A flow network has these edges and capacities: s to a: 13, s to b: 10, a to t: 9, b to t: 11. It has exactly one minimum cut (S, T). List the vertices in S, the side containing s, in alphabetical order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A flow network has these edges and capacities: s to a: 6, s to b: 3, s to c: 4, a to c: 8, a to t: 9, b to c: 9, b to t: 3, c to t: 8. Find the value of the maximum flow from s to t. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Some edges of a network are given as flow/capacity: s to e: 2/12; b to e: 11/14; b to t: 9/19. By how much can the flow be increased along the residual path s, e, b, t? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A flow network has these edges and capacities: s to a: 14, s to b: 6, a to b: 5, a to c: 9, b to a: 2, b to c: 4, b to t: 4, c to t: 11. What is the capacity of the cut with S = {a, c, s} and T = {b, t}? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **cryptography and network security**.

<span class="xp">(a)</span> Encrypt the message `01000100` with the one-time pad key `01011010`. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> In a Diffie-Hellman exchange $p = 17$ and $g = 6$. Alice's secret is 12, and she receives 4 from Bob. What is the shared secret? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An ideal hash function has 384-bit digests. Finding a collision (any two inputs with the same digest) takes about $2^k$ tries. What is $k$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> An RSA key has $n = 299$ and private exponent $d = 151$ (no padding). Decrypt the ciphertext $c = 119$. You may use a calculator or Python's `pow`. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> 96 people already share a separate symmetric key for every pair. 10 more people join. How many new keys are needed so that every pair still has its own key? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company wants to let customers upload and run their own code on its servers. Discuss whether it should use processes, containers or virtual machines. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
