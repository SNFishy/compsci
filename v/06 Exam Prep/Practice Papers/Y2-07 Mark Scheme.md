---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y2-07"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-07"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-07 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-07", "where": "ms", "marks": 80})
```

> [!ms] Y2-07 Mark Scheme · University Year 2 examination · Paper 7
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Accept (4, 9). ✓ <br> Accept (14, 15). ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | The search visits E, A, B, C, D, F, G, backtracking when all neighbours have been visited. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{E,\ A,\ B,\ C,\ D,\ F,\ G}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{E,\ A,\ B,\ C,\ D,\ F,\ G}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Remove E. Now available: D, F. ✓ <br> Remove A. Now available: C. ✓ <br> Remove C. Now available: none. ✓ <br> Answer: $\texttt{B,\ E,\ D,\ F,\ A,\ C}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{B,\ E,\ D,\ F,\ A,\ C}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Timeline: A 0-1, B 1-2, C 2-5, A 5-9, D 9-18. ✓ <br> The turnaround times are A 9, B 1, C 3, D 12. ✓ <br> Correct method shown ✓ <br> Correct method shown ✓ <br> Answer: $6.25$ ✓ | 5 | M1 M1 M1 M1 A1 | Final answer $6.25$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Use the definition of waiting time. ✓ <br> Answer: $10$ ✓ | 2 | M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | One revolution takes 60000 / 15000 = 4 ms, so the average rotational delay is 2 ms. ✓ <br> Transfer: 500000 / 160000000 s = 3.125 ms. ✓ <br> Answer: $9.125\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $9.125\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Written to flash: 400 + 120 = 520 GB. ✓ <br> Answer: $1.3$ ✓ | 2 | M1 A1 | Final answer $1.3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Pointers per block: 8192 / 8 = 1024. ✓ <br> Single indirect: 1024 blocks. ✓ <br> Answer: $1{,}038$ ✓ | 3 | M1 M1 A1 | Final answer $1{,}038$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Up to the loss: 1, 2, 4, 8, 16, 17, 18. ✓ <br> The new `ssthresh` is 18 / 2 = 9, and `cwnd` becomes 9. ✓ <br> After the loss: 9, 10, 11, 12. ✓ <br> Answer: $\texttt{1,\ 2,\ 4,\ 8,\ 16,\ 17,\ 18,\ 9,\ 10,\ 11,\ 12}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{1,\ 2,\ 4,\ 8,\ 16,\ 17,\ 18,\ 9,\ 10,\ 11,\ 12}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | RTTVAR = 0.75 × 20 + 0.25 × 120 = 45 ms. ✓ <br> SRTT = 0.875 × 120 + 0.125 × 240 = 135 ms. ✓ <br> Answer: $315\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $315\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Bits in flight: 1000 × 1000000 × 0.15 = 150000000 bits. ✓ <br> Answer: $18{,}750{,}000$ ✓ | 2 | M1 A1 | Final answer $18{,}750{,}000$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | The exit codes are 3, 9, 15. ✓ <br> The parent collects each code once, in any order. ✓ <br> Answer: $27$ ✓ | 3 | M1 M1 A1 | Final answer $27$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | The child calculates 13 - 7 + 3 = 9. ✓ <br> The parent waits for the child to end and then calculates 13 + 4 + 3 = 20. ✓ <br> Answer: $\texttt{9,\ 20}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{9,\ 20}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | Count all the processes first. ✓ <br> The loop gives 32 processes. Each one then forks: the parent goes straight to the print and the child becomes 2^1 = 2 processes. The total is 32 x (1 + 2) = 96. ✓ <br> Answer: $95$ ✓ | 3 | M1 M1 A1 | Final answer $95$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | The page number is 5 and the offset is 0x562. ✓ <br> Page 5 is in frame 0x2. ✓ <br> Answer: $\texttt{2562}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{2562}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | Faults add 4000000 / 200000 = 20 ns on average. ✓ <br> The rest add (1 - 1/200000) x 80, which is about 80 ns. ✓ <br> Answer: $100\text{ ns}$ ✓ | 3 | M1 M1 A1 | Final answer $100\text{ ns}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | In binary: 000010110 001001110 010001110 000011000101. ✓ <br> The level 2 index is 001001110. ✓ <br> Answer: $78$ ✓ | 3 | M1 M1 A1 | Final answer $78$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | Let F(a) be the fewest coins for amount a, with F(0) = 0. ✓ <br> F(a) = 1 + the smallest of F(a - c) over the coins c. ✓ <br> F(0) to F(16) are 0, 1, 2, 1, 2, 1, 2, 3, 2, 3, 2, 3, 4, 3, 4, 3, 4. ✓ <br> Answer: $4$ ✓ | 4 | M1 M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | Row C: 0, 0, 1, 1, 1, 1, 1. ✓ <br> Row D: 1, 1, 1, 1, 2, 3, 3. ✓ <br> Row D: 1, 1, 1, 1, 2, 3, 4. ✓ <br> Answer: $4$ ✓ | 4 | M1 M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | Let B(i) be the best sum from the first i numbers. Then B(i) = max(B(i-1), B(i-2) + number i). ✓ <br> B(0) to B(6) are 0, 16, 16, 33, 33, 39, 46. ✓ <br> Answer: $46$ ✓ | 3 | M1 M1 A1 | Final answer $46$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | Follow the waits from each thread and look for a cycle. ✓ <br> The cycle contains T2, T4. ✓ <br> Answer: $2$ ✓ | 3 | M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | The counter is 0, so T4 waits. ✓ <br> T2 releases. The counter is 3. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | If both read 20 and A writes last, x is 20 + 22 = 42. ✓ <br> If both read 20 and B writes last, x is 20 + 3 = 23. ✓ <br> Answer: $45$ ✓ | 3 | M1 M1 A1 | Final answer $45$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (d) | There are 7 positions, and we choose 5 of them for thread 1. ✓ <br> Answer: $21$ ✓ | 2 | M1 A1 | Final answer $21$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | RAID 0 is fastest and uses all the capacity but loses everything if one disk fails ✓ <br> so RAID 0 is unsuitable for data that matters ✓ <br> RAID 5 survives one failure and gives N minus 1 disks of capacity ✓ <br> but each small write costs four disk operations in RAID 5 ✓ <br> RAID 1 survives a failure and needs only two writes per small write, at the cost of half the capacity ✓ <br> RAID 1 is therefore the best fit, and backups are still needed whichever level is chosen ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
