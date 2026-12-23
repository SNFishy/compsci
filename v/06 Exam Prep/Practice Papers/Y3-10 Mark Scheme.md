---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y3-10"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y3-10"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y3-10 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y3-10", "where": "ms", "marks": 80})
```

> [!ms] Y3-10 Mark Scheme · University Year 3 examination · Paper 10
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Path s, b, t: bottleneck 5. ✓ <br> Path s, c, t: bottleneck 3. ✓ <br> Path s, a, b, t: bottleneck 3. ✓ <br> Answer: $\texttt{5,\ 3,\ 3}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{5,\ 3,\ 3}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | One largest matching: Cy with 1, Ana with 2, Dee with 3, Eli with 4, Ben with 5. ✓ <br> Every worker is matched, so it cannot be larger. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | $K = B^a \bmod p = 3^{2} \bmod 29$. ✓ <br> Square and multiply: 3, 9. ✓ <br> Answer: $9$ ✓ | 3 | M1 M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Each pair of people needs one key. ✓ <br> Answer: $6{,}441$ ✓ | 2 | M1 A1 | Final answer $6{,}441$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | For collisions the birthday bound gives half the digest length. For a preimage, every try matches with probability $1/2^n$. ✓ <br> Answer: $32$ ✓ | 2 | M1 A1 | Final answer $32$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | $c = m^e \bmod n = 78^{17} \bmod 253$. ✓ <br> Square and multiply, reducing each time: 78, 12, 144, 243, 210. ✓ <br> Answer: $210$ ✓ | 3 | M1 M1 A1 | Final answer $210$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Examples that fit: 00000, 00010, 00100, 00110 and so on. ✓ <br> Answer: $16$ ✓ | 2 | M1 A1 | Final answer $16$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | After 0: {B, C}. ✓ <br> After 010: {A, B, C}. ✓ <br> Answer: $\texttt{A,\ B,\ C}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{A,\ B,\ C}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Check: 10111010 is 186 in decimal. ✓ <br> Answer: $10$ ✓ | 2 | M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | Read 1: go to 2. ✓ <br> Read 1: go to 1. ✓ <br> Answer: $\texttt{0,\ 2,\ 0,\ 2,\ 0,\ 2,\ 1}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 2,\ 0,\ 2,\ 0,\ 2,\ 1}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Total size: 24 × 16 = 384 bytes. ✓ <br> Answer: $12$ ✓ | 2 | M1 A1 | Final answer $12$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | After core 2 reads: I, S, S. ✓ <br> After core 2 writes: I, I, M. ✓ <br> Answer: $\texttt{I,\ I,\ M}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{I,\ I,\ M}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Parallelism is work divided by span. ✓ <br> Answer: $40$ ✓ | 2 | M1 A1 | Final answer $40$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | S = p - s(p - 1) with s = 0.2 and p = 10. ✓ <br> Answer: $8.2$ ✓ | 2 | M1 A1 | Final answer $8.2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (e) | S = 1 / (0.05 + 0.95 / 6). ✓ <br> Answer: $4.8$ ✓ | 2 | M1 A1 | Final answer $4.8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Umask: 000000111. Clear these bits. ✓ <br> Answer: $\texttt{660}$ ✓ | 2 | M1 A1 | Final answer $\texttt{660}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Each guest level needs a host walk (2) and then a read of the entry (1): 3 × 3 = 9. ✓ <br> The final guest physical address needs another host walk: 2. ✓ <br> Answer: $11$ ✓ | 3 | M1 M1 A1 | Final answer $11$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | The digit is 7, which is rwx. ✓ <br> Answer: yes ✓ | 2 | M1 A1 | Final answer $\text{yes}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Before: 200000 × 1.5 = 300000 microseconds per second, or 30%. ✓ <br> Answer: $6$ ✓ | 2 | M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (e) | 0 is 000. ✓ <br> Answer: $\texttt{100111000}$ ✓ | 2 | M1 A1 | Final answer $\texttt{100111000}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Sets: 131072 / (16 × 4) = 2048 = $2^{11}$, so the index has 11 bits. ✓ <br> Tag: 32 - 11 - 4 = 17 bits. ✓ <br> Answer: $17$ ✓ | 3 | M1 M1 A1 | Final answer $17$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | L2: 12 + 0.25 × 200 = 62 cycles. ✓ <br> L1: 1 + 0.04 × 62. ✓ <br> Answer: $3.48$ ✓ | 3 | M1 M1 A1 | Final answer $3.48$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | Block numbers: 2, 2, 11, 5, 22, 22, 11, 22. ✓ <br> Set for each (block mod 4): 2, 2, 3, 1, 2, 2, 3, 2. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{M,\ H,\ M,\ M,\ M,\ H,\ H,\ H}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{M,\ H,\ M,\ M,\ M,\ H,\ H,\ H}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | The other 19 each finish one cycle later. ✓ <br> Answer: $65$ ✓ | 2 | M1 A1 | Final answer $65$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | Go through the 8 rows of the truth table and keep those that make every clause true. ✓ <br> Satisfying rows ($x_1x_2x_3$): 011, 101, 111. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | A smallest cover is (1, 2, 3, 5). ✓ <br> Checking every set of 3 vertices shows that none covers all the edges. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | Triangles: 3 × 4 = 12 edges. ✓ <br> Pairs of opposite literals in different clauses: 6. ✓ <br> Answer: $18$ ✓ | 3 | M1 M1 A1 | Final answer $18$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | Clause 4 is true. ✓ <br> Answer: $4$ ✓ | 2 | M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (e) | Candidates: $2^{30}$ = 1073741824. ✓ <br> Answer: $107.4\text{ s}$ ✓ | 2 | M1 A1 | Final answer $107.4\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | this is the travelling salesman problem, whose decision version is NP-complete ✓ <br> no polynomial-time exact algorithm is known, and one would imply P = NP ✓ <br> checking every order is impossible, since the number of tours grows factorially ✓ <br> exact methods such as branch and bound may still solve this size, but with no guarantee on the time ✓ <br> road distances that obey the triangle inequality allow an approximation with a proven ratio ✓ <br> heuristics such as local search usually give tours close to the best in seconds, which is probably good enough ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
