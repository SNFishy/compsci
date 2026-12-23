---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y3-05"
marks: 80
type: "paper"
markscheme: "Y3-05 Mark Scheme"
chapters: [39, 40, 41, 42, 43, 44, 45, 46]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y3-05"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y3-05 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y3-05 · University computer science, third year
> **University Year 3 examination · Paper 5**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y3-05 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y3-05 Paper.md", "code": "Y3-05", "mins": 120, "qs": [[1, 4], [2, 6], [3, 7], [4, 7], [5, 8], [6, 9], [7, 9], [8, 11], [9, 13], [10, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y3-05", "paper": "06 Exam Prep/Practice Papers/Y3-05 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y3-05", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y3-05 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y3-05 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y3-05 Mark Scheme.md", "code": "Y3-05", "marks": 80})
```

<span class="xq">1</span> This question is about **automata and computability**.

<span class="xp">(a)</span> An NFA has start state A and these moves: A on 0 to nowhere; A on 1 to B; B on 0 to A or B; B on 1 to A; C on 0 to nowhere; C on 1 to A or C. The subset construction is applied, starting from {A}. How many states can be reached in the DFA? Count the empty set if it is reached. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **network flow and matching**.

<span class="xp">(a)</span> Some edges of a network are given as flow/capacity: s to c: 2/10; a to c: 2/9; a to t: 1/6. By how much can the flow be increased along the residual path s, c, a, t? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A flow network has these edges and capacities: s to a: 4, s to b: 11, a to b: 4, a to t: 14, b to c: 7, b to t: 12, c to t: 4. It has exactly one minimum cut (S, T). List the vertices in S, the side containing s, in alphabetical order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **automata and computability**.

<span class="xp">(a)</span> A DFA has start state 0 and these moves: from 0: on 0 to 2, on 1 to 3; from 1: on 0 to 3, on 1 to 0; from 2: on 0 to 3, on 1 to 2; from 3: on 0 to 2, on 1 to 2. List the states it visits on input 110100, including the start state. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An NFA has start state A and these moves: A on 0 to C; A on 1 to C; B on 0 to A; B on 1 to A or B; C on 0 to nowhere; C on 1 to nowhere. The subset construction is applied, starting from {A}. How many states can be reached in the DFA? Count the empty set if it is reached. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **P, NP and NP-completeness**.

<span class="xp">(a)</span> The formula $(x_2 \lor \lnot x_3 \lor \lnot x_4) \land (\lnot x_1 \lor \lnot x_3 \lor x_4) \land (\lnot x_2 \lor x_3 \lor x_4) \land (\lnot x_1 \lor x_3 \lor \lnot x_4)$ is reduced to independent set: one triangle for each clause, plus an edge between every pair of opposite literals. How many edges does the graph have? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A program tests all assignments for a formula with 36 variables, checking one billion (1000000000) per second. How many seconds does the full search take? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A graph has 40 vertices, and its smallest vertex cover has 11 vertices. How many vertices are in its largest independent set? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **caches and pipelining**.

<span class="xp">(a)</span> L1 has a hit time of 4 cycles and a miss rate of 5%. L2 has a hit time of 12 cycles, and 40% of the accesses that reach it miss. Memory takes a further 250 cycles. What is the average memory access time in cycles? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A cache has 16 sets and 16-byte blocks. For the byte address 2253 (decimal), what is the block offset, in decimal? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A 64 KiB direct-mapped cache has 128-byte blocks. Addresses have 40 bits and 1 KiB = 1024 bytes. How many bits are in the index field? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **distributed systems**.

<span class="xp">(a)</span> A client sends a request at 404 ms and gets the reply at 438 ms (client clock). The server receives the request at 382 ms and replies at 386 ms (server clock). What is the total network delay for the round trip, in ms, not counting the server's own time? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A Raft group has 7 servers. The leader's log ends at entry 28. The highest entry known to match on each follower is 24, 23, 27, 26, 25, 27. All these entries are from the leader's current term. What is the highest entry that is committed? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A store keeps 5 copies and uses R = 3 and W = 5. At least how many copies do any read quorum and any write quorum have in common? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> How many servers does a consensus group need, at the least, to survive 4 crash faults, using majority quorums? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">7</span> This question is about **kernels, protection and virtualisation**.

<span class="xp">(a)</span> A file's permissions are shown as `r-xrw----` (owner, group, others). What is the mode as three octal digits? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A program creates a directory asking for mode 777, and its umask is 007. Every bit set in the umask is cleared from the mode. What mode does the directory get, as three octal digits? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A guest uses 2-level page tables and the host uses 5-level nested page tables. With no caching of any kind, how many memory references does one address translation need? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A server handles 200000 interrupts per second, and each costs 0.2 microseconds of overhead. Batching cuts their number to one quarter. What percentage of one core is then lost? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **multicore and parallel performance**.

<span class="xp">(a)</span> 95% of a program's running time can be divided perfectly among cores, and the rest is serial. What speedup does Amdahl's law give for 64 cores? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 2 cores follow the MESI protocol. One block starts Invalid in every cache. These accesses to it happen in order: core 0 reads, core 1 reads, core 1 writes. A block changed by one core and read by another becomes Shared in both. Give the final state in each core, in the order core 0, core 1, as letters separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An array of 12 counters, 8 bytes each, starts at the beginning of a 32-byte cache block. Each thread updates its own counter. How many different cache blocks hold the counters? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A job takes 60 s on one core and 8 s on 64 cores. What is its efficiency as a percentage? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A computation has work 1000 and span 10 (in steps). What is its parallelism, the largest speedup possible with any number of cores? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">9</span> This question is about **cryptography and network security**.

<span class="xp">(a)</span> An RSA key uses the primes 5 and 13. What is $\varphi(n)$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An RSA key has $n = 85$ and private exponent $d = 43$ (no padding). Decrypt the ciphertext $c = 26$. You may use a calculator or Python's `pow`. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Two messages were wrongly encrypted with the same one-time pad key. The ciphertexts are `10000000` and `11110100`, and the first message is known to be `00000110`. Find the second message. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 97 people already share a separate symmetric key for every pair. 2 more people join. How many new keys are needed so that every pair still has its own key? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> An ideal hash function has 80-bit digests. Finding a preimage (an input with one given digest) takes about $2^k$ tries. What is $k$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">10</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company advertises a tool that reads any program and always reports correctly whether it contains an infinite loop. Explain why the claim cannot be true, and what a useful tool can do. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
