---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y2-08"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-08"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-08 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-08", "where": "ms", "marks": 80})
```

> [!ms] Y2-08 Mark Scheme · University Year 2 examination · Paper 8
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | T3 releases. The counter is 2. ✓ <br> T5 releases. The counter is 2. ✓ <br> Answer: $0$ ✓ | 3 | M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Through C: 2 + 10 = 12. ✓ <br> Answer: A ✓ | 2 | M1 A1 | Final answer $\text{A}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Data: 3000 - 20 = 2980 bytes. ✓ <br> Largest data per fragment: 620 - 20 = 600, rounded down to a multiple of 8, gives 600 bytes. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | B is final at distance 2. ✓ <br> D is final at distance 7. ✓ <br> Answer: $\texttt{A,\ C,\ B,\ F,\ E,\ D}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{A,\ C,\ B,\ F,\ E,\ D}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Use the definition of waiting time. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The other 9 processes run for 9 x 10 = 90 ms. ✓ <br> There are 10 switches, which take 10 x 0.1 = 1 ms. ✓ <br> Answer: $91\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $91\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | 0.25 x 7 + 0.75 x 11 = 10. ✓ <br> 0.25 x 4 + 0.75 x 10 = 8.5. ✓ <br> Answer: $10.62\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $10.62\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Let F(a) be the fewest coins for amount a, with F(0) = 0. ✓ <br> F(a) = 1 + the smallest of F(a - c) over the coins c. ✓ <br> F(0) to F(15) are 0, 1, 2, 3, 1, 2, 3, 4, 2, 1, 2, 3, 3, 2, 3, 4. ✓ <br> Answer: $4$ ✓ | 4 | M1 M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Request 1: p = 0, so B(1) = max(0, 5 + 0) = 5. ✓ <br> Request 3: p = 2, so B(3) = max(5, 4 + 5) = 9. ✓ <br> Request 4: p = 2, so B(4) = max(9, 12 + 5) = 17. ✓ <br> Answer: $17$ ✓ | 4 | M1 M1 M1 A1 | Final answer $17$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Without buffering: 55000 x 250 ns = 13.75 ms. ✓ <br> With buffering there are 2750 calls (counted as an average), which cost 0.6875 ms. ✓ <br> Answer: $13.06\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $13.06\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | The child calculates 17 * 5 + 2 = 87. ✓ <br> The parent waits for the child to end and then calculates 17 + 8 + 2 = 27. ✓ <br> Answer: $\texttt{87,\ 27}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{87,\ 27}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | The exit codes are 4, 6, 8. ✓ <br> The parent collects each code once, in any order. ✓ <br> Answer: $18$ ✓ | 3 | M1 M1 A1 | Final answer $18$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | One period is 2000 + 4 = 2004 microseconds. ✓ <br> Answer: $0.1996\text{ percent}$ ✓ | 2 | M1 A1 | Final answer $0.1996\text{ percent}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Add DG (7). ✓ <br> Add EF (15). ✓ <br> Add CD (23). ✓ <br> Answer: $69$ ✓ | 4 | M1 M1 M1 A1 | Final answer $69$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | Start with 0 at S and infinity elsewhere, and relax the edges in the given order in each round. ✓ <br> After round 1: S 0, A 7, B 12, C 3, D 5. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{7,\ 12,\ 3,\ 5}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{7,\ 12,\ 3,\ 5}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | Remove E. Now available: F. ✓ <br> Remove B. Now available: C. ✓ <br> Remove C. Now available: none. ✓ <br> Answer: $\texttt{D,\ E,\ F,\ A,\ B,\ C}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{D,\ E,\ F,\ A,\ B,\ C}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | One revolution takes 60000 / 15000 = 4 ms, so the average rotational delay is 2 ms. ✓ <br> Transfer: 8000 / 160000000 s = 0.05 ms. ✓ <br> Answer: $11.05\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $11.05\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | Block number within the file: 1121897061 // 4096 = 273900. ✓ <br> Blocks 0 to 11 are direct, 12 to 1035 are single indirect, and later ones are double indirect. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | `0011` XOR `0111` = `0100`. ✓ <br> Answer: $\texttt{0110}$ ✓ | 2 | M1 A1 | Final answer $\texttt{0110}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | $u = 0.75$. ✓ <br> Answer: $4$ ✓ | 2 | M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (e) | Data disks: 3. ✓ <br> Answer: $30$ ✓ | 2 | M1 A1 | Final answer $30$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | Data bytes: 700 + 900 + 700 = 2300. ✓ <br> Answer: $7{,}970$ ✓ | 2 | M1 A1 | Final answer $7{,}970$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | Bits in flight: 50 × 1000000 × 0.02 = 1000000 bits. ✓ <br> Answer: $125{,}000$ ✓ | 2 | M1 A1 | Final answer $125{,}000$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | Window in bits: 100000 × 8 = 800000. ✓ <br> Per round trip: 800000 / 0.01 s = 80 Mbit/s. ✓ <br> Answer: $10\text{ Mbit/s}$ ✓ | 3 | M1 M1 A1 | Final answer $10\text{ Mbit/s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | RTTVAR = 0.75 × 4 + 0.25 × 100 = 28 ms. ✓ <br> SRTT = 0.875 × 80 + 0.125 × 180 = 92.5 ms. ✓ <br> Answer: $204.5\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $204.5\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (e) | Up to the loss, each ACK rises by 200. ✓ <br> After the loss the receiver still wants byte 4201, so it repeats that number. ✓ <br> Answer: $\texttt{4201,\ 4201,\ 4201,\ 4201}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{4201,\ 4201,\ 4201,\ 4201}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | Dijkstra is fast at O((V + E) log V) with a heap ✓ <br> It may be wrong when weights are negative because it treats vertices as final too early ✓ <br> Bellman-Ford allows negative weights but takes O(VE) time ✓ <br> It also detects a negative cycle, in which case no cheapest route exists ✓ <br> If routes between all pairs are needed and the graph is small, Floyd-Warshall is simple and takes O(V^3) time ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
