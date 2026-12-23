---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y2-03"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-03"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-03 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-03", "where": "ms", "marks": 80})
```

> [!ms] Y2-03 Mark Scheme · University Year 2 examination · Paper 3
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Up to the loss, each ACK rises by 1000. ✓ <br> After the loss the receiver still wants byte 6501, so it repeats that number. ✓ <br> Answer: $\texttt{5501,\ 6501,\ 6501,\ 6501,\ 6501}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{5501,\ 6501,\ 6501,\ 6501,\ 6501}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Window in bits: 64000 × 8 = 512000. ✓ <br> Per round trip: 512000 / 0.2 s = 2.56 Mbit/s. ✓ <br> Answer: $2.56\text{ Mbit/s}$ ✓ | 3 | M1 M1 A1 | Final answer $2.56\text{ Mbit/s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Row s: 1, 1, 2, 3, 4, 5. ✓ <br> Row a: 3, 3, 3, 2, 3, 4. ✓ <br> Row k: 5, 5, 5, 4, 4, 4. ✓ <br> Answer: $4$ ✓ | 4 | M1 M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | W(n) = W(n-2) + W(n-3), with W(0) = 1 and W of a negative number equal to 0. ✓ <br> W(0) to W(9) are 1, 0, 1, 1, 1, 2, 2, 3, 4, 5. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | The search visits D, C, B, A, E, F, backtracking when all neighbours have been visited. ✓ <br> A vertex finishes after all the vertices visited from it. ✓ <br> Answer: $\texttt{E,\ A,\ B,\ F,\ C,\ D}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{E,\ A,\ B,\ F,\ C,\ D}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Add BE (2). ✓ <br> Reject CE (15), because it makes a cycle. ✓ <br> Add CD (22). ✓ <br> Answer: $39$ ✓ | 4 | M1 M1 M1 A1 | Final answer $39$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | The exit codes are 3, 7, 11, 15, 19. ✓ <br> The parent collects each code once, in any order. ✓ <br> Answer: $55$ ✓ | 3 | M1 M1 A1 | Final answer $55$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Divide: 735626 / 8192 = 89.7981. ✓ <br> Answer: $90$ ✓ | 2 | M1 A1 | Final answer $90$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | The child calculates 2 * 3 + 3 = 9. ✓ <br> The parent waits for the child to end and then calculates 2 + 6 + 3 = 11. ✓ <br> Answer: $\texttt{9,\ 11}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{9,\ 11}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | The next network starts 32768 addresses later, and the broadcast address is one before that. ✓ <br> Answer: $\texttt{10.48.255.255}$ ✓ | 2 | M1 A1 | Final answer $\texttt{10.48.255.255}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | D is final at distance 3. ✓ <br> E is final at distance 10. ✓ <br> Answer: $10$ ✓ | 3 | M1 M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Host bits: 32 - 22 = 10. ✓ <br> Answer: $1{,}022$ ✓ | 2 | M1 A1 | Final answer $1{,}022$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Through D: 9 + 9 = 18. ✓ <br> Answer: $6$ ✓ | 2 | M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (e) | The longest matching prefix is /24. ✓ <br> Answer: D ✓ | 2 | M1 A1 | Final answer $\text{D}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | The job with deadline 8 finishes at 5, so its lateness is 0. ✓ <br> The job with deadline 11 finishes at 12, so its lateness is 1. ✓ <br> The job with deadline 18 finishes at 20, so its lateness is 2. ✓ <br> Answer: $2$ ✓ | 4 | M1 M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | Join 8 and 9 to get 17. ✓ <br> Join 19 and 29 to get 48. ✓ <br> Correct method shown ✓ <br> Answer: $102$ ✓ | 4 | M1 M1 M1 A1 | Final answer $102$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | Take 10 kg of A, worth 130. ✓ <br> Take 4 kg of C, worth 24. ✓ <br> Take 8 kg of D, worth 40. ✓ <br> Answer: $293$ ✓ | 4 | M1 M1 M1 A1 | Final answer $293$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | Data disks: 12. ✓ <br> Answer: $96$ ✓ | 2 | M1 A1 | Final answer $96$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | $u = 0.5$. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | Block number within the file: 13102002 // 1024 = 12794. ✓ <br> Blocks 0 to 9 are direct, 10 to 265 are single indirect, and later ones are double indirect. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | One revolution takes 60000 / 15000 = 4 ms, so the average rotational delay is 2 ms. ✓ <br> Transfer: 2000000 / 250000000 s = 8 ms. ✓ <br> Answer: $20\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $20\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (e) | The entry for 2 is 11. ✓ <br> Answer: $\texttt{10,\ 16,\ 2,\ 11}$ ✓ | 2 | M1 A1 | Final answer $\texttt{10,\ 16,\ 2,\ 11}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | The worst case is that every thread holds 1 and waits for one more. ✓ <br> That uses 8 x 1 = 8 resources. ✓ <br> Answer: $9$ ✓ | 3 | M1 M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | put: a waiting consumer takes the item, so the buffer holds 0. ✓ <br> put: the buffer holds 3. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | Follow the waits from each thread and look for a cycle. ✓ <br> Every chain ends at T4, which can still run, so there is no cycle. ✓ <br> Answer: $0$ ✓ | 3 | M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | T3 passes. The counter is 1. ✓ <br> T5 passes. The counter is 1. ✓ <br> Answer: $0$ ✓ | 3 | M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | Dijkstra is fast at O((V + E) log V) with a heap ✓ <br> It may be wrong when weights are negative because it treats vertices as final too early ✓ <br> Bellman-Ford allows negative weights but takes O(VE) time ✓ <br> It also detects a negative cycle, in which case no cheapest route exists ✓ <br> If routes between all pairs are needed and the graph is small, Floyd-Warshall is simple and takes O(V^3) time ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
