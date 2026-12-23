---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y3-08"
marks: 80
type: "paper"
markscheme: "Y3-08 Mark Scheme"
chapters: [39, 40, 41, 42, 43, 44, 45, 46]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y3-08"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y3-08 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y3-08 · University computer science, third year
> **University Year 3 examination · Paper 8**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y3-08 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y3-08 Paper.md", "code": "Y3-08", "mins": 120, "qs": [[1, 4], [2, 6], [3, 9], [4, 9], [5, 9], [6, 12], [7, 12], [8, 13], [9, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y3-08", "paper": "06 Exam Prep/Practice Papers/Y3-08 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y3-08", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y3-08 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y3-08 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y3-08 Mark Scheme.md", "code": "Y3-08", "marks": 80})
```

<span class="xq">1</span> This question is about **multicore and parallel performance**.

<span class="xp">(a)</span> A job takes 60 s on one core and 40 s on 8 cores. What is its efficiency as a percentage? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 98% of a program's running time can be divided perfectly among cores, and the rest is serial. What speedup does Amdahl's law give for 16 cores? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **cryptography and network security**.

<span class="xp">(a)</span> An RSA key uses the primes 5 and 23, and the public exponent $e = 17$. Find the private exponent $d$, the smallest positive number with $ed \equiv 1 \pmod{\varphi(n)}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 35 people already share a separate symmetric key for every pair. 3 more people join. How many new keys are needed so that every pair still has its own key? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **kernels, protection and virtualisation**.

<span class="xp">(a)</span> A guest uses 4-level page tables and the host uses 3-level nested tables. 2% of memory accesses miss the TLB, and each miss needs a full nested walk with no caching, at 80 ns for each reference. How many ns does translation add to an average access? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A file has mode 100, and its group is sales. Can ben, who is not the owner but is in group sales, execute it? Only the first matching class (owner, group, others) is checked, and nobody is the superuser. Answer yes or no. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A file's permissions are shown as `r-xr-x---` (owner, group, others). What is the mode as three octal digits? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A program creates a directory asking for mode 777, and its umask is 017. Every bit set in the umask is cleared from the mode. What mode does the directory get, as three octal digits? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **P, NP and NP-completeness**.

<span class="xp">(a)</span> How many of the 8 assignments to $x_1, x_2, x_3$ satisfy $(x_2 \lor \lnot x_3) \land (\lnot x_1 \lor \lnot x_2) \land (x_1 \lor x_2)$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A graph has 12 vertices, and its smallest vertex cover has 3 vertices. How many vertices are in its largest independent set? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Take the formula $(x_1 \lor \lnot x_3 \lor \lnot x_4) \land (x_1 \lor x_3 \lor x_4) \land (x_1 \lor x_2 \lor \lnot x_3) \land (\lnot x_1 \lor x_2 \lor \lnot x_4)$ and the assignment $x_1 = 0$, $x_2 = 0$, $x_3 = 1$, $x_4 = 1$ (1 is true). How many of the clauses are satisfied? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A program tests all assignments for a formula with 30 variables, checking ten million per second. How many seconds does the full search take? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **distributed systems**.

<span class="xp">(a)</span> All Lamport clocks start at 0. Every event (local, send or receive) adds 1, and a receive first takes the larger of the two values. Events in order: a: P2 sends m1 to P3; b: P3 receives m1; c: P3 sends m2 to P1; d: P1 receives m2; e: P3 does a local step; f: P1 sends m3 to P2. List the Lamport timestamps of the events in the order given. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A store keeps 7 copies and uses R = 7 and W = 1. At least how many copies do any read quorum and any write quorum have in common? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A Raft group has 7 servers. The leader's log ends at entry 8. The highest entry known to match on each follower is 5, 7, 7, 8, 8, 4. All these entries are from the leader's current term. What is the highest entry that is committed? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **automata and computability**.

<span class="xp">(a)</span> An NFA has start state A and these moves: A on 0 to A; A on 1 to A or C; B on 0 to A; B on 1 to B; C on 0 to A or C; C on 1 to B. The subset construction is applied, starting from {A}. How many states can be reached in the DFA? Count the empty set if it is reached. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An NFA has start state A and these moves: A on 0 to B; A on 1 to A or B; B on 0 to C; B on 1 to nowhere; C on 0 to C; C on 1 to A or B. List, in alphabetical order, all the states it could be in after reading 000. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A DFA has start state 0 and these moves: from 0: on 0 to 3, on 1 to 2; from 1: on 0 to 1, on 1 to 2; from 2: on 0 to 1, on 1 to 2; from 3: on 0 to 3, on 1 to 2. List the states it visits on input 1101100, including the start state. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> How many binary strings of length 6 have an even number of 1s (zero is even)? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **network flow and matching**.

<span class="xp">(a)</span> A flow network has these edges and capacities: s to a: 9, s to b: 11, a to b: 8, a to t: 7, b to t: 6. Find the value of the maximum flow from s to t. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Each worker can do these jobs: Ana: 1; Ben: 2, 3, 5; Cy: 1; Dee: 1; Eli: 2, 3, 5. Each worker takes at most one job and each job at most one worker. What is the size of the largest matching? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A flow network has these edges and capacities: s to a: 10, s to b: 10, s to d: 13, a to b: 6, a to c: 2, a to d: 2, a to t: 9, c to a: 6, c to d: 8, c to t: 10, d to t: 11. What is the capacity of the cut with S = {a, d, s} and T = {b, c, t}? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A flow network has these edges and capacities: s to a: 6, s to b: 4, a to t: 14, b to t: 6. It has exactly one minimum cut (S, T). List the vertices in S, the side containing s, in alphabetical order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **caches and pipelining**.

<span class="xp">(a)</span> A 32 KiB 4-way set-associative cache has 16-byte blocks. Addresses have 48 bits and 1 KiB = 1024 bytes. How many bits are in the index field? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A direct-mapped cache with 2 lines has 32-byte blocks and starts empty. The byte addresses 144, 152, 188, 316, 156, 140, 48 are read in that order. Write H for a hit or M for a miss for each access, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> L1 has a hit time of 1 cycles and a miss rate of 3%. L2 has a hit time of 12 cycles, and 40% of the accesses that reach it miss. Memory takes a further 150 cycles. What is the average memory access time in cycles? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> This code runs on the classic five-stage pipeline (IF, ID, EX, MEM, WB). The first register named is the destination.
```text
sub  r4, r5, r2
sub  r4, r4, r4
sub  r2, r7, r1
```
There is no forwarding. Registers are written in the first half of a cycle and read in the second half, so an instruction directly after the one it depends on waits 2 cycles, and one with a single instruction in between waits 1 cycle. How many stall cycles are needed in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company wants to let customers upload and run their own code on its servers. Discuss whether it should use processes, containers or virtual machines. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
