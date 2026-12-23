---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y3-03"
marks: 80
type: "paper"
markscheme: "Y3-03 Mark Scheme"
chapters: [39, 40, 41, 42, 43, 44, 45, 46]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y3-03"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y3-03 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y3-03 · University computer science, third year
> **University Year 3 examination · Paper 3**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y3-03 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y3-03 Paper.md", "code": "Y3-03", "mins": 120, "qs": [[1, 5], [2, 8], [3, 9], [4, 9], [5, 9], [6, 10], [7, 11], [8, 13], [9, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y3-03", "paper": "06 Exam Prep/Practice Papers/Y3-03 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y3-03", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y3-03 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y3-03 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y3-03 Mark Scheme.md", "code": "Y3-03", "marks": 80})
```

<span class="xq">1</span> This question is about **kernels, protection and virtualisation**.

<span class="xp">(a)</span> A program creates a file asking for mode 666, and its umask is 037. Every bit set in the umask is cleared from the mode. What mode does the file get, as three octal digits? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A guest uses 3-level page tables and the host uses 4-level nested tables. 2% of memory accesses miss the TLB, and each miss needs a full nested walk with no caching, at 50 ns for each reference. How many ns does translation add to an average access? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **distributed systems**.

<span class="xp">(a)</span> Each replica works with probability 0.8, independently of the others. A service has 2 replicas and needs only one of them. What is its availability as a percentage? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A store keeps 7 copies of each item, and every write goes to 4 of them. What is the smallest read quorum R that is sure to include the latest completed write? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A consensus group has 11 servers. What is the largest number of Byzantine (arbitrary) faults it can survive, with no signatures? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A client sends a request at 523 ms and gets the reply at 587 ms (client clock). The server receives the request at 518 ms and replies at 522 ms (server clock). What is the total network delay for the round trip, in ms, not counting the server's own time? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **caches and pipelining**.

<span class="xp">(a)</span> A 2-way set-associative cache with 2 sets and LRU replacement has 8-byte blocks and starts empty. The byte addresses 88, 32, 88, 92, 48, 92, 92, 52 are read in that order. Write H for a hit or M for a miss for each access, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A 1-bit predictor always predicts the last outcome. Its first prediction is taken. The outcomes of one branch are N, N, N, T, N, N, T, N (T = taken, N = not taken). How many predictions are wrong? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> 25% of instructions are branches, 2% of branches are predicted wrongly, and each wrong prediction costs 5 cycles. The CPI would otherwise be 1. What is the CPI? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **P, NP and NP-completeness**.

<span class="xp">(a)</span> Take the formula $(\lnot x_2 \lor x_3 \lor x_4) \land (x_2 \lor \lnot x_3 \lor x_4) \land (\lnot x_1 \lor x_2 \lor \lnot x_3) \land (\lnot x_1 \lor \lnot x_2 \lor \lnot x_4)$ and the assignment $x_1 = 1$, $x_2 = 1$, $x_3 = 1$, $x_4 = 1$ (1 is true). How many of the clauses are satisfied? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The formula $(x_1 \lor \lnot x_3 \lor x_5) \land (\lnot x_1 \lor x_3 \lor x_4) \land (\lnot x_1 \lor \lnot x_4 \lor x_5) \land (\lnot x_1 \lor x_2 \lor \lnot x_5)$ is reduced to independent set: one triangle for each clause, plus an edge between every pair of opposite literals. How many edges does the graph have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A program tests all assignments for a formula with 50 variables, checking one million per second. How many seconds does the full search take? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A graph has 50 vertices, and its smallest vertex cover has 21 vertices. How many vertices are in its largest independent set? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **multicore and parallel performance**.

<span class="xp">(a)</span> An array of 8-byte integers starts at the beginning of a 128-byte cache block. Thread 1 keeps writing element 19 and thread 2 keeps writing element 25. Do they suffer from false sharing? Answer yes or no. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A function takes 75% of a program's running time. It is rewritten to run 10 times as fast and nothing else changes. What is the speedup of the whole program? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A computation has work 6000 and span 50 (in steps). What is its parallelism, the largest speedup possible with any number of cores? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 3 cores follow the MESI protocol. One block starts Invalid in every cache. These accesses to it happen in order: core 1 reads, core 1 reads, core 1 writes, core 2 reads. A block changed by one core and read by another becomes Shared in both. Give the final state in each core, in the order core 0, core 1, core 2, as letters separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **cryptography and network security**.

<span class="xp">(a)</span> The ciphertext `01000111` was made with the one-time pad key `00010101`. What was the message? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An RSA key uses the primes 17 and 19, and the public exponent $e = 17$. Find the private exponent $d$, the smallest positive number with $ed \equiv 1 \pmod{\varphi(n)}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An ideal hash function has 512-bit digests. Finding a preimage (an input with one given digest) takes about $2^k$ tries. What is $k$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> In a Diffie-Hellman exchange $p = 11$ and $g = 6$. Alice's secret is 7, and she receives 9 from Bob. What is the shared secret? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **network flow and matching**.

<span class="xp">(a)</span> A flow network has these edges and capacities: s to a: 13, s to b: 4, a to b: 4, a to t: 11, b to t: 5. It has exactly one minimum cut (S, T). List the vertices in S, the side containing s, in alphabetical order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A flow network has these edges and capacities: s to a: 13, s to b: 5, a to b: 7, a to t: 6, b to t: 5. Find the value of the maximum flow from s to t. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Edmonds-Karp is run on this network, searching neighbours in alphabetical order: s to a: 11, s to b: 10, a to b: 2, a to c: 5, b to c: 3, b to t: 8, c to t: 9. List the amount added by each augmenting path, in order. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">8</span> This question is about **automata and computability**.

<span class="xp">(a)</span> An NFA has start state A and these moves: A on 0 to A or B; A on 1 to C; B on 0 to nowhere; B on 1 to A; C on 0 to nowhere; C on 1 to A or B. List, in alphabetical order, all the states it could be in after reading 001. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> How many binary strings of length 3 contain at least one 1? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A DFA has start state 0 and these moves: from 0: on 0 to 0, on 1 to 1; from 1: on 0 to 2, on 1 to 2; from 2: on 0 to 0, on 1 to 3; from 3: on 0 to 0, on 1 to 2. List the states it visits on input 001100, including the start state. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A DFA reads a binary number, most significant bit first. Its state is the remainder modulo 6, starting at 0, and on bit $b$ it moves from $r$ to $(2r + b) \bmod 6$. In which state does it finish on input 11001110? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> An NFA has start state A and these moves: A on 0 to C; A on 1 to nowhere; B on 0 to B; B on 1 to C; C on 0 to B or C; C on 1 to B. List, in alphabetical order, all the states it could be in after reading 000. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company advertises a tool that reads any program and always reports correctly whether it contains an infinite loop. Explain why the claim cannot be true, and what a useful tool can do. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
