---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y3-12"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y3-12"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y3-12 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y3-12", "where": "ms", "marks": 80})
```

> [!ms] Y3-12 Mark Scheme · University Year 3 examination · Paper 12
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The digit is 5, which is r-x. ✓ <br> Answer: no ✓ | 2 | M1 A1 | Final answer $\text{no}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Umask: 000010111. Clear these bits. ✓ <br> Answer: $\texttt{750}$ ✓ | 2 | M1 A1 | Final answer $\texttt{750}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | Before: 5000 × 1 = 5000 microseconds per second, or 0.5%. ✓ <br> Answer: $0.125$ ✓ | 2 | M1 A1 | Final answer $0.125$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Each guest level needs a host walk (3) and then a read of the entry (1): 5 × 4 = 20. ✓ <br> The final guest physical address needs another host walk: 3. ✓ <br> Answer: $23$ ✓ | 3 | M1 M1 A1 | Final answer $23$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Time per second: 200000 × 0.5 = 100000 microseconds. ✓ <br> Answer: $10$ ✓ | 2 | M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | The digit is 1, which is --x. ✓ <br> Answer: no ✓ | 2 | M1 A1 | Final answer $\text{no}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | XOR the ciphertexts. The key cancels: `00011111` is the XOR of the two messages. ✓ <br> XOR this with the first message: `00011111` XOR `00000101`. ✓ <br> Answer: $\texttt{00011010}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{00011010}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Average number of tries: $2^{55}$ = 36028797018963968. ✓ <br> Answer: $36028797.0\text{ s}$ ✓ | 2 | M1 A1 | Final answer $36028797.0\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Square and multiply: 5, 2, 20, 22. ✓ <br> Answer: $22$ ✓ | 2 | M1 A1 | Final answer $22$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | The other 199 each finish one cycle later. ✓ <br> Answer: $228$ ✓ | 2 | M1 A1 | Final answer $228$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Tag: 72 // 4 = 18. ✓ <br> Answer: $22$ ✓ | 2 | M1 A1 | Final answer $22$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Instruction 3 waits 1 cycle for a register. ✓ <br> Correct method shown ✓ <br> Answer: $1$ ✓ | 3 | M1 M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | From each set, collect the moves on 0 and on 1. ✓ <br> Sets reached: {A}; {B}; {B, C}; {C}; the empty set. ✓ <br> Correct method shown ✓ <br> Answer: $5$ ✓ | 4 | M1 M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | After 01: {C}. ✓ <br> After 0111: {A, C}. ✓ <br> Answer: $\texttt{A,\ C}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{A,\ C}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Check: 10110011 is 179 in decimal. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Speedup: 60 / 12 = 5. ✓ <br> Answer: $7.812$ ✓ | 2 | M1 A1 | Final answer $7.812$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | With many cores the parallel part tends to 0. ✓ <br> Answer: $3.333$ ✓ | 2 | M1 A1 | Final answer $3.333$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | s = (1/S - 1/p) / (1 - 1/p) with S = 6.9 and p = 20. ✓ <br> 1/S = 0.1449 and 1/p = 0.05. ✓ <br> Answer: $9.992$ ✓ | 3 | M1 M1 A1 | Final answer $9.992$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | Parallelism is work divided by span. ✓ <br> Answer: $60$ ✓ | 2 | M1 A1 | Final answer $60$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | For forward edges the residual capacity is capacity minus flow. ✓ <br> Residuals along the path: 14, 4, 7, 7. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | Path s, d, t: bottleneck 3. ✓ <br> Path s, b, c, t: bottleneck 5. ✓ <br> Path s, a, b, c, t: bottleneck 2. ✓ <br> Answer: $\texttt{5,\ 3,\ 4,\ 5,\ 2}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{5,\ 3,\ 4,\ 5,\ 2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | Edges from T to S are not counted: b to a. ✓ <br> Answer: $11$ ✓ | 2 | M1 A1 | Final answer $11$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | The complement of a vertex cover is an independent set. ✓ <br> Answer: $7$ ✓ | 2 | M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | Edges that add both ends: (3,4), (5,6), (1,8). ✓ <br> All the other edges are already covered when they are reached. ✓ <br> Answer: $\texttt{1,\ 3,\ 4,\ 5,\ 6,\ 8}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{1,\ 3,\ 4,\ 5,\ 6,\ 8}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | Triangles: 3 × 4 = 12 edges. ✓ <br> Pairs of opposite literals in different clauses: 9. ✓ <br> Answer: $21$ ✓ | 3 | M1 M1 A1 | Final answer $21$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | Clause 5 is true. ✓ <br> Answer: $4$ ✓ | 2 | M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | c (P1 sends m2 to P3): [2, 0, 0]. ✓ <br> f (P3 receives m2): [2, 0, 3]. ✓ <br> Answer: $\texttt{2,\ 0,\ 3}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{2,\ 0,\ 3}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | Time inside the server: 142 - 136 = 6 ms. ✓ <br> Answer: $16$ ✓ | 2 | M1 A1 | Final answer $16$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | All 3 fail with probability $(1 - 0.9)^3$ = 0.001. ✓ <br> Answer: $99.9$ ✓ | 2 | M1 A1 | Final answer $99.9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (d) | Include the leader and sort: 25, 25, 25, 23, 21. ✓ <br> A majority is 3 servers, so take value number 3 in this list. ✓ <br> Answer: $25$ ✓ | 3 | M1 M1 A1 | Final answer $25$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | create a source with an edge of capacity 1 to each student ✓ <br> add an edge of capacity 1 from each student to every project they accept ✓ <br> add an edge from each project to the sink with capacity equal to its limit ✓ <br> run a maximum flow algorithm such as Edmonds-Karp ✓ <br> integer capacities guarantee an integer maximum flow, so each student gets at most one project ✓ <br> every valid assignment is a flow and every integer flow is a valid assignment, so the maximum flow gives the most students placed ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
