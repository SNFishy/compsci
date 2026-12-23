---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y2-04"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-04"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-04 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-04", "where": "ms", "marks": 80})
```

> [!ms] Y2-04 Mark Scheme · University Year 2 examination · Paper 4
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The page number is 2 and the offset is 0x898. ✓ <br> Page 2 is in frame 0x2. ✓ <br> Answer: $\texttt{2898}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{2898}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Faults add 2000000 / 50000 = 40 ns on average. ✓ <br> The rest add (1 - 1/50000) x 50, which is about 50 ns. ✓ <br> Answer: $90\text{ ns}$ ✓ | 3 | M1 M1 A1 | Final answer $90\text{ ns}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Count the processes that reach the print. ✓ <br> Correct method shown ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | The child calculates 10 + 8 + 2 = 20. ✓ <br> The parent waits for the child to end and then calculates 10 + 2 + 2 = 14. ✓ <br> Answer: $\texttt{20,\ 14}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{20,\ 14}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Use the definition of turnaround time. ✓ <br> Answer: $16$ ✓ | 2 | M1 A1 | Final answer $16$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Next estimate = alpha x last burst + (1 - alpha) x last estimate. ✓ <br> 0.25 x 21 + 0.75 x 9 = 12. ✓ <br> Answer: $11.75\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $11.75\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Each period of 5 + 0.1 = 5.1 ms has 5 ms of useful work. ✓ <br> Answer: $98.04\text{ percent}$ ✓ | 2 | M1 A1 | Final answer $98.04\text{ percent}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Up to the loss, each ACK rises by 1000. ✓ <br> After the loss the receiver still wants byte 6901, so it repeats that number. ✓ <br> Answer: $\texttt{6901,\ 6901,\ 6901,\ 6901}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{6901,\ 6901,\ 6901,\ 6901}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Bits in flight: 20 × 1000000 × 0.04 = 800000 bits. ✓ <br> Answer: $100{,}000$ ✓ | 2 | M1 A1 | Final answer $100{,}000$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | The FIN uses one more number. ✓ <br> Answer: $7{,}512$ ✓ | 2 | M1 A1 | Final answer $7{,}512$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Row s: 1, 1, 2, 3, 4, 5. ✓ <br> Row o: 3, 2, 2, 3, 4, 5. ✓ <br> Row e: 5, 4, 4, 4, 4, 4. ✓ <br> Answer: $4$ ✓ | 4 | M1 M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Let B(i) be the best sum from the first i numbers. Then B(i) = max(B(i-1), B(i-2) + number i). ✓ <br> B(0) to B(5) are 0, 7, 7, 9, 16, 21. ✓ <br> Answer: $21$ ✓ | 3 | M1 M1 A1 | Final answer $21$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Block number within the file: 32311354 // 1024 = 31554. ✓ <br> Blocks 0 to 9 are direct, 10 to 265 are single indirect, and later ones are double indirect. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | One revolution takes 60000 / 6000 = 10 ms, so the average rotational delay is 5 ms. ✓ <br> Transfer: 4000 / 100000000 s = 0.04 ms. ✓ <br> Answer: $15.04\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $15.04\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | Pointers per block: 2048 / 8 = 256. ✓ <br> Single indirect: 256 blocks. Double indirect: 256 × 256 = 65536 blocks. ✓ <br> Answer: $65{,}802$ ✓ | 3 | M1 M1 A1 | Final answer $65{,}802$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | E is final at distance 8. ✓ <br> D is final at distance 14. ✓ <br> Answer: $14$ ✓ | 3 | M1 M1 A1 | Final answer $14$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | Largest data per fragment: 620 - 20 = 600, rounded down to a multiple of 8, gives 600 bytes. ✓ <br> 6 fragments are needed, and the first 5 carry 3000 bytes. ✓ <br> Answer: $600$ ✓ | 3 | M1 M1 A1 | Final answer $600$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | The next network starts 16384 addresses later, and the broadcast address is one before that. ✓ <br> Answer: $\texttt{10.231.191.255}$ ✓ | 2 | M1 A1 | Final answer $\texttt{10.231.191.255}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | Through D: 8 + 13 = 21. ✓ <br> Answer: B ✓ | 2 | M1 A1 | Final answer $\text{B}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | T3 passes. The counter is 1. ✓ <br> The counter is 0, so T7 waits. ✓ <br> Answer: $0$ ✓ | 3 | M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | The worst case is that every thread holds 3 and waits for one more. ✓ <br> That uses 5 x 3 = 15 resources. ✓ <br> Answer: $16$ ✓ | 3 | M1 M1 A1 | Final answer $16$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | put: the buffer holds 2. ✓ <br> put: the buffer holds 3. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | There are 7 positions, and we choose 3 of them for thread 1. ✓ <br> Answer: $35$ ✓ | 2 | M1 A1 | Final answer $35$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | Join 16 and 21 to get 37. ✓ <br> The Huffman code needs 138 bits. ✓ <br> The fixed code needs 69 x 2 = 138 bits. ✓ <br> Correct method shown ✓ <br> Answer: $0$ ✓ | 5 | M1 M1 M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | Largest first gives 11, 11, 6, which is 3 coins. ✓ <br> The best possible payment uses 3 coins. ✓ <br> Correct method shown ✓ <br> Answer: $0$ ✓ | 4 | M1 M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | Reject (7, 10), which starts before 8. ✓ <br> Reject (15, 20), which starts before 18. ✓ <br> Answer: $\texttt{3,\ 8,\ 18}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{3,\ 8,\ 18}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | Dijkstra is fast at O((V + E) log V) with a heap ✓ <br> It may be wrong when weights are negative because it treats vertices as final too early ✓ <br> Bellman-Ford allows negative weights but takes O(VE) time ✓ <br> It also detects a negative cycle, in which case no cheapest route exists ✓ <br> If routes between all pairs are needed and the graph is small, Floyd-Warshall is simple and takes O(V^3) time ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
