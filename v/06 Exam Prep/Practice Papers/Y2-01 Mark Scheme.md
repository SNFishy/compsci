---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y2-01"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-01"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-01 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-01", "where": "ms", "marks": 80})
```

> [!ms] Y2-01 Mark Scheme · University Year 2 examination · Paper 1
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The page number is 2 and the offset is 0x7B7. ✓ <br> Page 2 is in frame 0x9. ✓ <br> Answer: $\texttt{97B7}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{97B7}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Take 6 kg of C, worth 72. ✓ <br> Take 8 kg of A, worth 24. ✓ <br> Correct method shown ✓ <br> Answer: $136$ ✓ | 4 | M1 M1 M1 A1 | Final answer $136$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | The coins are 13, 1, 1, 1, 1, 1, 1, 1, 1, 1. ✓ <br> Answer: $10$ ✓ | 2 | M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Data: 3520 - 20 = 3500 bytes. ✓ <br> Largest data per fragment: 1000 - 20 = 980, rounded down to a multiple of 8, gives 976 bytes. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | 6 host bits give 62 hosts, which is enough. ✓ <br> Answer: $26$ ✓ | 2 | M1 A1 | Final answer $26$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | The longest matching prefix is /8. ✓ <br> Answer: F ✓ | 2 | M1 A1 | Final answer $\text{F}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Request 1: p = 0, so B(1) = max(0, 8 + 0) = 8. ✓ <br> Request 3: p = 2, so B(3) = max(10, 10 + 10) = 20. ✓ <br> Request 4: p = 2, so B(4) = max(20, 3 + 10) = 20. ✓ <br> Answer: $20$ ✓ | 4 | M1 M1 M1 A1 | Final answer $20$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Let B(i) be the best sum from the first i numbers. Then B(i) = max(B(i-1), B(i-2) + number i). ✓ <br> B(0) to B(8) are 0, 16, 16, 29, 29, 46, 46, 62, 62. ✓ <br> Answer: $62$ ✓ | 3 | M1 M1 A1 | Final answer $62$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Up to the loss: 1, 2, 4, 5, 6, 7, 8. ✓ <br> The new `ssthresh` is 8 / 2 = 4, and `cwnd` becomes 1. ✓ <br> After the loss: 1, 2, 4, 5. ✓ <br> Answer: $\texttt{1,\ 2,\ 4,\ 5,\ 6,\ 7,\ 8,\ 1,\ 2,\ 4,\ 5}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{1,\ 2,\ 4,\ 5,\ 6,\ 7,\ 8,\ 1,\ 2,\ 4,\ 5}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | RTTVAR = 0.75 × 10 + 0.25 × 20 = 12.5 ms. ✓ <br> SRTT = 0.875 × 160 + 0.125 × 180 = 162.5 ms. ✓ <br> Answer: $212.5\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $212.5\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | The search visits C, A, B, E, D, G, F, backtracking when all neighbours have been visited. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{C,\ A,\ B,\ E,\ D,\ G,\ F}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{C,\ A,\ B,\ E,\ D,\ G,\ F}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | The route through 2 costs 1 + 11 = 12. ✓ <br> Answer: $7$ ✓ | 2 | M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | Start with 0 at S and infinity elsewhere, and relax the edges in the given order in each round. ✓ <br> After round 1: S 0, A 11, B 12, C 3, D 5. ✓ <br> After round 2: S 0, A 11, B 9, C 3, D 5. ✓ <br> Answer: $\texttt{11,\ 9,\ 3,\ 5}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{11,\ 9,\ 3,\ 5}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | Timeline: A 0-1, B 1-2, C 2-3, A 3-4, B 4-5, C 5-6, A 6-7, B 7-8, C 8-9, A 9-10, B 10-11, C 11-12, A 12-13, B 13-14, C 14-15, A 15-16, B 16-17, C 17-18, A 18-19, B 19-20, C 20-21, B 21-22, C 22-23. ✓ <br> The waiting times are A 12, B 14, C 15. ✓ <br> Correct method shown ✓ <br> Correct method shown ✓ <br> Answer: $13.67$ ✓ | 5 | M1 M1 M1 M1 A1 | Final answer $13.67$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | The other 11 processes run for 11 x 5 = 55 ms. ✓ <br> There are 12 switches, which take 12 x 0.1 = 1.2 ms. ✓ <br> Answer: $56.2\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $56.2\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | 0.25 x 6 + 0.75 x 16 = 13.5. ✓ <br> 0.25 x 22 + 0.75 x 13.5 = 15.625. ✓ <br> Answer: $15.47\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $15.47\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | The worst case is that every thread holds 1 and waits for one more. ✓ <br> That uses 7 x 1 = 7 resources. ✓ <br> Answer: $8$ ✓ | 3 | M1 M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | A writes 14 + 7 = 21. ✓ <br> B writes 21 + 20 = 41. ✓ <br> Answer: $41$ ✓ | 3 | M1 M1 A1 | Final answer $41$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | The counter is 0, so T4 waits. ✓ <br> T2 releases and wakes T3. The counter stays at 0. ✓ <br> Answer: $0$ ✓ | 3 | M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | There are 11 positions, and we choose 6 of them for thread 1. ✓ <br> Answer: $462$ ✓ | 2 | M1 A1 | Final answer $462$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | One period is 200 + 4 = 204 microseconds. ✓ <br> Answer: $1.961\text{ percent}$ ✓ | 2 | M1 A1 | Final answer $1.961\text{ percent}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | The child calculates 20 * 5 + 1 = 101. ✓ <br> The parent waits for the child to end and then calculates 20 + 9 + 1 = 30. ✓ <br> Answer: $\texttt{101,\ 30}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{101,\ 30}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | Count all the processes first. ✓ <br> The loop gives 8 processes. Each one then forks: the parent goes straight to the print and the child becomes 2^3 = 8 processes. The total is 8 x (1 + 8) = 72. ✓ <br> Answer: $71$ ✓ | 3 | M1 M1 A1 | Final answer $71$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (d) | The exit codes are 7, 11, 15, 19, 23. ✓ <br> The parent collects each code once, in any order. ✓ <br> Answer: $75$ ✓ | 3 | M1 M1 A1 | Final answer $75$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (e) | Divide: 39384 / 512 = 76.92188. ✓ <br> Answer: $77$ ✓ | 2 | M1 A1 | Final answer $77$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | FCFS is simple with few context switches ✓ <br> Under FCFS a long report delays all the interactive requests behind it ✓ <br> Round robin gives every request a quick first turn and is fair ✓ <br> Round robin makes no difference between short requests and long reports, so requests slow down when there are many reports ✓ <br> A multi-level feedback queue keeps interactive requests at high priority and lets reports sink to low priority ✓ <br> It needs a priority boost and careful tuning so that the reports do not starve ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
