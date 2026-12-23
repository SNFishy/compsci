---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y2-11"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-11"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-11 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-11", "where": "ms", "marks": 80})
```

> [!ms] Y2-11 Mark Scheme · University Year 2 examination · Paper 11
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Follow the waits from each thread and look for a cycle. ✓ <br> The cycle contains T3, T5. ✓ <br> Answer: $2$ ✓ | 3 | M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | If both read 27 and A writes last, x is 27 + 29 = 56. ✓ <br> If both read 27 and B writes last, x is 27 + 11 = 38. ✓ <br> Answer: $\texttt{38,\ 56,\ 67}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{38,\ 56,\ 67}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | The job with deadline 7 finishes at 3, so its lateness is 0. ✓ <br> The job with deadline 11 finishes at 9, so its lateness is 0. ✓ <br> Correct method shown ✓ <br> Answer: $0$ ✓ | 4 | M1 M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Take 2 kg of B, worth 24. ✓ <br> Take 8 kg of C, worth 40. ✓ <br> Correct method shown ✓ <br> Answer: $100$ ✓ | 4 | M1 M1 M1 A1 | Final answer $100$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Next estimate = alpha x last burst + (1 - alpha) x last estimate. ✓ <br> 0.8 x 16 + 0.2 x 8 = 14.4. ✓ <br> Answer: $21.28\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $21.28\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Each period of 20 + 0.2 = 20.2 ms has 20 ms of useful work. ✓ <br> Answer: $99.01\text{ percent}$ ✓ | 2 | M1 A1 | Final answer $99.01\text{ percent}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Timeline: A 0-2, B 4-5, C 5-12, B 12-20, D 20-28. ✓ <br> The turnaround times are A 2, B 16, C 7, D 22. ✓ <br> Correct method shown ✓ <br> Correct method shown ✓ <br> Answer: $11.75$ ✓ | 5 | M1 M1 M1 M1 A1 | Final answer $11.75$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Divide: 749026 / 512 = 1462.941. ✓ <br> Answer: $1{,}463$ ✓ | 2 | M1 A1 | Final answer $1{,}463$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | The exit codes are 1, 5, 9, 13. ✓ <br> The parent collects each code once, in any order. ✓ <br> Answer: $28$ ✓ | 3 | M1 M1 A1 | Final answer $28$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Without buffering: 52000 x 200 ns = 10.4 ms. ✓ <br> With buffering there are 5200 calls (counted as an average), which cost 1.04 ms. ✓ <br> Answer: $9.36\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $9.36\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Count all the processes first. ✓ <br> Only the original process goes on to the next fork, so 5 children are made: 5 + 1 = 6. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Window in bits: 8000 × 8 = 64000. ✓ <br> Per round trip: 64000 / 0.2 s = 0.32 Mbit/s. ✓ <br> Answer: $0.32\text{ Mbit/s}$ ✓ | 3 | M1 M1 A1 | Final answer $0.32\text{ Mbit/s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | RTTVAR = 0.75 × 8 + 0.25 × 60 = 21 ms. ✓ <br> SRTT = 0.875 × 200 + 0.125 × 140 = 192.5 ms. ✓ <br> Answer: $276.5\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $276.5\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Sending time: 12000 / 2000000 s = 6 ms. ✓ <br> U = 4 × 6 / (30 + 6). ✓ <br> Answer: $66.67$ ✓ | 3 | M1 M1 A1 | Final answer $66.67$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Up to the loss: 1, 2, 4, 8, 9, 10. ✓ <br> The new `ssthresh` is 10 / 2 = 5, and `cwnd` becomes 1. ✓ <br> After the loss: 1, 2, 4, 5. ✓ <br> Answer: $\texttt{1,\ 2,\ 4,\ 8,\ 9,\ 10,\ 1,\ 2,\ 4,\ 5}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{1,\ 2,\ 4,\ 8,\ 9,\ 10,\ 1,\ 2,\ 4,\ 5}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Add DE (3). ✓ <br> Add BD (13). ✓ <br> Add AC (18). ✓ <br> Answer: $56$ ✓ | 4 | M1 M1 M1 A1 | Final answer $56$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | Remove D. Now available: E, F. ✓ <br> Remove F. Now available: G. ✓ <br> Remove A. Now available: none. ✓ <br> Answer: $\texttt{B,\ D,\ E,\ C,\ F,\ G,\ A}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{B,\ D,\ E,\ C,\ F,\ G,\ A}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | Two vertices are in the same component if each can reach the other. ✓ <br> The components are {A}, {B, D, F}, {C}, {E}, {G}. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | The route through 2 costs 6 + 6 = 12. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | 1159 divided by 128 is 9 remainder 7, so it is page 9 with offset 7. ✓ <br> The frame starts at 17 x 128 = 2176. ✓ <br> Answer: $2{,}183$ ✓ | 3 | M1 M1 A1 | Final answer $2{,}183$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | The reach is the number of entries times the page size. ✓ <br> Answer: $768$ ✓ | 2 | M1 A1 | Final answer $768$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | In binary: 000010101 110000100 100011001 100111101001. ✓ <br> The level 1 index is 000010101. ✓ <br> Answer: $21$ ✓ | 3 | M1 M1 A1 | Final answer $21$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | Faults add 5000000 / 100000 = 50 ns on average. ✓ <br> The rest add (1 - 1/100000) x 50, which is about 50 ns. ✓ <br> Answer: $100\text{ ns}$ ✓ | 3 | M1 M1 A1 | Final answer $100\text{ ns}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (e) | The offset is the remainder when the address is divided by 100. ✓ <br> Answer: $83$ ✓ | 2 | M1 A1 | Final answer $83$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | Each process has its own address space, so processes are protected from each other ✓ <br> Programs can be larger than physical memory because pages are loaded on demand ✓ <br> Pages can go in any frame, so there is no external fragmentation ✓ <br> Frames can be shared, which makes shared libraries and fork cheap ✓ <br> Every access needs a translation, so a TLB is required and misses cost time ✓ <br> Page tables use memory, and too little physical memory leads to thrashing ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
