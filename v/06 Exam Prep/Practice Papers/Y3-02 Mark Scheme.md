---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y3-02"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y3-02"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y3-02 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y3-02", "where": "ms", "marks": 80})
```

> [!ms] Y3-02 Mark Scheme · University Year 3 examination · Paper 2
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | With many cores the parallel part tends to 0. ✓ <br> Answer: $4$ ✓ | 2 | M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Each level of the tree halves the number of values. ✓ <br> Answer: $9$ ✓ | 2 | M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Average number of tries: $2^{47}$ = 140737488355328. ✓ <br> Answer: $140.7\text{ s}$ ✓ | 2 | M1 A1 | Final answer $140.7\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Square and multiply: 2, 8, 12, 27. ✓ <br> Answer: $27$ ✓ | 2 | M1 A1 | Final answer $27$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | XOR the bits in each position: equal bits give 0 and different bits give 1. ✓ <br> Answer: $\texttt{01011001}$ ✓ | 2 | M1 A1 | Final answer $\texttt{01011001}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Divide by 2.5 billion cycles per second. ✓ <br> Answer: $4\text{ s}$ ✓ | 2 | M1 A1 | Final answer $4\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Tag: 58 // 16 = 3. ✓ <br> Answer: $10$ ✓ | 2 | M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | L2: 12 + 0.3 × 250 = 87 cycles. ✓ <br> L1: 2 + 0.08 × 87. ✓ <br> Answer: $8.96$ ✓ | 3 | M1 M1 A1 | Final answer $8.96$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Augment along s, a, t by 3. ✓ <br> Augment along s, b, t by 4. ✓ <br> No more augmenting paths. The set reachable from s is s, a cut of capacity 3 + 4 = 7. ✓ <br> Answer: $7$ ✓ | 4 | M1 M1 M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | One largest matching: Eli with 1, Ana with 2, Dee with 3, Ben with 4, Cy with 5. ✓ <br> Every worker is matched, so it cannot be larger. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | After 11: {A, B}. ✓ <br> After 11111: {B, C}. ✓ <br> Answer: $\texttt{B,\ C}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{B,\ C}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Read 0: go to 2. ✓ <br> Read 0: go to 2. ✓ <br> Answer: $\texttt{0,\ 2,\ 2,\ 1,\ 2,\ 2}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 2,\ 2,\ 1,\ 2,\ 2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Examples that fit: 00011, 00101, 00110, 01001 and so on. ✓ <br> Answer: $10$ ✓ | 2 | M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | 1 is 001. ✓ <br> Answer: $\texttt{101001001}$ ✓ | 2 | M1 A1 | Final answer $\texttt{101001001}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | Before: 100000 × 1 = 100000 microseconds per second, or 10%. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | Umask: 000111111. Clear these bits. ✓ <br> Answer: $\texttt{600}$ ✓ | 2 | M1 A1 | Final answer $\texttt{600}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | The digit is 0, which is ---. ✓ <br> Answer: no ✓ | 2 | M1 A1 | Final answer $\text{no}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | Triangles: 3 × 4 = 12 edges. ✓ <br> Pairs of opposite literals in different clauses: 7. ✓ <br> Answer: $19$ ✓ | 3 | M1 M1 A1 | Final answer $19$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | Go through the 8 rows of the truth table and keep those that make every clause true. ✓ <br> Satisfying rows ($x_1x_2x_3$): 100, 101, 110, 111. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | Number of pairs of vertices: 21 × 20 / 2 = 210. ✓ <br> Answer: $161$ ✓ | 2 | M1 A1 | Final answer $161$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | Clause 5 is false. ✓ <br> Answer: $4$ ✓ | 2 | M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | New time: 0.2 + 0.8 / 2 = 0.6 of the old time. ✓ <br> Answer: $1.667$ ✓ | 2 | M1 A1 | Final answer $1.667$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | Each level of the tree halves the number of values. ✓ <br> Answer: $11$ ✓ | 2 | M1 A1 | Final answer $11$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | After core 1 reads: I, S, S. ✓ <br> After core 0 reads: S, S, S. ✓ <br> Answer: $\texttt{S,\ S,\ S}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{S,\ S,\ S}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | S = 1 / (0.2 + 0.8 / 4). ✓ <br> Answer: $2.5$ ✓ | 2 | M1 A1 | Final answer $2.5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (e) | Total size: 24 × 4 = 96 bytes. ✓ <br> Answer: $3$ ✓ | 2 | M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | c (P1 does a local step): 1. ✓ <br> f (P1 sends m3 to P2): 3. ✓ <br> g (P3 sends m4 to P1): 4. ✓ <br> Answer: $\texttt{1,\ 2,\ 1,\ 2,\ 3,\ 3,\ 4}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{1,\ 2,\ 1,\ 2,\ 3,\ 3,\ 4}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | c (P1 does a local step): [2, 1, 0]. ✓ <br> e (P3 receives m2): [0, 2, 1]. ✓ <br> Answer: $\texttt{0,\ 2,\ 1}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 2,\ 1}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | Time inside the server: 713 - 709 = 4 ms. ✓ <br> Answer: $70$ ✓ | 2 | M1 A1 | Final answer $70$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (d) | All 2 fail with probability $(1 - 0.99)^2$ = 0.0001. ✓ <br> Answer: $99.99$ ✓ | 2 | M1 A1 | Final answer $99.99$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (e) | We need 6 ≥ 2f + 1. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | the claim amounts to solving the halting problem ✓ <br> suppose the tool exists and build a program that asks the tool about itself and does the opposite ✓ <br> whatever the tool predicts is wrong for this program, so no such tool exists ✓ <br> Rice's theorem extends this to every non-trivial property of what programs compute ✓ <br> a real tool can be correct for some programs and answer don't know for the rest ✓ <br> or it can allow false alarms or missed cases, use time limits, or restrict the language ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
