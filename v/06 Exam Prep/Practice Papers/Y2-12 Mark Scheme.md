---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y2-12"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-12"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-12 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-12", "where": "ms", "marks": 80})
```

> [!ms] Y2-12 Mark Scheme · University Year 2 examination · Paper 12
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Faults add 10000000 / 200000 = 50 ns on average. ✓ <br> The rest add (1 - 1/200000) x 100, which is about 100 ns. ✓ <br> Answer: $150\text{ ns}$ ✓ | 3 | M1 M1 A1 | Final answer $150\text{ ns}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | 729 divided by 100 is 7 remainder 29, so it is page 7 with offset 29. ✓ <br> The frame starts at 13 x 100 = 1300. ✓ <br> Answer: $1{,}329$ ✓ | 3 | M1 M1 A1 | Final answer $1{,}329$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | The exit codes are 4, 8, 12, 16, 20. ✓ <br> The parent collects each code once, in any order. ✓ <br> Answer: $60$ ✓ | 3 | M1 M1 A1 | Final answer $60$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | One period is 4000 + 3 = 4003 microseconds. ✓ <br> Answer: $0.07494\text{ percent}$ ✓ | 2 | M1 A1 | Final answer $0.07494\text{ percent}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | Divide: 36619 / 512 = 71.52148. ✓ <br> Answer: $72$ ✓ | 2 | M1 A1 | Final answer $72$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | The route through 3 costs 4 + 15 = 19. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Add CF (3). ✓ <br> Reject AC (14), because it makes a cycle. ✓ <br> Add AD (15). ✓ <br> Answer: $35$ ✓ | 4 | M1 M1 M1 A1 | Final answer $35$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Remove B. Now available: C, E. ✓ <br> Remove E. Now available: A, D. ✓ <br> Remove D. Now available: none. ✓ <br> Answer: $\texttt{B,\ C,\ E,\ A,\ D}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{B,\ C,\ E,\ A,\ D}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | The multiple of 64 at or below 23 is 0, so the network is 10.113.239.0. ✓ <br> Answer: $\texttt{10.113.239.0}$ ✓ | 2 | M1 A1 | Final answer $\texttt{10.113.239.0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Through D: 3 + 9 = 12. ✓ <br> Answer: A ✓ | 2 | M1 A1 | Final answer $\text{A}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Largest data per fragment: 800 - 20 = 780, rounded down to a multiple of 8, gives 776 bytes. ✓ <br> Each offset rises by 776 / 8 = 97. ✓ <br> Answer: $\texttt{0,\ 97,\ 194}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 97,\ 194}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | The longest matching prefix is /24. ✓ <br> Answer: F ✓ | 2 | M1 A1 | Final answer $\text{F}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (e) | 8 host bits give 254 hosts, which is enough. ✓ <br> Answer: $24$ ✓ | 2 | M1 A1 | Final answer $24$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Accept (6, 9). ✓ <br> Reject (12, 18), which starts before 13. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Join 15 and 17 to get 32. ✓ <br> The Huffman code needs 98 bits. ✓ <br> The fixed code needs 49 x 2 = 98 bits. ✓ <br> Correct method shown ✓ <br> Answer: $0$ ✓ | 5 | M1 M1 M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Largest first gives 11, 5, 1, 1, which is 4 coins. ✓ <br> The best possible payment uses 4 coins. ✓ <br> Correct method shown ✓ <br> Answer: $0$ ✓ | 4 | M1 M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Sending time: 12000 / 1000000 s = 12 ms. ✓ <br> U = 1 × 12 / (100 + 12). ✓ <br> Answer: $10.71$ ✓ | 3 | M1 M1 A1 | Final answer $10.71$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | Up to the loss, each ACK rises by 500. ✓ <br> After the loss the receiver still wants byte 5601, so it repeats that number. ✓ <br> Answer: $\texttt{5101,\ 5601,\ 5601,\ 5601}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{5101,\ 5601,\ 5601,\ 5601}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | RTTVAR = 0.75 × 20 + 0.25 × 104 = 41 ms. ✓ <br> SRTT = 0.875 × 200 + 0.125 × 96 = 187 ms. ✓ <br> Answer: $351\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $351\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | Bits in flight: 100 × 1000000 × 0.02 = 2000000 bits. ✓ <br> Answer: $250{,}000$ ✓ | 2 | M1 A1 | Final answer $250{,}000$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (e) | Data bytes: 1100 + 700 + 900 = 2700. ✓ <br> Answer: $9{,}565$ ✓ | 2 | M1 A1 | Final answer $9{,}565$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | Use the definition of waiting time. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | 0.25 x 23 + 0.75 x 8 = 11.75. ✓ <br> 0.25 x 19 + 0.75 x 11.75 = 13.562. ✓ <br> Answer: $11.42\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $11.42\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | Timeline: A 0-1, B 2-10, D 10-15, C 15-21, E 21-28. ✓ <br> The turnaround times are A 1, B 8, C 18, D 10, E 20. ✓ <br> Correct method shown ✓ <br> Answer: $11.4$ ✓ | 4 | M1 M1 M1 A1 | Final answer $11.4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | Each period of 50 + 0.1 = 50.1 ms has 50 ms of useful work. ✓ <br> Answer: $99.8\text{ percent}$ ✓ | 2 | M1 A1 | Final answer $99.8\text{ percent}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (e) | Timeline: A 0-3, B 3-5, C 5-8, D 8-11, A 11-15. ✓ <br> The turnaround times are A 15, B 2, C 4, D 3. ✓ <br> Correct method shown ✓ <br> Correct method shown ✓ <br> Answer: $6$ ✓ | 5 | M1 M1 M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | Dijkstra is fast at O((V + E) log V) with a heap ✓ <br> It may be wrong when weights are negative because it treats vertices as final too early ✓ <br> Bellman-Ford allows negative weights but takes O(VE) time ✓ <br> It also detects a negative cycle, in which case no cheapest route exists ✓ <br> If routes between all pairs are needed and the graph is small, Floyd-Warshall is simple and takes O(V^3) time ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
