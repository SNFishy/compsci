---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y3-01"
type: "markscheme"
tags: ["oc/markscheme"]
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
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y3-01 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y3-01", "where": "ms", "marks": 80})
```

> [!ms] Y3-01 Mark Scheme · University Year 3 examination · Paper 1
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The maximum flow is 11. ✓ <br> In the final residual graph, find every vertex that can be reached from s. ✓ <br> Answer: $\texttt{s}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Path s, a, t: bottleneck 4. ✓ <br> Path s, c, t: bottleneck 10. ✓ <br> Path s, a, d, t: bottleneck 6. ✓ <br> Answer: $\texttt{4,\ 10,\ 6}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{4,\ 10,\ 6}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | Edges from T to S are not counted: d to a. ✓ <br> Answer: $17$ ✓ | 2 | M1 A1 | Final answer $17$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Read 0: go to 0. ✓ <br> Read 1: go to 1. ✓ <br> Answer: $\texttt{0,\ 0,\ 0,\ 0,\ 2,\ 1,\ 1}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 0,\ 0,\ 0,\ 2,\ 1,\ 1}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | After 0: {C}. ✓ <br> After 001: {B}. ✓ <br> Answer: $\texttt{B}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{B}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | After 0: {C}. ✓ <br> After 001: {A, B}. ✓ <br> Answer: $\texttt{A,\ B}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{A,\ B}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | All three work: 0.512. ✓ <br> Exactly two work: 3 × 0.8² × 0.2 = 0.384. ✓ <br> Answer: $89.6$ ✓ | 3 | M1 M1 A1 | Final answer $89.6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | c (P1 sends m2 to P3): [3, 0, 0]. ✓ <br> f (P3 receives m2): [3, 0, 1]. ✓ <br> Answer: $\texttt{3,\ 0,\ 1}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{3,\ 0,\ 1}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | The two sets have 4 + 6 = 10 members in total. ✓ <br> Answer: $3$ ✓ | 2 | M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | We need 18 ≥ 3f + 1. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Average number of tries: $2^{43}$ = 8796093022208. ✓ <br> Answer: $87960.9\text{ s}$ ✓ | 2 | M1 A1 | Final answer $87960.9\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | $\varphi(n)$ = 12 × 18 = 216. ✓ <br> Find d so that 5d leaves remainder 1 on division by 216. ✓ <br> Answer: $173$ ✓ | 3 | M1 M1 A1 | Final answer $173$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Square and multiply: 10, 13, 24, 25, 16. ✓ <br> Answer: $16$ ✓ | 2 | M1 A1 | Final answer $16$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Each pair of people needs one key. ✓ <br> Answer: $5{,}671$ ✓ | 2 | M1 A1 | Final answer $5{,}671$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (e) | XOR with the key again to undo the encryption. ✓ <br> Answer: $\texttt{01100110}$ ✓ | 2 | M1 A1 | Final answer $\texttt{01100110}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | The digit is 6, which is rw-. ✓ <br> Answer: no ✓ | 2 | M1 A1 | Final answer $\text{no}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Umask: 000011111. Clear these bits. ✓ <br> Answer: $\texttt{640}$ ✓ | 2 | M1 A1 | Final answer $\texttt{640}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | 0 is 000. ✓ <br> Answer: $\texttt{100101000}$ ✓ | 2 | M1 A1 | Final answer $\texttt{100101000}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Time per second: 20000 × 1.5 = 30000 microseconds. ✓ <br> Answer: $3$ ✓ | 2 | M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (e) | Each guest level needs a host walk (3) and then a read of the entry (1): 2 × 4 = 8. ✓ <br> The final guest physical address needs another host walk: 3. ✓ <br> Answer: $11$ ✓ | 3 | M1 M1 A1 | Final answer $11$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | With many cores the parallel part tends to 0. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | New time: 0.8 + 0.2 / 10 = 0.82 of the old time. ✓ <br> Answer: $1.22$ ✓ | 2 | M1 A1 | Final answer $1.22$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | After core 1 reads: S, S, I. ✓ <br> After core 0 reads: S, S, I. ✓ <br> Answer: $\texttt{S,\ S,\ I}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{S,\ S,\ I}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | Speedup: 240 / 40 = 6. ✓ <br> Answer: $6$ ✓ | 2 | M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (e) | Element 33 starts at byte 528, in block 4. ✓ <br> Answer: no ✓ | 2 | M1 A1 | Final answer $\text{no}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | Go through the 8 rows of the truth table and keep those that make every clause true. ✓ <br> Satisfying rows ($x_1x_2x_3$): 000, 001, 101. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | Candidates: $2^{45}$ = 35184372088832. ✓ <br> Answer: $35184372.1\text{ s}$ ✓ | 2 | M1 A1 | Final answer $35184372.1\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | Number of pairs of vertices: 50 × 49 / 2 = 1225. ✓ <br> Answer: $586$ ✓ | 2 | M1 A1 | Final answer $586$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | Triangles: 3 × 3 = 9 edges. ✓ <br> Pairs of opposite literals in different clauses: 4. ✓ <br> Answer: $13$ ✓ | 3 | M1 M1 A1 | Final answer $13$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (e) | Edges that add both ends: (2,7), (3,8), (5,6). ✓ <br> All the other edges are already covered when they are reached. ✓ <br> Answer: $\texttt{2,\ 3,\ 5,\ 6,\ 7,\ 8}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{2,\ 3,\ 5,\ 6,\ 7,\ 8}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | a Diffie-Hellman exchange gives both sides a fresh shared secret that an eavesdropper cannot find ✓ <br> the certificate and signature prove that the server is the named bank, which stops a man in the middle ✓ <br> symmetric authenticated encryption keeps the data private and detects changes ✓ <br> the network can still see the addresses, the timing and the amount of traffic ✓ <br> TLS does not help if the customer is tricked into visiting a fake site with a similar name ✓ <br> it does not protect against malware on the device or a weak or reused password, so other defences are needed ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
