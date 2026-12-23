---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y3-09"
type: "markscheme"
tags: ["oc/markscheme"]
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
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y3-09 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y3-09", "where": "ms", "marks": 80})
```

> [!ms] Y3-09 Mark Scheme · University Year 3 examination · Paper 9
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Go through the 8 rows of the truth table and keep those that make every clause true. ✓ <br> Satisfying rows ($x_1x_2x_3$): 100, 101, 110, 111. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | The complement of a vertex cover is an independent set. ✓ <br> Answer: $12$ ✓ | 2 | M1 A1 | Final answer $12$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | Candidates: $2^{24}$ = 16777216. ✓ <br> Answer: $0.1678\text{ s}$ ✓ | 2 | M1 A1 | Final answer $0.1678\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Each new person needs a key with each of the 37 others: 2 × 37 = 74. ✓ <br> The new people also need keys between themselves: 2 × 1 / 2 = 1. ✓ <br> Answer: $75$ ✓ | 3 | M1 M1 A1 | Final answer $75$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | $m = c^d \bmod n = 75^{147} \bmod 253$. ✓ <br> Square and multiply, reducing each time: 75, 59, 192, 16, 3, 9, 3, 169. ✓ <br> Answer: $169$ ✓ | 3 | M1 M1 A1 | Final answer $169$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | XOR the ciphertexts. The key cancels: `10000110` is the XOR of the two messages. ✓ <br> XOR this with the first message: `10000110` XOR `10110000`. ✓ <br> Answer: $\texttt{00110110}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{00110110}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Each level of the tree halves the number of values. ✓ <br> Answer: $11$ ✓ | 2 | M1 A1 | Final answer $11$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Element 19 starts at byte 152, in block 4. ✓ <br> Answer: yes ✓ | 2 | M1 A1 | Final answer $\text{yes}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | s = (1/S - 1/p) / (1 - 1/p) with S = 16.16 and p = 80. ✓ <br> 1/S = 0.06188 and 1/p = 0.0125. ✓ <br> Answer: $5.001$ ✓ | 3 | M1 M1 A1 | Final answer $5.001$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | With many cores the parallel part tends to 0. ✓ <br> Answer: $3.333$ ✓ | 2 | M1 A1 | Final answer $3.333$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (e) | Speedup: 90 / 30 = 3. ✓ <br> Answer: $75$ ✓ | 2 | M1 A1 | Final answer $75$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | b (P2 receives m1): [1, 1, 0]. ✓ <br> d (P2 receives m2): [2, 2, 0]. ✓ <br> Answer: $\texttt{2,\ 2,\ 0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{2,\ 2,\ 0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | b (P1 does a local step): 1. ✓ <br> d (P2 receives m1): 3. ✓ <br> f (P1 receives m2): 5. ✓ <br> Answer: $\texttt{1,\ 1,\ 2,\ 3,\ 4,\ 5}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{1,\ 1,\ 2,\ 3,\ 4,\ 5}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | The rule is 3f + 1. ✓ <br> Answer: $16$ ✓ | 2 | M1 A1 | Final answer $16$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Reads need 1 working copies and writes need 5. ✓ <br> Answer: $0$ ✓ | 2 | M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Examples that fit: 001, 010, 011, 100 and so on. ✓ <br> Answer: $7$ ✓ | 2 | M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Read 1: go to 1. ✓ <br> Read 0: go to 3. ✓ <br> Answer: $\texttt{0,\ 0,\ 3,\ 1,\ 0,\ 0,\ 3}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 0,\ 3,\ 1,\ 0,\ 0,\ 3}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | On bit b, state r goes to (2r + b) mod 6. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{0,\ 1,\ 2,\ 4,\ 3,\ 1,\ 2,\ 5,\ 5}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 1,\ 2,\ 4,\ 3,\ 1,\ 2,\ 5,\ 5}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | After 00: {A, C}. ✓ <br> After 0010: {B, C}. ✓ <br> Answer: $\texttt{B,\ C}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{B,\ C}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | The maximum flow is 21. ✓ <br> In the final residual graph, find every vertex that can be reached from s. ✓ <br> Answer: $\texttt{b,\ c,\ s}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{b,\ c,\ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | Edges from T to S are not counted: b to d. ✓ <br> Answer: $40$ ✓ | 2 | M1 A1 | Final answer $40$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | For forward edges the residual capacity is capacity minus flow. ✓ <br> Residuals along the path: 2, 4, 6, 8. ✓ <br> Answer: $2$ ✓ | 3 | M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | Augment along s, a, t by 3. ✓ <br> Augment along s, b, t by 8. ✓ <br> No more augmenting paths. The set reachable from s is a, b, s, a cut of capacity 3 + 8 = 11. ✓ <br> Answer: $11$ ✓ | 4 | M1 M1 M1 A1 | Final answer $11$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | Instruction 3 waits 1 cycle for a register. ✓ <br> Correct method shown ✓ <br> Answer: $1$ ✓ | 3 | M1 M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | Tag: 138 // 4 = 34. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | Predictions: N, T, T, T, T, T, T, N. ✓ <br> Outcomes: T, T, T, T, T, T, N, T. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | Sets: 4096 / (64 × 4) = 16 = $2^{4}$, so the index has 4 bits. ✓ <br> Tag: 32 - 4 - 6 = 22 bits. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (e) | Divide by 1 billion cycles per second. ✓ <br> Answer: $1.5\text{ s}$ ✓ | 2 | M1 A1 | Final answer $1.5\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | the claim amounts to solving the halting problem ✓ <br> suppose the tool exists and build a program that asks the tool about itself and does the opposite ✓ <br> whatever the tool predicts is wrong for this program, so no such tool exists ✓ <br> Rice's theorem extends this to every non-trivial property of what programs compute ✓ <br> a real tool can be correct for some programs and answer don't know for the rest ✓ <br> or it can allow false alarms or missed cases, use time limits, or restrict the language ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
