---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y3-13"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y3-13"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y3-13 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y3-13", "where": "ms", "marks": 80})
```

> [!ms] Y3-13 Mark Scheme · University Year 3 examination · Paper 13
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Examples that fit: 00000, 00011, 00101, 00110 and so on. ✓ <br> Answer: $16$ ✓ | 2 | M1 A1 | Final answer $16$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | From each set, collect the moves on 0 and on 1. ✓ <br> Sets reached: {A}; {C}; the empty set. ✓ <br> Correct method shown ✓ <br> Answer: $3$ ✓ | 4 | M1 M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | Read 0: go to 0. ✓ <br> Read 1: go to 2. ✓ <br> Answer: $\texttt{0,\ 1,\ 0,\ 2,\ 2,\ 2}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 1,\ 0,\ 2,\ 2,\ 2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Umask: 000000010. Clear these bits. ✓ <br> Answer: $\texttt{664}$ ✓ | 2 | M1 A1 | Final answer $\texttt{664}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Before: 100000 × 2 = 200000 microseconds per second, or 20%. ✓ <br> Answer: $4$ ✓ | 2 | M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | The digit is 2, which is -w-. ✓ <br> Answer: no ✓ | 2 | M1 A1 | Final answer $\text{no}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | References in one walk: (5 + 1)(4 + 1) - 1 = 29. ✓ <br> One walk takes 29 × 80 = 2320 ns. ✓ <br> Answer: $116\text{ ns}$ ✓ | 3 | M1 M1 A1 | Final answer $116\text{ ns}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Augment along s, c, t by 4. ✓ <br> No more augmenting paths. The set reachable from s is b, c, d, s, a cut of capacity 11 + 4 + 3 = 18. ✓ <br> Correct method shown ✓ <br> Answer: $18$ ✓ | 4 | M1 M1 M1 A1 | Final answer $18$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | One largest matching: Cy with 1, Ben with 2, Dee with 3, Ana with 5. ✓ <br> Ana, Ben, Cy, Eli can do only jobs 1, 2, 5 between them, so at least 1 of the workers must be left out. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | There are no edges from T to S to ignore. ✓ <br> Answer: $34$ ✓ | 2 | M1 A1 | Final answer $34$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Square and multiply: 11, 28, 9, 19, 3. ✓ <br> Answer: $3$ ✓ | 2 | M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | XOR the ciphertexts. The key cancels: `01100110` is the XOR of the two messages. ✓ <br> XOR this with the first message: `01100110` XOR `00010010`. ✓ <br> Answer: $\texttt{01110100}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{01110100}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | For collisions the birthday bound gives half the digest length. For a preimage, every try matches with probability $1/2^n$. ✓ <br> Answer: $128$ ✓ | 2 | M1 A1 | Final answer $128$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Each pair of people needs one key. ✓ <br> Answer: $276$ ✓ | 2 | M1 A1 | Final answer $276$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (e) | $\varphi(n) = (p-1)(q-1)$. ✓ <br> Answer: $88$ ✓ | 2 | M1 A1 | Final answer $88$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Candidates: $2^{20}$ = 1048576. ✓ <br> Answer: $0.01049\text{ s}$ ✓ | 2 | M1 A1 | Final answer $0.01049\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Triangles: 3 × 3 = 9 edges. ✓ <br> Pairs of opposite literals in different clauses: 2. ✓ <br> Answer: $11$ ✓ | 3 | M1 M1 A1 | Final answer $11$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Edges that add both ends: (5,6), (2,4). ✓ <br> All the other edges are already covered when they are reached. ✓ <br> Answer: $\texttt{2,\ 4,\ 5,\ 6}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{2,\ 4,\ 5,\ 6}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Go through the 8 rows of the truth table and keep those that make every clause true. ✓ <br> Satisfying rows ($x_1x_2x_3$): 001, 011. ✓ <br> Answer: $2$ ✓ | 3 | M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | s = (1/S - 1/p) / (1 - 1/p) with S = 6.9 and p = 10. ✓ <br> 1/S = 0.1449 and 1/p = 0.1. ✓ <br> Answer: $4.992$ ✓ | 3 | M1 M1 A1 | Final answer $4.992$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | Speedup: 240 / 30 = 8. ✓ <br> Answer: $80$ ✓ | 2 | M1 A1 | Final answer $80$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | Parallelism is work divided by span. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | With many cores the parallel part tends to 0. ✓ <br> Answer: $4$ ✓ | 2 | M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (e) | After core 0 reads: S, S. ✓ <br> After core 0 reads: S, S. ✓ <br> Answer: $\texttt{S,\ S}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{S,\ S}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | All 2 fail with probability $(1 - 0.9)^2$ = 0.01. ✓ <br> Answer: $99$ ✓ | 2 | M1 A1 | Final answer $99$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | Time inside the server: 614 - 611 = 3 ms. ✓ <br> Answer: $18$ ✓ | 2 | M1 A1 | Final answer $18$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | c (P1 sends m2 to P3): [1, 0, 0]. ✓ <br> f (P3 receives m2): [1, 0, 2]. ✓ <br> Answer: $\texttt{1,\ 0,\ 2}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{1,\ 0,\ 2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | b (P1 sends m2 to P3): 2. ✓ <br> d (P2 does a local step): 3. ✓ <br> f (P2 receives m3): 4. ✓ <br> Answer: $\texttt{1,\ 2,\ 2,\ 3,\ 3,\ 4}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{1,\ 2,\ 2,\ 3,\ 3,\ 4}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (e) | The rule is 2f + 1. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | the inner loop reads one matrix down its columns although it is stored by rows ✓ <br> each access touches a different cache block, so spatial locality is wasted ✓ <br> the working set is larger than the cache, so blocks are evicted before they are reused ✓ <br> swapping the loop order makes the inner loop run along rows ✓ <br> working on small sub-blocks keeps the data in the cache while it is reused ✓ <br> the number of operations stays the same, but the miss rate and so the AMAT fall ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
