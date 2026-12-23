---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y3-07"
type: "markscheme"
tags: ["oc/markscheme"]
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
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y3-07 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y3-07", "where": "ms", "marks": 80})
```

> [!ms] Y3-07 Mark Scheme · University Year 3 examination · Paper 7
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | c (P2 receives m1): 2. ✓ <br> f (P1 does a local step): 5. ✓ <br> g (P2 receives m2): 3. ✓ <br> Answer: $\texttt{1,\ 2,\ 2,\ 3,\ 4,\ 5,\ 3}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{1,\ 2,\ 2,\ 3,\ 4,\ 5,\ 3}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Tag: 211 // 8 = 26. ✓ <br> Answer: $0$ ✓ | 2 | M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Stalls per instruction: 0.1 × 0.08 × 15 = 0.12. ✓ <br> Answer: $1.12$ ✓ | 2 | M1 A1 | Final answer $1.12$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | Predictions: T, N, T, N, N, N, N, N. ✓ <br> Outcomes: N, T, N, N, T, N, N, T. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Examples that fit: 000000, 000001, 000010, 000100 and so on. ✓ <br> Answer: $21$ ✓ | 2 | M1 A1 | Final answer $21$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | From each set, collect the moves on 0 and on 1. ✓ <br> Sets reached: {A}; {C}; the empty set. ✓ <br> Correct method shown ✓ <br> Answer: $3$ ✓ | 4 | M1 M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Read 0: go to 2. ✓ <br> Read 0: go to 2. ✓ <br> Answer: $\texttt{0,\ 3,\ 3,\ 2,\ 1,\ 2,\ 2}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 3,\ 3,\ 2,\ 1,\ 2,\ 2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Each new person needs a key with each of the 92 others: 2 × 92 = 184. ✓ <br> The new people also need keys between themselves: 2 × 1 / 2 = 1. ✓ <br> Answer: $185$ ✓ | 3 | M1 M1 A1 | Final answer $185$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | $K = B^a \bmod p = 18^{10} \bmod 23$. ✓ <br> Square and multiply: 18, 2, 3, 9. ✓ <br> Answer: $9$ ✓ | 3 | M1 M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | $m = c^d \bmod n = 15^{29} \bmod 91$. ✓ <br> Square and multiply, reducing each time: 15, 8, 50, 43, 71. ✓ <br> Answer: $71$ ✓ | 3 | M1 M1 A1 | Final answer $71$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Augment along s, a, c, t by 4. ✓ <br> No more augmenting paths. The set reachable from s is s, a cut of capacity 4 + 12 = 16. ✓ <br> Correct method shown ✓ <br> Answer: $16$ ✓ | 4 | M1 M1 M1 A1 | Final answer $16$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | The maximum flow is 13. ✓ <br> In the final residual graph, find every vertex that can be reached from s. ✓ <br> Answer: $\texttt{b,\ s}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{b,\ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Edges from T to S are not counted: b to a. ✓ <br> Answer: $12$ ✓ | 2 | M1 A1 | Final answer $12$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Edges from T to S are not counted: b to a. ✓ <br> Answer: $23$ ✓ | 2 | M1 A1 | Final answer $23$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Umask: 000010111. Clear these bits. ✓ <br> Answer: $\texttt{750}$ ✓ | 2 | M1 A1 | Final answer $\texttt{750}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | Each guest level needs a host walk (2) and then a read of the entry (1): 4 × 3 = 12. ✓ <br> The final guest physical address needs another host walk: 2. ✓ <br> Answer: $14$ ✓ | 3 | M1 M1 A1 | Final answer $14$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | The digit is 6, which is rw-. ✓ <br> Answer: yes ✓ | 2 | M1 A1 | Final answer $\text{yes}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | Time per second: 20000 × 0.5 = 10000 microseconds. ✓ <br> Answer: $1$ ✓ | 2 | M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (e) | 0 is 000. ✓ <br> Answer: $\texttt{110001000}$ ✓ | 2 | M1 A1 | Final answer $\texttt{110001000}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | S = p - s(p - 1) with s = 0.02 and p = 20. ✓ <br> Answer: $19.62$ ✓ | 2 | M1 A1 | Final answer $19.62$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | After core 0 reads: S, S, I. ✓ <br> After core 1 reads: I, M, I. ✓ <br> Answer: $\texttt{I,\ M,\ I}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{I,\ M,\ I}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | S = 1 / (0.04 + 0.96 / 2). ✓ <br> Answer: $1.923$ ✓ | 2 | M1 A1 | Final answer $1.923$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | Total size: 48 × 4 = 192 bytes. ✓ <br> Answer: $3$ ✓ | 2 | M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (e) | $T_p \le T_1/p + T_\infty$. ✓ <br> Answer: $665$ ✓ | 2 | M1 A1 | Final answer $665$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | Number of pairs of vertices: 10 × 9 / 2 = 45. ✓ <br> Answer: $25$ ✓ | 2 | M1 A1 | Final answer $25$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | Edges that add both ends: (1,4), (3,7), (5,6). ✓ <br> All the other edges are already covered when they are reached. ✓ <br> Answer: $\texttt{1,\ 3,\ 4,\ 5,\ 6,\ 7}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{1,\ 3,\ 4,\ 5,\ 6,\ 7}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | Triangles: 3 × 3 = 9 edges. ✓ <br> Pairs of opposite literals in different clauses: 6. ✓ <br> Answer: $15$ ✓ | 3 | M1 M1 A1 | Final answer $15$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | Clause 6 is true. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (e) | Candidates: $2^{20}$ = 1048576. ✓ <br> Answer: $1.049\text{ s}$ ✓ | 2 | M1 A1 | Final answer $1.049\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | ordinary processes share the file system and kernel, so isolation is weak without extra limits ✓ <br> containers add namespaces and control groups, which restrict what the code can see and use ✓ <br> containers start quickly and use little memory, so many fit on one server ✓ <br> however, all containers share one kernel, so a kernel bug could let hostile code escape ✓ <br> virtual machines give each customer a separate kernel behind a narrow interface, so isolation is stronger at a higher cost ✓ <br> for untrusted code, small virtual machines, or containers inside virtual machines, are the best balance, with least privilege applied as well ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
