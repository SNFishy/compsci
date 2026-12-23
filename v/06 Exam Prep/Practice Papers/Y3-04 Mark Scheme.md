---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y3-04"
type: "markscheme"
tags: ["oc/markscheme"]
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
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y3-04 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y3-04", "where": "ms", "marks": 80})
```

> [!ms] Y3-04 Mark Scheme · University Year 3 examination · Paper 4
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | S = 1 / (0.08 + 0.92 / 16). ✓ <br> Answer: $7.273$ ✓ | 2 | M1 A1 | Final answer $7.273$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Go through the 8 rows of the truth table and keep those that make every clause true. ✓ <br> Satisfying rows ($x_1x_2x_3$): 010, 101, 111. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Edges that add both ends: (4,7), (1,8), (3,5). ✓ <br> All the other edges are already covered when they are reached. ✓ <br> Answer: $\texttt{1,\ 3,\ 4,\ 5,\ 7,\ 8}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{1,\ 3,\ 4,\ 5,\ 7,\ 8}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Path s, d, t: bottleneck 3. ✓ <br> Path s, a, c, t: bottleneck 8. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{9,\ 3,\ 3,\ 8}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{9,\ 3,\ 3,\ 8}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The maximum flow is 13. ✓ <br> In the final residual graph, find every vertex that can be reached from s. ✓ <br> Answer: $\texttt{s}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | There are no edges from T to S to ignore. ✓ <br> Answer: $17$ ✓ | 2 | M1 A1 | Final answer $17$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Divide by 4 billion cycles per second. ✓ <br> Answer: $6.25\text{ s}$ ✓ | 2 | M1 A1 | Final answer $6.25\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Predictions: N, T, T, T, N, T, N, N. ✓ <br> Outcomes: T, T, T, N, T, N, N, T. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | The other 199 each finish one cycle later. ✓ <br> Answer: $213$ ✓ | 2 | M1 A1 | Final answer $213$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Instruction 3 waits 2 cycles for a register. ✓ <br> Instruction 4 waits 2 cycles for a register. ✓ <br> Answer: $6$ ✓ | 3 | M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | References in one walk: (3 + 1)(3 + 1) - 1 = 15. ✓ <br> One walk takes 15 × 50 = 750 ns. ✓ <br> Answer: $15\text{ ns}$ ✓ | 3 | M1 M1 A1 | Final answer $15\text{ ns}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Time per second: 80000 × 1.5 = 120000 microseconds. ✓ <br> Answer: $12$ ✓ | 2 | M1 A1 | Final answer $12$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | 1 is 001. ✓ <br> Answer: $\texttt{111100001}$ ✓ | 2 | M1 A1 | Final answer $\texttt{111100001}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Umask: 000000010. Clear these bits. ✓ <br> Answer: $\texttt{664}$ ✓ | 2 | M1 A1 | Final answer $\texttt{664}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (e) | The digit is 4, which is r--. ✓ <br> Answer: no ✓ | 2 | M1 A1 | Final answer $\text{no}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Read 0: go to 2. ✓ <br> Read 0: go to 2. ✓ <br> Answer: $\texttt{0,\ 1,\ 0,\ 2,\ 3,\ 0,\ 2,\ 2}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 1,\ 0,\ 2,\ 3,\ 0,\ 2,\ 2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | After 11: {A, B}. ✓ <br> After 1110: {B, C}. ✓ <br> Answer: $\texttt{B,\ C}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{B,\ C}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | Examples that fit: 001, 101. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | From each set, collect the moves on 0 and on 1. ✓ <br> Sets reached: {A}; the empty set; {C}; {B}. ✓ <br> Correct method shown ✓ <br> Answer: $4$ ✓ | 4 | M1 M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | $\varphi(n)$ = 6 × 18 = 108. ✓ <br> Find d so that 13d leaves remainder 1 on division by 108. ✓ <br> Answer: $25$ ✓ | 3 | M1 M1 A1 | Final answer $25$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | XOR with the key again to undo the encryption. ✓ <br> Answer: $\texttt{11111000}$ ✓ | 2 | M1 A1 | Final answer $\texttt{11111000}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | Each new person needs a key with each of the 114 others: 3 × 114 = 342. ✓ <br> The new people also need keys between themselves: 3 × 2 / 2 = 3. ✓ <br> Answer: $345$ ✓ | 3 | M1 M1 A1 | Final answer $345$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | Square and multiply: 7, 2. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (e) | For collisions the birthday bound gives half the digest length. For a preimage, every try matches with probability $1/2^n$. ✓ <br> Answer: $256$ ✓ | 2 | M1 A1 | Final answer $256$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | b (P1 sends m1 to P2): 2. ✓ <br> d (P1 sends m3 to P2): 4. ✓ <br> f (P2 receives m2): 4. ✓ <br> Answer: $\texttt{1,\ 2,\ 3,\ 4,\ 3,\ 4}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{1,\ 2,\ 3,\ 4,\ 3,\ 4}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | All the services must work, so multiply the probabilities. ✓ <br> Answer: $72.9$ ✓ | 2 | M1 A1 | Final answer $72.9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | Request: 767 - 712 = 55. ✓ <br> Reply: 776 - 741 = 35. ✓ <br> Answer: $45\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $45\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | Include the leader and sort: 19, 17, 15, 14, 13. ✓ <br> A majority is 3 servers, so take value number 3 in this list. ✓ <br> Answer: $15$ ✓ | 3 | M1 M1 A1 | Final answer $15$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | the inner loop reads one matrix down its columns although it is stored by rows ✓ <br> each access touches a different cache block, so spatial locality is wasted ✓ <br> the working set is larger than the cache, so blocks are evicted before they are reused ✓ <br> swapping the loop order makes the inner loop run along rows ✓ <br> working on small sub-blocks keeps the data in the cache while it is reused ✓ <br> the number of operations stays the same, but the miss rate and so the AMAT fall ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
