---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "paper"
paper: "Y3-09"
marks: 80
type: "paper"
markscheme: "Y3-09 Mark Scheme"
chapters: [39, 40, 41, 42, 43, 45, 46]
tags: ["oc/paper"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y3-09"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y3-09 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] Y3-09 · University computer science, third year
> **University Year 3 examination · Paper 9**
> Time allowed: **2 hours** · Total: **80 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[Y3-09 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "06 Exam Prep/Practice Papers/Y3-09 Paper.md", "code": "Y3-09", "mins": 120, "qs": [[1, 7], [2, 9], [3, 11], [4, 11], [5, 11], [6, 12], [7, 13], [8, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "Y3-09", "paper": "06 Exam Prep/Practice Papers/Y3-09 Paper.md", "marks": 80, "mins": 120})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y3-09", "where": "paper", "marks": 80, "ms": "06 Exam Prep/Practice Papers/Y3-09 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "06 Exam Prep/Practice Papers/Y3-09 Paper.md", "ms": "06 Exam Prep/Practice Papers/Y3-09 Mark Scheme.md", "code": "Y3-09", "marks": 80})
```

<span class="xq">1</span> This question is about **P, NP and NP-completeness**.

<span class="xp">(a)</span> How many of the 8 assignments to $x_1, x_2, x_3$ satisfy $(x_1 \lor x_3) \land (x_1 \lor x_2) \land (x_1 \lor \lnot x_3)$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A graph has 41 vertices, and its smallest vertex cover has 29 vertices. How many vertices are in its largest independent set? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A program tests all assignments for a formula with 24 variables, checking one hundred million per second. How many seconds does the full search take? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **cryptography and network security**.

<span class="xp">(a)</span> 37 people already share a separate symmetric key for every pair. 2 more people join. How many new keys are needed so that every pair still has its own key? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An RSA key has $n = 253$ and private exponent $d = 147$ (no padding). Decrypt the ciphertext $c = 75$. You may use a calculator or Python's `pow`. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Two messages were wrongly encrypted with the same one-time pad key. The ciphertexts are `11100000` and `01100110`, and the first message is known to be `10110000`. Find the second message. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **multicore and parallel performance**.

<span class="xp">(a)</span> 2048 numbers are added using a balanced tree of additions, each taking 1 step. What is the span, in steps? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An array of 8-byte integers starts at the beginning of a 32-byte cache block. Thread 1 keeps writing element 17 and thread 2 keeps writing element 19. Do they suffer from false sharing? Answer yes or no. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A program has a measured speedup of 16.16 on 80 cores. Use Amdahl's law to estimate its serial fraction as a percentage. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> 30% of a program's running time is serial. What is the limit on its speedup for a fixed problem size, however many cores are used? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A job takes 90 s on one core and 30 s on 4 cores. What is its efficiency as a percentage? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **distributed systems**.

<span class="xp">(a)</span> Three processes keep vector clocks (P1, P2, P3), all starting at 0, 0, 0. A process adds 1 to its own entry for every event. A receive first takes the larger value in each position. Events in order: a: P1 sends m1 to P2; b: P2 receives m1; c: P1 sends m2 to P2; d: P2 receives m2; e: P1 does a local step. Give the vector timestamp of event d as three numbers separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> All Lamport clocks start at 0. Every event (local, send or receive) adds 1, and a receive first takes the larger of the two values. Events in order: a: P2 does a local step; b: P1 does a local step; c: P1 sends m1 to P2; d: P2 receives m1; e: P2 sends m2 to P1; f: P1 receives m2. List the Lamport timestamps of the events in the order given. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> How many servers does a consensus group need, at the least, to survive 5 Byzantine (arbitrary) faults, with no signatures? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A store keeps 5 copies and uses R = 1 and W = 5. How many copies can fail with both reads and writes still possible? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **automata and computability**.

<span class="xp">(a)</span> How many binary strings of length 3 contain at least one 1? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A DFA has start state 0 and these moves: from 0: on 0 to 3, on 1 to 0; from 1: on 0 to 2, on 1 to 0; from 2: on 0 to 1, on 1 to 3; from 3: on 0 to 2, on 1 to 1. List the states it visits on input 101110, including the start state. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A DFA reads a binary number, most significant bit first. Its state is the remainder modulo 6, starting at 0. List the states it visits on input 10011011, including the start state. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> An NFA has start state A and these moves: A on 0 to B or C; A on 1 to C; B on 0 to A; B on 1 to C; C on 0 to C; C on 1 to A or C. List, in alphabetical order, all the states it could be in after reading 0010. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question is about **network flow and matching**.

<span class="xp">(a)</span> A flow network has these edges and capacities: s to a: 7, s to b: 14, s to c: 11, a to b: 9, a to c: 7, a to d: 9, b to t: 5, c to t: 9, d to t: 14. It has exactly one minimum cut (S, T). List the vertices in S, the side containing s, in alphabetical order. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A flow network has these edges and capacities: s to a: 8, s to b: 14, s to c: 14, a to t: 3, b to d: 6, b to t: 11, c to a: 4, c to d: 8, c to t: 11, d to t: 12. What is the capacity of the cut with S = {a, c, d, s} and T = {b, t}? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Some edges of a network are given as flow/capacity: s to e: 7/9; b to e: 4/8; b to d: 5/11; d to t: 4/12. By how much can the flow be increased along the residual path s, e, b, d, t? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A flow network has these edges and capacities: s to a: 11, s to b: 13, a to b: 6, a to t: 3, b to t: 8. Find the value of the maximum flow from s to t. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">7</span> This question is about **caches and pipelining**.

<span class="xp">(a)</span> This code runs on the classic five-stage pipeline (IF, ID, EX, MEM, WB). The first register named is the destination.
```text
sub  r1, r8, r3
load r3, 0(r1)
add  r3, r7, r3
sub  r1, r3, r7
```
Results are forwarded, so only an instruction that uses a loaded value straight after the load must wait (1 cycle). How many stall cycles are needed in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A cache has 4 sets and 32-byte blocks. For the byte address 4436 (decimal), what is the set index, in decimal? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A 1-bit predictor always predicts the last outcome. Its first prediction is not taken. The outcomes of one branch are T, T, T, T, T, T, N, T (T = taken, N = not taken). How many predictions are wrong? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A 4 KiB 4-way set-associative cache has 64-byte blocks. Addresses have 32 bits and 1 KiB = 1024 bytes. How many bits are in the index field? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> A program runs 1 billion instructions (1 billion = 1000000000) with a CPI of 1.5 on a 1 GHz processor. How many seconds does it take? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">8</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company advertises a tool that reads any program and always reports correctly whether it contains an infinite loop. Explain why the claim cannot be true, and what a useful tool can do. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
