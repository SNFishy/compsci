---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y3-01"
marks: 80
type: "paper"
markscheme: "Y3-01 Mark Scheme"
chapters: [39, 40, 41, 43, 44, 45, 46]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y3-01"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y3-01 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y3-01 · University computer science, third year
> **University Year 3 examination · Paper 1**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y3-01 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y3-01 Paper.md", "code": "Y3-01", "mins": 120, "qs": [[1, 9], [2, 9], [3, 10], [4, 11], [5, 11], [6, 11], [7, 13], [8, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y3-01", "paper": "06 Exam Prep/Practice Papers/Y3-01 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y3-01", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y3-01 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y3-01 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y3-01 Mark Scheme.md", "code": "Y3-01", "marks": 80})
```

<span class="xq">1</span> This question is about **network flow and matching**.

<span class="xp">(a)</span> A flow network has these edges and capacities: s to a: 8, s to b: 3, a to t: 12, b to t: 4. It has exactly one minimum cut (S, T). List the vertices in S, the side containing s, in alphabetical order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Edmonds-Karp is run on this network, searching neighbours in alphabetical order: s to a: 14, s to b: 6, s to c: 14, a to b: 7, a to d: 8, a to t: 4, b to c: 8, b to d: 4, c to d: 5, c to t: 10, d to t: 6. List the amount added by each augmenting path, in order. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A flow network has these edges and capacities: s to a: 9, s to b: 7, a to c: 7, a to d: 8, b to c: 2, b to d: 6, c to t: 3, d to a: 6, d to t: 5. What is the capacity of the cut with S = {a, b, c, s} and T = {d, t}? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **automata and computability**.

<span class="xp">(a)</span> A DFA has start state 0 and these moves: from 0: on 0 to 0, on 1 to 2; from 1: on 0 to 1, on 1 to 1; from 2: on 0 to 1, on 1 to 0. List the states it visits on input 000101, including the start state. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An NFA has start state A and these moves: A on 0 to C; A on 1 to B; B on 0 to B or C; B on 1 to C; C on 0 to C; C on 1 to B. List, in alphabetical order, all the states it could be in after reading 001. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An NFA has start state A and these moves: A on 0 to C; A on 1 to B or C; B on 0 to B; B on 1 to A; C on 0 to C; C on 1 to A or B. List, in alphabetical order, all the states it could be in after reading 001. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **distributed systems**.

<span class="xp">(a)</span> Three servers each work with probability 0.8, independently. A majority is needed. What is the availability as a percentage? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Three processes keep vector clocks (P1, P2, P3), all starting at 0, 0, 0. A process adds 1 to its own entry for every event. A receive first takes the larger value in each position. Events in order: a: P1 sends m1 to P2; b: P1 does a local step; c: P1 sends m2 to P3; d: P2 receives m1; e: P1 sends m3 to P2; f: P3 receives m2. Give the vector timestamp of event f as three numbers separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A store keeps 7 copies and uses R = 4 and W = 6. At least how many copies do any read quorum and any write quorum have in common? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A consensus group has 18 servers. What is the largest number of Byzantine (arbitrary) faults it can survive, with no signatures? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **cryptography and network security**.

<span class="xp">(a)</span> An attacker tests $10^{8}$ keys per second. How many seconds, on average, does it take to find a 44-bit key by brute force? (On average, half of the keys are tried.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An RSA key uses the primes 13 and 19, and the public exponent $e = 5$. Find the private exponent $d$, the smallest positive number with $ed \equiv 1 \pmod{\varphi(n)}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In a Diffie-Hellman exchange $p = 29$ and $g = 10$. Alice's secret is 16. What public value does she send? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 107 people each want a separate secret key with every other person, using symmetric encryption only. How many keys are needed in total? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> The ciphertext `11010100` was made with the one-time pad key `10110010`. What was the message? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **kernels, protection and virtualisation**.

<span class="xp">(a)</span> A file has mode 066, and its group is dev. Can cy, who is not the owner and is only in group admin, execute it? Only the first matching class (owner, group, others) is checked, and nobody is the superuser. Answer yes or no. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A program creates a file asking for mode 666, and its umask is 037. Every bit set in the umask is cleared from the mode. What mode does the file get, as three octal digits? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A file has the octal mode 450. Write the mode as nine binary digits (owner, group, others). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A server handles 20000 interrupts per second, and each costs 1.5 microseconds of overhead. What percentage of one core is lost? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A guest uses 2-level page tables and the host uses 3-level nested page tables. With no caching of any kind, how many memory references does one address translation need? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **multicore and parallel performance**.

<span class="xp">(a)</span> 20% of a program's running time is serial. What is the limit on its speedup for a fixed problem size, however many cores are used? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A function takes 20% of a program's running time. It is rewritten to run 10 times as fast and nothing else changes. What is the speedup of the whole program? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 3 cores follow the MESI protocol. One block starts Invalid in every cache. These accesses to it happen in order: core 1 writes, core 0 writes, core 1 reads, core 0 reads, core 0 reads. A block changed by one core and read by another becomes Shared in both. Give the final state in each core, in the order core 0, core 1, core 2, as letters separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A job takes 240 s on one core and 40 s on 100 cores. What is its efficiency as a percentage? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> An array of 16-byte integers starts at the beginning of a 128-byte cache block. Thread 1 keeps writing element 1 and thread 2 keeps writing element 33. Do they suffer from false sharing? Answer yes or no. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **P, NP and NP-completeness**.

<span class="xp">(a)</span> How many of the 8 assignments to $x_1, x_2, x_3$ satisfy $(\lnot x_1 \lor \lnot x_2) \land (\lnot x_1 \lor x_3) \land (x_1 \lor \lnot x_2) \land (\lnot x_2 \lor x_3)$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A program tests all assignments for a formula with 45 variables, checking one million per second. How many seconds does the full search take? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> To reduce independent set to clique, a graph with 50 vertices and 639 edges is replaced by its complement (no self-loops). How many edges does the complement have? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> The formula $(x_2 \lor \lnot x_3 \lor x_5) \land (\lnot x_1 \lor \lnot x_2 \lor \lnot x_4) \land (x_1 \lor x_2 \lor x_4)$ is reduced to independent set: one triangle for each clause, plus an edge between every pair of opposite literals. How many edges does the graph have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> The 2-approximation for vertex cover takes edges in this order: (2,7), (2,6), (3,8), (5,6), (6,7), (1,2), (4,7). Whenever neither end of an edge is in the cover, it adds both. List the vertices of the cover in increasing order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain how TLS protects a customer who logs in to a bank over public Wi-Fi, and discuss what it does not protect against. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
