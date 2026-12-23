---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y2-13"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-13"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-13 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-13", "where": "ms", "marks": 80})
```

> [!ms] Y2-13 Mark Scheme · University Year 2 examination · Paper 13
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Two vertices are in the same component if each can reach the other. ✓ <br> The components are {A, C, F}, {B}, {D}, {E}. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Add CF (9). ✓ <br> Reject DF (19), because it makes a cycle. ✓ <br> Add BE (23). ✓ <br> Answer: $66$ ✓ | 4 | M1 M1 M1 A1 | Final answer $66$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Up to the loss, each ACK rises by 200. ✓ <br> After the loss the receiver still wants byte 5901, so it repeats that number. ✓ <br> Answer: $\texttt{5701,\ 5901,\ 5901,\ 5901}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{5701,\ 5901,\ 5901,\ 5901}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Bits in flight: 200 × 1000000 × 0.15 = 30000000 bits. ✓ <br> Answer: $3{,}750{,}000$ ✓ | 2 | M1 A1 | Final answer $3{,}750{,}000$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | Window in bits: 32000 × 8 = 256000. ✓ <br> Per round trip: 256000 / 0.02 s = 12.8 Mbit/s. ✓ <br> Answer: $10\text{ Mbit/s}$ ✓ | 3 | M1 M1 A1 | Final answer $10\text{ Mbit/s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | 2176 divided by 256 is 8 remainder 128, so it is page 8 with offset 128. ✓ <br> The frame starts at 18 x 256 = 4608. ✓ <br> Answer: $4{,}736$ ✓ | 3 | M1 M1 A1 | Final answer $4{,}736$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The page number is 7 and the offset is 0xFC1. ✓ <br> Page 7 is in frame 0x1. ✓ <br> Answer: $\texttt{1FC1}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{1FC1}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Faults add 4000000 / 100000 = 40 ns on average. ✓ <br> The rest add (1 - 1/100000) x 100, which is about 100 ns. ✓ <br> Answer: $140\text{ ns}$ ✓ | 3 | M1 M1 A1 | Final answer $140\text{ ns}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Block number within the file: 33306 // 4096 = 8. ✓ <br> Blocks 0 to 11 are direct, 12 to 1035 are single indirect, and later ones are double indirect. ✓ <br> Answer: $1$ ✓ | 3 | M1 M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | $u = 0.8$. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | The entry for 23 is 4. ✓ <br> Answer: $\texttt{10,\ 9,\ 3,\ 7,\ 23,\ 4}$ ✓ | 2 | M1 A1 | Final answer $\texttt{10,\ 9,\ 3,\ 7,\ 23,\ 4}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Data disks: 10. ✓ <br> Answer: $100$ ✓ | 2 | M1 A1 | Final answer $100$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Through C: 4 + 10 = 14. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | 10 host bits give 1022 hosts, which is enough. ✓ <br> Answer: $22$ ✓ | 2 | M1 A1 | Final answer $22$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Data: 4000 - 20 = 3980 bytes. ✓ <br> Largest data per fragment: 1200 - 20 = 1180, rounded down to a multiple of 8, gives 1176 bytes. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | The longest matching prefix is /8. ✓ <br> Answer: D ✓ | 2 | M1 A1 | Final answer $\text{D}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | The other 9 processes run for 9 x 5 = 45 ms. ✓ <br> There are 10 switches, which take 10 x 0.5 = 5 ms. ✓ <br> Answer: $50\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $50\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | Timeline: A 0-2, B 2-3, C 3-5, B 5-9, D 9-18. ✓ <br> The turnaround times are A 2, B 7, C 2, D 10. ✓ <br> Correct method shown ✓ <br> Correct method shown ✓ <br> Answer: $5.25$ ✓ | 5 | M1 M1 M1 M1 A1 | Final answer $5.25$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | Use the definition of turnaround time. ✓ <br> Answer: $10$ ✓ | 2 | M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | Let B(i) be the best sum from the first i numbers. Then B(i) = max(B(i-1), B(i-2) + number i). ✓ <br> B(0) to B(8) are 0, 18, 18, 32, 32, 40, 44, 46, 56. ✓ <br> Answer: $56$ ✓ | 3 | M1 M1 A1 | Final answer $56$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | Row r: 1, 1, 2, 3, 4, 5. ✓ <br> Row i: 3, 3, 2, 2, 3, 4. ✓ <br> Row n: 4, 4, 3, 3, 3, 4. ✓ <br> Answer: $4$ ✓ | 4 | M1 M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | After item 2, the best values for capacities 0 to 6 are 0, 10, 10, 10, 10, 10, 10. ✓ <br> After item 4, the best values for capacities 0 to 6 are 0, 10, 10, 20, 30, 30, 30. ✓ <br> Correct method shown ✓ <br> Answer: $30$ ✓ | 4 | M1 M1 M1 A1 | Final answer $30$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | Take items in decreasing order of value per kilogram: C 8, A 6, B 3. ✓ <br> Take 12 kg of C, worth 96. ✓ <br> Take 3 kg of A, worth 18. ✓ <br> Answer: $114$ ✓ | 4 | M1 M1 M1 A1 | Final answer $114$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | The job with deadline 14 finishes at 4, so its lateness is 0. ✓ <br> The job with deadline 16 finishes at 8, so its lateness is 0. ✓ <br> The job with deadline 19 finishes at 16, so its lateness is 0. ✓ <br> Answer: $0$ ✓ | 4 | M1 M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | Join 18 and 23 to get 41. ✓ <br> Join 41 and 53 to get 94. ✓ <br> Correct method shown ✓ <br> Answer: $212$ ✓ | 4 | M1 M1 M1 A1 | Final answer $212$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | Plain recursion is too slow when the same subproblems are repeated ✓ <br> Dynamic programming solves each subproblem once, so the time is the number of subproblems times the work for each ✓ <br> A greedy algorithm is faster but correct only if the greedy choice is always safe ✓ <br> For problems such as the 0/1 knapsack the choices must be compared, so dynamic programming is needed ✓ <br> Its cost is the memory for the table, and it helps little if there are too many different subproblems ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
