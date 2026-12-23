---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y2-09"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-09"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-09 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-09", "where": "ms", "marks": 80})
```

> [!ms] Y2-09 Mark Scheme · University Year 2 examination · Paper 9
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Through D: 2 + 4 = 6. ✓ <br> Answer: C ✓ | 2 | M1 A1 | Final answer $\text{C}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | The multiple of 64 at or below 13 is 0, so the network is 192.168.195.0. ✓ <br> Answer: $\texttt{192.168.195.0}$ ✓ | 2 | M1 A1 | Final answer $\texttt{192.168.195.0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | 7 host bits give 126 hosts, which is enough. ✓ <br> Answer: $25$ ✓ | 2 | M1 A1 | Final answer $25$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | put: the buffer is full, so this producer waits. ✓ <br> put: the buffer is full, so this producer waits. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | The counter is 0, so T5 waits. ✓ <br> The counter is 0, so T7 waits. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | There are 5 positions, and we choose 3 of them for thread 1. ✓ <br> Answer: $10$ ✓ | 2 | M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Without buffering: 22000 x 100 ns = 2.2 ms. ✓ <br> With buffering there are 220 calls (counted as an average), which cost 0.022 ms. ✓ <br> Answer: $2.178\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $2.178\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Count all the processes first. ✓ <br> The loop gives 8 processes. Each one then forks: the parent goes straight to the print and the child becomes 2^3 = 8 processes. The total is 8 x (1 + 8) = 72. ✓ <br> Answer: $71$ ✓ | 3 | M1 M1 A1 | Final answer $71$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | The child calculates 16 * 9 + 2 = 146. ✓ <br> The parent waits for the child to end and then calculates 16 + 6 + 2 = 24. ✓ <br> Answer: $\texttt{146,\ 24}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{146,\ 24}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | Divide: 3275 / 4096 = 0.7995605. ✓ <br> Answer: $1$ ✓ | 2 | M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | The entry for 9 is 5. ✓ <br> Answer: $\texttt{20,\ 2,\ 9,\ 5}$ ✓ | 2 | M1 A1 | Final answer $\texttt{20,\ 2,\ 9,\ 5}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Apply the rule at each step to choose the next request. ✓ <br> Answer: $\texttt{129,\ 56,\ 81,\ 174,\ 133,\ 136}$ ✓ | 2 | M1 A1 | Final answer $\texttt{129,\ 56,\ 81,\ 174,\ 133,\ 136}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Data disks: 6. ✓ <br> Answer: $24$ ✓ | 2 | M1 A1 | Final answer $24$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Pointers per block: 2048 / 8 = 256. ✓ <br> Single indirect: 256 blocks. Double indirect: 256 × 256 = 65536 blocks. ✓ <br> Answer: $65{,}802$ ✓ | 3 | M1 M1 A1 | Final answer $65{,}802$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (e) | $u = 0.5$. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | With coins up to 1, the numbers of ways for 0 to 13 are 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1. ✓ <br> With coins up to 6, the numbers of ways for 0 to 13 are 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 3, 3. ✓ <br> With coins up to 8, the numbers of ways for 0 to 13 are 1, 1, 1, 1, 1, 1, 2, 2, 3, 3, 3, 3, 4, 4. ✓ <br> Answer: $4$ ✓ | 4 | M1 M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Row p: 1, 1, 2, 3, 4, 5. ✓ <br> Row i: 3, 3, 3, 3, 4, 5. ✓ <br> Row t: 5, 5, 4, 5, 4, 4. ✓ <br> Answer: $4$ ✓ | 4 | M1 M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Request 1: p = 0, so B(1) = max(0, 6 + 0) = 6. ✓ <br> Request 3: p = 1, so B(3) = max(6, 12 + 6) = 18. ✓ <br> Request 5: p = 3, so B(5) = max(18, 6 + 18) = 24. ✓ <br> Answer: $24$ ✓ | 4 | M1 M1 M1 A1 | Final answer $24$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Next estimate = alpha x last burst + (1 - alpha) x last estimate. ✓ <br> 0.2 x 18 + 0.8 x 8 = 10. ✓ <br> Answer: $12.2\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $12.2\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | Timeline: A 0-3, B 3-7, C 7-8, A 8-14. ✓ <br> The waiting times are A 5, B 0, C 1. ✓ <br> Correct method shown ✓ <br> Correct method shown ✓ <br> Answer: $2$ ✓ | 5 | M1 M1 M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | The other 4 processes run for 4 x 20 = 80 ms. ✓ <br> There are 5 switches, which take 5 x 0.2 = 1 ms. ✓ <br> Answer: $81\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $81\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | Use the definition of response time. ✓ <br> Answer: $0$ ✓ | 2 | M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | In binary: 000001101 100101000 110001101 111110100101. ✓ <br> The level 3 index is 110001101. ✓ <br> Answer: $397$ ✓ | 3 | M1 M1 A1 | Final answer $397$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | Faults add 1000000 / 200000 = 5 ns on average. ✓ <br> The rest add (1 - 1/200000) x 80, which is about 80 ns. ✓ <br> Answer: $85\text{ ns}$ ✓ | 3 | M1 M1 A1 | Final answer $85\text{ ns}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | A hit costs 3 + 80 = 83 ns. ✓ <br> A miss costs 3 + 3 x 80 + 80 = 323 ns. ✓ <br> Answer: $131\text{ ns}$ ✓ | 3 | M1 M1 A1 | Final answer $131\text{ ns}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | The reach is the number of entries times the page size. ✓ <br> Answer: $1{,}048{,}576$ ✓ | 2 | M1 A1 | Final answer $1{,}048{,}576$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (e) | The page size is 2^12 bytes, so the offset has 12 bits. ✓ <br> Answer: $24$ ✓ | 2 | M1 A1 | Final answer $24$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | RAID 0 is fastest and uses all the capacity but loses everything if one disk fails ✓ <br> so RAID 0 is unsuitable for data that matters ✓ <br> RAID 5 survives one failure and gives N minus 1 disks of capacity ✓ <br> but each small write costs four disk operations in RAID 5 ✓ <br> RAID 1 survives a failure and needs only two writes per small write, at the cost of half the capacity ✓ <br> RAID 1 is therefore the best fit, and backups are still needed whichever level is chosen ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
