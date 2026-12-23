---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y3-07"
marks: 80
type: "paper"
markscheme: "Y3-07 Mark Scheme"
chapters: [39, 40, 41, 42, 43, 44, 45, 46]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y3-07"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y3-07 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y3-07 · University computer science, third year
> **University Year 3 examination · Paper 7**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y3-07 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y3-07 Paper.md", "code": "Y3-07", "mins": 120, "qs": [[1, 4], [2, 7], [3, 9], [4, 9], [5, 11], [6, 11], [7, 11], [8, 12], [9, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y3-07", "paper": "06 Exam Prep/Practice Papers/Y3-07 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y3-07", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y3-07 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y3-07 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y3-07 Mark Scheme.md", "code": "Y3-07", "marks": 80})
```

<span class="xq">1</span> This question is about **distributed systems**.

<span class="xp">(a)</span> All Lamport clocks start at 0. Every event (local, send or receive) adds 1, and a receive first takes the larger of the two values. Events in order: a: P1 sends m1 to P2; b: P1 sends m2 to P2; c: P2 receives m1; d: P1 does a local step; e: P1 does a local step; f: P1 does a local step; g: P2 receives m2. List the Lamport timestamps of the events in the order given. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **caches and pipelining**.

<span class="xp">(a)</span> A cache has 8 sets and 16-byte blocks. For the byte address 3376 (decimal), what is the block offset, in decimal? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 10% of instructions are branches, 8% of branches are predicted wrongly, and each wrong prediction costs 15 cycles. The CPI would otherwise be 1. What is the CPI? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A 2-bit counter (0 to 3) predicts taken when it is 2 or 3. It rises by 1 after a taken branch and falls by 1 after one that is not taken, staying between 0 and 3. It starts at 2. The outcomes of one branch are N, T, N, N, T, N, N, T (T = taken, N = not taken). How many predictions are wrong? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **automata and computability**.

<span class="xp">(a)</span> How many binary strings of length 6 do not contain 11? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An NFA has start state A and these moves: A on 0 to C; A on 1 to C; B on 0 to B or C; B on 1 to A or C; C on 0 to nowhere; C on 1 to nowhere. The subset construction is applied, starting from {A}. How many states can be reached in the DFA? Count the empty set if it is reached. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A DFA has start state 0 and these moves: from 0: on 0 to 3, on 1 to 3; from 1: on 0 to 3, on 1 to 2; from 2: on 0 to 2, on 1 to 1; from 3: on 0 to 2, on 1 to 3. List the states it visits on input 110110, including the start state. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **cryptography and network security**.

<span class="xp">(a)</span> 92 people already share a separate symmetric key for every pair. 2 more people join. How many new keys are needed so that every pair still has its own key? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> In a Diffie-Hellman exchange $p = 23$ and $g = 11$. Alice's secret is 10, and she receives 18 from Bob. What is the shared secret? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An RSA key has $n = 91$ and private exponent $d = 29$ (no padding). Decrypt the ciphertext $c = 15$. You may use a calculator or Python's `pow`. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **network flow and matching**.

<span class="xp">(a)</span> A flow network has these edges and capacities: s to a: 4, s to b: 12, a to b: 6, a to c: 7, b to c: 6, b to t: 10, c to t: 9. Find the value of the maximum flow from s to t. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A flow network has these edges and capacities: s to a: 9, s to b: 10, a to b: 7, a to t: 13, b to t: 4. It has exactly one minimum cut (S, T). List the vertices in S, the side containing s, in alphabetical order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A flow network has these edges and capacities: s to a: 11, s to b: 3, a to t: 9, b to a: 4, b to t: 5. What is the capacity of the cut with S = {a, s} and T = {b, t}? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A flow network has these edges and capacities: s to a: 5, s to b: 11, s to c: 12, b to a: 5, b to t: 5, c to t: 7. What is the capacity of the cut with S = {a, s} and T = {b, c, t}? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **kernels, protection and virtualisation**.

<span class="xp">(a)</span> A program creates a directory asking for mode 777, and its umask is 027. Every bit set in the umask is cleared from the mode. What mode does the directory get, as three octal digits? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A guest uses 4-level page tables and the host uses 2-level nested page tables. With no caching of any kind, how many memory references does one address translation need? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A file has mode 176, and its group is sales. Can cy, who is not the owner and is only in group dev, read it? Only the first matching class (owner, group, others) is checked, and nobody is the superuser. Answer yes or no. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A server handles 20000 system calls per second, and each costs 0.5 microseconds of overhead. What percentage of one core is lost? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A file has the octal mode 610. Write the mode as nine binary digits (owner, group, others). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **multicore and parallel performance**.

<span class="xp">(a)</span> On 20 cores, a program spends 2% of its time in serial code and the rest with all the cores busy. What scaled speedup does Gustafson's law give? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 3 cores follow the MESI protocol. One block starts Invalid in every cache. These accesses to it happen in order: core 1 reads, core 1 writes, core 0 reads, core 1 writes, core 1 reads. A block changed by one core and read by another becomes Shared in both. Give the final state in each core, in the order core 0, core 1, core 2, as letters separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 96% of a program's running time can be divided perfectly among cores, and the rest is serial. What speedup does Amdahl's law give for 2 cores? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> An array of 48 counters, 4 bytes each, starts at the beginning of a 64-byte cache block. Each thread updates its own counter. How many different cache blocks hold the counters? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A computation has work 5000 and span 40 (in steps). What upper bound does Brent's theorem give for its time on 8 cores with a greedy scheduler? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **P, NP and NP-completeness**.

<span class="xp">(a)</span> To reduce independent set to clique, a graph with 10 vertices and 20 edges is replaced by its complement (no self-loops). How many edges does the complement have? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The 2-approximation for vertex cover takes edges in this order: (1,4), (1,5), (3,7), (5,6), (5,8), (1,2), (4,5). Whenever neither end of an edge is in the cover, it adds both. List the vertices of the cover in increasing order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The formula $(x_1 \lor x_2 \lor x_3) \land (x_1 \lor \lnot x_2 \lor \lnot x_3) \land (\lnot x_1 \lor x_2 \lor \lnot x_3)$ is reduced to independent set: one triangle for each clause, plus an edge between every pair of opposite literals. How many edges does the graph have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Take the formula $(x_1 \lor \lnot x_2 \lor \lnot x_3) \land (x_2 \lor x_3 \lor x_4) \land (x_1 \lor \lnot x_2 \lor x_4) \land (x_1 \lor \lnot x_3 \lor \lnot x_4) \land (\lnot x_1 \lor x_2 \lor \lnot x_4) \land (x_1 \lor \lnot x_2 \lor \lnot x_4)$ and the assignment $x_1 = 1$, $x_2 = 0$, $x_3 = 1$, $x_4 = 1$ (1 is true). How many of the clauses are satisfied? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A program tests all assignments for a formula with 20 variables, checking one million per second. How many seconds does the full search take? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company wants to let customers upload and run their own code on its servers. Discuss whether it should use processes, containers or virtual machines. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
