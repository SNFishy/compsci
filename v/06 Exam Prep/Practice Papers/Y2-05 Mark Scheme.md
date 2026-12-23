---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y2-05"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-05"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-05 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-05", "where": "ms", "marks": 80})
```

> [!ms] Y2-05 Mark Scheme · University Year 2 examination · Paper 5
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The child calculates 19 + 5 + 5 = 29. ✓ <br> The parent waits for the child to end and then calculates 19 + 4 + 5 = 28. ✓ <br> Answer: $\texttt{29,\ 28}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{29,\ 28}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Without buffering: 50000 x 300 ns = 15 ms. ✓ <br> With buffering there are 250 calls (counted as an average), which cost 0.075 ms. ✓ <br> Answer: $14.93\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $14.93\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Remove C. Now available: E, F. ✓ <br> Remove A. Now available: B. ✓ <br> Remove B. Now available: none. ✓ <br> Answer: $\texttt{D,\ C,\ E,\ F,\ A,\ B}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{D,\ C,\ E,\ F,\ A,\ B}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | The search visits F, B, A, D, C, E, backtracking when all neighbours have been visited. ✓ <br> A vertex finishes after all the vertices visited from it. ✓ <br> Answer: $\texttt{E,\ C,\ D,\ A,\ B,\ F}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{E,\ C,\ D,\ A,\ B,\ F}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | A hit costs 2 + 60 = 62 ns. ✓ <br> A miss costs 2 + 1 x 60 + 60 = 122 ns. ✓ <br> Answer: $74\text{ ns}$ ✓ | 3 | M1 M1 A1 | Final answer $74\text{ ns}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | 5: fault. 3: fault. 2: fault. 5: hit. ✓ <br> 2: hit. 5: hit. 1: fault. 4: fault, evict 3. ✓ <br> 3: fault, evict 2. 2: fault, evict 5. ✓ <br> Answer: $7$ ✓ | 4 | M1 M1 M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | T2 releases. The counter is 1. ✓ <br> T4 passes. The counter is 0. ✓ <br> Answer: $0$ ✓ | 3 | M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | There are 10 positions, and we choose 7 of them for thread 1. ✓ <br> Answer: $120$ ✓ | 2 | M1 A1 | Final answer $120$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | B reads 47. ✓ <br> B writes 47 + 11 = 58. ✓ <br> Answer: $58$ ✓ | 3 | M1 M1 A1 | Final answer $58$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | C is final at distance 1. ✓ <br> D is final at distance 7. ✓ <br> Answer: $7$ ✓ | 3 | M1 M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Through D: 9 + 12 = 21. ✓ <br> Answer: B ✓ | 2 | M1 A1 | Final answer $\text{B}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Data: 2520 - 20 = 2500 bytes. ✓ <br> Largest data per fragment: 800 - 20 = 780, rounded down to a multiple of 8, gives 776 bytes. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Host bits: 32 - 29 = 3. ✓ <br> Answer: $6$ ✓ | 2 | M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Data disks: 2. ✓ <br> Answer: $24$ ✓ | 2 | M1 A1 | Final answer $24$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | Count the 1s in each column: an odd number gives 1 and an even number gives 0. ✓ <br> Answer: $\texttt{11011101}$ ✓ | 2 | M1 A1 | Final answer $\texttt{11011101}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | Block number within the file: 883978418 // 4096 = 215815. ✓ <br> Blocks 0 to 9 are direct, 10 to 1033 are single indirect, and later ones are double indirect. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | Pointers per block: 1024 / 4 = 256. ✓ <br> Single indirect: 256 blocks. Double indirect: 256 × 256 = 65536 blocks. ✓ <br> Answer: $65{,}800$ ✓ | 3 | M1 M1 A1 | Final answer $65{,}800$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (e) | $u = 0.6$. ✓ <br> Answer: $2.5$ ✓ | 2 | M1 A1 | Final answer $2.5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | The job with deadline 14 finishes at 4, so its lateness is 0. ✓ <br> The job with deadline 17 finishes at 11, so its lateness is 0. ✓ <br> Correct method shown ✓ <br> Answer: $0$ ✓ | 4 | M1 M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | Join 14 and 18 to get 32. ✓ <br> The Huffman code needs 99 bits. ✓ <br> The fixed code needs 53 x 2 = 106 bits. ✓ <br> Correct method shown ✓ <br> Answer: $7$ ✓ | 5 | M1 M1 M1 M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | Accept (6, 10). ✓ <br> Reject (15, 20), which starts before 19. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | Timeline: A 0-1, B 2-4, C 4-6, D 6-9, C 9-14. ✓ <br> The turnaround times are A 1, B 2, C 11, D 3. ✓ <br> Correct method shown ✓ <br> Correct method shown ✓ <br> Answer: $4.25$ ✓ | 5 | M1 M1 M1 M1 A1 | Final answer $4.25$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | Each period of 8 + 0.5 = 8.5 ms has 8 ms of useful work. ✓ <br> Answer: $94.12\text{ percent}$ ✓ | 2 | M1 A1 | Final answer $94.12\text{ percent}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | Timeline: A 0-4, B 4-8, C 8-14. ✓ <br> The turnaround times are A 4, B 8, C 14. ✓ <br> Correct method shown ✓ <br> Answer: $8.667$ ✓ | 4 | M1 M1 M1 A1 | Final answer $8.667$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | Use the definition of turnaround time. ✓ <br> Answer: $17$ ✓ | 2 | M1 A1 | Final answer $17$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | Plain recursion is too slow when the same subproblems are repeated ✓ <br> Dynamic programming solves each subproblem once, so the time is the number of subproblems times the work for each ✓ <br> A greedy algorithm is faster but correct only if the greedy choice is always safe ✓ <br> For problems such as the 0/1 knapsack the choices must be compared, so dynamic programming is needed ✓ <br> Its cost is the memory for the table, and it helps little if there are too many different subproblems ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
