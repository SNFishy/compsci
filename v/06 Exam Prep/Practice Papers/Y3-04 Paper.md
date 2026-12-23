---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y3-04"
marks: 80
type: "paper"
markscheme: "Y3-04 Mark Scheme"
chapters: [39, 40, 41, 42, 43, 44, 45, 46]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y3-04"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y3-04 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y3-04 · University computer science, third year
> **University Year 3 examination · Paper 4**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y3-04 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y3-04 Paper.md", "code": "Y3-04", "mins": 120, "qs": [[1, 2], [2, 6], [3, 9], [4, 10], [5, 11], [6, 12], [7, 12], [8, 12], [9, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y3-04", "paper": "06 Exam Prep/Practice Papers/Y3-04 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y3-04", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y3-04 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y3-04 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y3-04 Mark Scheme.md", "code": "Y3-04", "marks": 80})
```

<span class="xq">1</span> This question is about **multicore and parallel performance**.

<span class="xp">(a)</span> 92% of a program's running time can be divided perfectly among cores, and the rest is serial. What speedup does Amdahl's law give for 16 cores? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **P, NP and NP-completeness**.

<span class="xp">(a)</span> How many of the 8 assignments to $x_1, x_2, x_3$ satisfy $(x_1 \lor \lnot x_3) \land (x_1 \lor x_2) \land (\lnot x_1 \lor x_3) \land (x_2 \lor x_3)$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The 2-approximation for vertex cover takes edges in this order: (4,7), (4,6), (1,7), (1,8), (1,6), (3,5), (4,5), (3,4). Whenever neither end of an edge is in the cover, it adds both. List the vertices of the cover in increasing order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **network flow and matching**.

<span class="xp">(a)</span> Edmonds-Karp is run on this network, searching neighbours in alphabetical order: s to a: 11, s to b: 9, s to d: 4, a to b: 5, a to c: 8, a to d: 4, b to c: 9, b to t: 12, c to d: 3, c to t: 13, d to t: 3. List the amount added by each augmenting path, in order. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A flow network has these edges and capacities: s to a: 9, s to b: 4, a to b: 5, a to t: 13, b to t: 11. It has exactly one minimum cut (S, T). List the vertices in S, the side containing s, in alphabetical order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A flow network has these edges and capacities: s to a: 12, s to b: 8, s to d: 4, a to b: 7, a to c: 7, b to a: 5, b to c: 6, c to d: 9, c to t: 4, d to t: 7. What is the capacity of the cut with S = {a, b, c, s} and T = {d, t}? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **caches and pipelining**.

<span class="xp">(a)</span> A program runs 10 billion instructions (1 billion = 1000000000) with a CPI of 2.5 on a 4 GHz processor. How many seconds does it take? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A 1-bit predictor always predicts the last outcome. Its first prediction is not taken. The outcomes of one branch are T, T, T, N, T, N, N, T (T = taken, N = not taken). How many predictions are wrong? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A 4-stage pipeline runs 200 instructions with 10 stall cycles in total. How many cycles does it take from the first fetch to the end of the last instruction? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> This code runs on the classic five-stage pipeline (IF, ID, EX, MEM, WB). The first register named is the destination.
```text
add  r3, r6, r3
load r4, 0(r3)
add  r4, r4, r5
load r4, 0(r4)
```
There is no forwarding. Registers are written in the first half of a cycle and read in the second half, so an instruction directly after the one it depends on waits 2 cycles, and one with a single instruction in between waits 1 cycle. How many stall cycles are needed in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **kernels, protection and virtualisation**.

<span class="xp">(a)</span> A guest uses 3-level page tables and the host uses 3-level nested tables. 2% of memory accesses miss the TLB, and each miss needs a full nested walk with no caching, at 50 ns for each reference. How many ns does translation add to an average access? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A server handles 80000 interrupts per second, and each costs 1.5 microseconds of overhead. What percentage of one core is lost? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A file has the octal mode 741. Write the mode as nine binary digits (owner, group, others). <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A program creates a file asking for mode 666, and its umask is 002. Every bit set in the umask is cleared from the mode. What mode does the file get, as three octal digits? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A file has mode 454, and its group is sales. Can eli, who is not the owner and is only in group dev, write it? Only the first matching class (owner, group, others) is checked, and nobody is the superuser. Answer yes or no. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question is about **automata and computability**.

<span class="xp">(a)</span> A DFA has start state 0 and these moves: from 0: on 0 to 2, on 1 to 1; from 1: on 0 to 3, on 1 to 0; from 2: on 0 to 2, on 1 to 3; from 3: on 0 to 0, on 1 to 2. List the states it visits on input 1101000, including the start state. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An NFA has start state A and these moves: A on 0 to B or C; A on 1 to B or C; B on 0 to nowhere; B on 1 to A; C on 0 to B or C; C on 1 to A or B. List, in alphabetical order, all the states it could be in after reading 1110. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> How many binary strings of length 3 end in 01? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> An NFA has start state A and these moves: A on 0 to nowhere; A on 1 to C; B on 0 to A; B on 1 to nowhere; C on 0 to A; C on 1 to B. The subset construction is applied, starting from {A}. How many states can be reached in the DFA? Count the empty set if it is reached. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **cryptography and network security**.

<span class="xp">(a)</span> An RSA key uses the primes 7 and 19, and the public exponent $e = 13$. Find the private exponent $d$, the smallest positive number with $ed \equiv 1 \pmod{\varphi(n)}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The ciphertext `00001001` was made with the one-time pad key `11110001`. What was the message? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 114 people already share a separate symmetric key for every pair. 3 more people join. How many new keys are needed so that every pair still has its own key? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> In a Diffie-Hellman exchange $p = 11$ and $g = 7$. Alice's secret is 3. What public value does she send? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> An ideal hash function has 256-bit digests. Finding a preimage (an input with one given digest) takes about $2^k$ tries. What is $k$? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question is about **distributed systems**.

<span class="xp">(a)</span> All Lamport clocks start at 0. Every event (local, send or receive) adds 1, and a receive first takes the larger of the two values. Events in order: a: P1 does a local step; b: P1 sends m1 to P2; c: P1 sends m2 to P2; d: P1 sends m3 to P2; e: P2 receives m1; f: P2 receives m2. List the Lamport timestamps of the events in the order given. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A request must pass through 3 services in turn, each available with probability 0.9, independently. What is the availability of the whole chain as a percentage? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A client sends a request at 712 ms and gets the reply at 741 ms (client clock). The server receives the request at 767 ms and replies at 776 ms (server clock). Assuming equal delays each way, by how many ms is the server's clock ahead of the client's? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A Raft group has 5 servers. The leader's log ends at entry 19. The highest entry known to match on each follower is 13, 15, 14, 17. All these entries are from the leader's current term. What is the highest entry that is committed? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">9</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A program multiplies two large matrices with three nested loops and runs far slower than the number of arithmetic operations suggests. Explain why, and discuss what a programmer could do. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
