---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y2-02"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-02"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-02 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-02", "where": "ms", "marks": 80})
```

> [!ms] Y2-02 Mark Scheme · University Year 2 examination · Paper 2
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The entry for 13 is 17. ✓ <br> Answer: $\texttt{16,\ 8,\ 13,\ 17}$ ✓ | 2 | M1 A1 | Final answer $\texttt{16,\ 8,\ 13,\ 17}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | `001010` XOR `001001` = `000011`. ✓ <br> Answer: $\texttt{110111}$ ✓ | 2 | M1 A1 | Final answer $\texttt{110111}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | One revolution takes 60000 / 7200 = 8.333 ms, so the average rotational delay is 4.167 ms. ✓ <br> Transfer: 500000 / 250000000 s = 2 ms. ✓ <br> Answer: $11.17\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $11.17\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | After item 2, the best values for capacities 0 to 8 are 0, 6, 6, 9, 9, 9, 9, 9, 9. ✓ <br> After item 4, the best values for capacities 0 to 8 are 0, 6, 6, 9, 9, 9, 13, 13, 16. ✓ <br> Correct method shown ✓ <br> Answer: $16$ ✓ | 4 | M1 M1 M1 A1 | Final answer $16$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Let F(a) be the fewest coins for amount a, with F(0) = 0. ✓ <br> F(a) = 1 + the smallest of F(a - c) over the coins c. ✓ <br> F(0) to F(9) are 0, 1, 2, 1, 2, 3, 2, 3, 1, 2. ✓ <br> Answer: $2$ ✓ | 4 | M1 M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | 200 x 5 = 1000 microseconds per second. ✓ <br> Answer: $1\text{ ms}$ ✓ | 2 | M1 A1 | Final answer $1\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The child calculates 9 - 4 + 2 = 7. ✓ <br> The parent waits for the child to end and then calculates 9 + 8 + 2 = 19. ✓ <br> Answer: $\texttt{7,\ 19}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{7,\ 19}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Without buffering: 66000 x 200 ns = 13.2 ms. ✓ <br> With buffering there are 660 calls (counted as an average), which cost 0.132 ms. ✓ <br> Answer: $13.07\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $13.07\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Take items in decreasing order of value per kilogram: C 13, A 12, D 7, B 5. ✓ <br> Take 8 kg of C, worth 104. ✓ <br> Correct method shown ✓ <br> Answer: $104$ ✓ | 4 | M1 M1 M1 A1 | Final answer $104$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | The job with deadline 5 finishes at 4, so its lateness is 0. ✓ <br> The job with deadline 9 finishes at 14, so its lateness is 5. ✓ <br> The job with deadline 16 finishes at 24, so its lateness is 8. ✓ <br> Answer: $8$ ✓ | 4 | M1 M1 M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Data: 3300 - 20 = 3280 bytes. ✓ <br> Largest data per fragment: 1500 - 20 = 1480, rounded down to a multiple of 8, gives 1480 bytes. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Through D: 4 + 1 = 5. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | The multiple of 128 at or below 110 is 0, so the network is 192.168.190.0. ✓ <br> Answer: $\texttt{192.168.190.0}$ ✓ | 2 | M1 A1 | Final answer $\texttt{192.168.190.0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | The longest matching prefix is /8. ✓ <br> Answer: B ✓ | 2 | M1 A1 | Final answer $\text{B}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Start with 0 at S and infinity elsewhere, and relax the edges in the given order in each round. ✓ <br> After round 1: S 0, A 7, B infinity, C 5, D 6. ✓ <br> After round 2: S 0, A 7, B 4, C 5, D 6. ✓ <br> Answer: $\texttt{7,\ 4,\ 5,\ 6}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{7,\ 4,\ 5,\ 6}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | The route through 1 costs 4 + 5 = 9. ✓ <br> Answer: $9$ ✓ | 2 | M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | Distance 1: A, D. ✓ <br> Distance 2: C, G, E, F. ✓ <br> Answer: $2$ ✓ | 3 | M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | The worst case is that every thread holds 3 and waits for one more. ✓ <br> That uses 8 x 3 = 24 resources. ✓ <br> Answer: $25$ ✓ | 3 | M1 M1 A1 | Final answer $25$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | get: the buffer holds 1. ✓ <br> put: the buffer is full, so this producer waits. ✓ <br> Answer: $2$ ✓ | 3 | M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | T2 passes. The counter is 1. ✓ <br> The counter is 0, so T5 waits. ✓ <br> Answer: $2$ ✓ | 3 | M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | T3 passes. The counter is 0. ✓ <br> T4 passes. The counter is 1. ✓ <br> Answer: $1$ ✓ | 3 | M1 M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | Sending time: 4000 / 5000000 s = 0.8 ms. ✓ <br> U = 8 × 0.8 / (10 + 0.8). ✓ <br> Answer: $59.26$ ✓ | 3 | M1 M1 A1 | Final answer $59.26$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | Window in bits: 32000 × 8 = 256000. ✓ <br> Per round trip: 256000 / 0.01 s = 25.6 Mbit/s. ✓ <br> Answer: $25.6\text{ Mbit/s}$ ✓ | 3 | M1 M1 A1 | Final answer $25.6\text{ Mbit/s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | Data bytes: 500 = 500. ✓ <br> Answer: $6{,}362$ ✓ | 2 | M1 A1 | Final answer $6{,}362$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | RTTVAR = 0.75 × 4 + 0.25 × 8 = 5 ms. ✓ <br> SRTT = 0.875 × 160 + 0.125 × 152 = 159 ms. ✓ <br> Answer: $179\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $179\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (e) | Bits in flight: 1000 × 1000000 × 0.15 = 150000000 bits. ✓ <br> Answer: $18{,}750{,}000$ ✓ | 2 | M1 A1 | Final answer $18{,}750{,}000$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | Each process has its own address space, so processes are protected from each other ✓ <br> Programs can be larger than physical memory because pages are loaded on demand ✓ <br> Pages can go in any frame, so there is no external fragmentation ✓ <br> Frames can be shared, which makes shared libraries and fork cheap ✓ <br> Every access needs a translation, so a TLB is required and misses cost time ✓ <br> Page tables use memory, and too little physical memory leads to thrashing ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
