---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y3-06"
marks: 80
type: "paper"
markscheme: "Y3-06 Mark Scheme"
chapters: [39, 40, 41, 42, 43, 44, 45, 46]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y3-06"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y3-06 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y3-06 · University computer science, third year
> **University Year 3 examination · Paper 6**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y3-06 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y3-06 Paper.md", "code": "Y3-06", "mins": 120, "qs": [[1, 6], [2, 6], [3, 7], [4, 9], [5, 10], [6, 10], [7, 11], [8, 15], [9, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y3-06", "paper": "06 Exam Prep/Practice Papers/Y3-06 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y3-06", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y3-06 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y3-06 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y3-06 Mark Scheme.md", "code": "Y3-06", "marks": 80})
```

<span class="xq">1</span> This question is about **distributed systems**.

<span class="xp">(a)</span> A store keeps 4 copies and uses R = 1 and W = 4. How many copies can fail with both reads and writes still possible? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A client sends a request at 661 ms and gets the reply at 738 ms (client clock). The server receives the request at 662 ms and replies at 671 ms (server clock). What is the total network delay for the round trip, in ms, not counting the server's own time? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A consensus group has 5 servers. What is the largest number of crash faults it can survive, using majority quorums? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **network flow and matching**.

<span class="xp">(a)</span> A flow network has these edges and capacities: s to a: 7, s to b: 11, a to b: 6, a to t: 12, b to a: 8, b to t: 12. What is the capacity of the cut with S = {a, s} and T = {b, t}? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Edmonds-Karp is run on this network, searching neighbours in alphabetical order: s to a: 3, s to b: 8, s to c: 3, a to b: 4, a to c: 3, b to t: 8, c to t: 12. List the amount added by each augmenting path, in order. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **cryptography and network security**.

<span class="xp">(a)</span> An attacker tests $10^{8}$ keys per second. How many seconds, on average, does it take to find a 56-bit key by brute force? (On average, half of the keys are tried.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Encrypt the message $m = 111$ with the RSA public key $n = 187$, $e = 7$ (no padding). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 54 people each want a separate secret key with every other person, using symmetric encryption only. How many keys are needed in total? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **caches and pipelining**.

<span class="xp">(a)</span> L1 has a hit time of 4 cycles and a miss rate of 10%. L2 has a hit time of 16 cycles, and 50% of the accesses that reach it miss. Memory takes a further 100 cycles. What is the average memory access time in cycles? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> This code runs on the classic five-stage pipeline (IF, ID, EX, MEM, WB). The first register named is the destination.
```text
load r2, 0(r7)
load r3, 0(r2)
sub  r3, r3, r2
```
Results are forwarded, so only an instruction that uses a loaded value straight after the load must wait (1 cycle). How many stall cycles are needed in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A 4 KiB 4-way set-associative cache has 16-byte blocks. Addresses have 40 bits and 1 KiB = 1024 bytes. How many bits are in the index field? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **multicore and parallel performance**.

<span class="xp">(a)</span> An array of 16-byte integers starts at the beginning of a 32-byte cache block. Thread 1 keeps writing element 26 and thread 2 keeps writing element 15. Do they suffer from false sharing? Answer yes or no. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 75% of a program's running time can be divided perfectly among cores, and the rest is serial. What speedup does Amdahl's law give for 12 cores? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 2 cores follow the MESI protocol. One block starts Invalid in every cache. These accesses to it happen in order: core 1 reads, core 0 reads, core 1 writes. A block changed by one core and read by another becomes Shared in both. Give the final state in each core, in the order core 0, core 1, as letters separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A program has a measured speedup of 8.47 on 10 cores. Use Amdahl's law to estimate its serial fraction as a percentage. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **P, NP and NP-completeness**.

<span class="xp">(a)</span> A graph has 13 vertices, and its largest independent set has 3 vertices. How many vertices are in its smallest vertex cover? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The formula $(x_1 \lor x_2 \lor \lnot x_4) \land (\lnot x_2 \lor \lnot x_3 \lor \lnot x_4) \land (x_1 \lor \lnot x_2 \lor \lnot x_4)$ is reduced to independent set: one triangle for each clause, plus an edge between every pair of opposite literals. How many edges does the graph have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> How many of the 8 assignments to $x_1, x_2, x_3$ satisfy $(\lnot x_2 \lor \lnot x_3) \land (x_2 \lor \lnot x_3) \land (x_1 \lor x_3)$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A program tests all assignments for a formula with 50 variables, checking one billion (1000000000) per second. How many seconds does the full search take? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **kernels, protection and virtualisation**.

<span class="xp">(a)</span> A file has mode 044, and its group is staff. Can ben, who is not the owner and is only in group dev, read it? Only the first matching class (owner, group, others) is checked, and nobody is the superuser. Answer yes or no. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A program creates a directory asking for mode 777, and its umask is 077. Every bit set in the umask is cleared from the mode. What mode does the directory get, as three octal digits? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A guest uses 3-level page tables and the host uses 4-level nested page tables. With no caching of any kind, how many memory references does one address translation need? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A server handles 10000 virtual machine exits per second, and each costs 0.2 microseconds of overhead. Batching cuts their number to one tenth. What percentage of one core is then lost? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A file has the octal mode 610. Write the mode as nine binary digits (owner, group, others). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **automata and computability**.

<span class="xp">(a)</span> A DFA reads a binary number, most significant bit first. Its state is the remainder modulo 6, starting at 0. List the states it visits on input 110011, including the start state. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A DFA has start state 0 and these moves: from 0: on 0 to 3, on 1 to 3; from 1: on 0 to 2, on 1 to 2; from 2: on 0 to 0, on 1 to 2; from 3: on 0 to 0, on 1 to 1. List the states it visits on input 100100, including the start state. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An NFA has start state A and these moves: A on 0 to B or C; A on 1 to B; B on 0 to B or C; B on 1 to A or B; C on 0 to A; C on 1 to nowhere. List, in alphabetical order, all the states it could be in after reading 0011. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> How many binary strings of length 3 start and end with the same symbol? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> An NFA has start state A and these moves: A on 0 to B or C; A on 1 to A; B on 0 to C; B on 1 to B or C; C on 0 to A or B; C on 1 to B or C. The subset construction is applied, starting from {A}. How many states can be reached in the DFA? Count the empty set if it is reached. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A team runs its program on a 32-core server and sees a speedup of only 5. Explain what might be limiting it, and how they could find out. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
