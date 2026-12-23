---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y2-10"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-10"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-10 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-10", "where": "ms", "marks": 80})
```

> [!ms] Y2-10 Mark Scheme · University Year 2 examination · Paper 10
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Start with 0 at S and infinity elsewhere, and relax the edges in the given order in each round. ✓ <br> After round 1: S 0, A 17, B 7, C 8, D 3. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{17,\ 7,\ 8,\ 3}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{17,\ 7,\ 8,\ 3}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | The route through 3 costs 7 + 12 = 19. ✓ <br> Answer: $11$ ✓ | 2 | M1 A1 | Final answer $11$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | A hit costs 5 + 50 = 55 ns. ✓ <br> A miss costs 5 + 1 x 50 + 50 = 105 ns. ✓ <br> Answer: $62.5\text{ ns}$ ✓ | 3 | M1 M1 A1 | Final answer $62.5\text{ ns}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | 13915 divided by 2048 is 6 remainder 1627, so it is page 6 with offset 1627. ✓ <br> The frame starts at 8 x 2048 = 16384. ✓ <br> Answer: $18{,}011$ ✓ | 3 | M1 M1 A1 | Final answer $18{,}011$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | 1000 x 3 = 3000 microseconds per second. ✓ <br> Answer: $3\text{ ms}$ ✓ | 2 | M1 A1 | Final answer $3\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Without buffering: 15000 x 100 ns = 1.5 ms. ✓ <br> With buffering there are 150 calls (counted as an average), which cost 0.015 ms. ✓ <br> Answer: $1.485\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $1.485\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Divide: 745865 / 128 = 5827.07. ✓ <br> Answer: $5{,}828$ ✓ | 2 | M1 A1 | Final answer $5{,}828$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | After item 1, the best values for capacities 0 to 6 are 0, 0, 0, 0, 0, 0, 16. ✓ <br> After item 2, the best values for capacities 0 to 6 are 0, 19, 19, 19, 19, 19, 19. ✓ <br> After item 3, the best values for capacities 0 to 6 are 0, 19, 19, 19, 19, 36, 36. ✓ <br> Answer: $36$ ✓ | 4 | M1 M1 M1 A1 | Final answer $36$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Let B(i) be the best sum from the first i numbers. Then B(i) = max(B(i-1), B(i-2) + number i). ✓ <br> B(0) to B(5) are 0, 15, 15, 26, 26, 40. ✓ <br> Answer: $40$ ✓ | 3 | M1 M1 A1 | Final answer $40$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | W(n) = W(n-2) + W(n-3), with W(0) = 1 and W of a negative number equal to 0. ✓ <br> W(0) to W(9) are 1, 0, 1, 1, 1, 2, 2, 3, 4, 5. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | B is final at distance 1. ✓ <br> D is final at distance 11. ✓ <br> Answer: $\texttt{A,\ B,\ E,\ C,\ D}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{A,\ B,\ E,\ C,\ D}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | The longest matching prefix is /16. ✓ <br> Answer: G ✓ | 2 | M1 A1 | Final answer $\text{G}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Through C: 5 + 12 = 17. ✓ <br> Answer: $12$ ✓ | 2 | M1 A1 | Final answer $12$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Largest data per fragment: 1200 - 20 = 1180, rounded down to a multiple of 8, gives 1176 bytes. ✓ <br> 2 fragments are needed, and the first 1 carry 1176 bytes. ✓ <br> Answer: $924$ ✓ | 3 | M1 M1 A1 | Final answer $924$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Follow the waits from each thread and look for a cycle. ✓ <br> The cycle contains T1, T2. ✓ <br> Answer: $2$ ✓ | 3 | M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | The worst case is that every thread holds 1 and waits for one more. ✓ <br> That uses 4 x 1 = 4 resources. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | get: the buffer holds 0. ✓ <br> put: the buffer holds 3. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | There are 9 positions, and we choose 2 of them for thread 1. ✓ <br> Answer: $36$ ✓ | 2 | M1 A1 | Final answer $36$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | Order of service: 143, 179, 84, 79, 78, 35. ✓ <br> Moves: 15 + 36 + 95 + 5 + 1 + 43. ✓ <br> Answer: $195$ ✓ | 3 | M1 M1 A1 | Final answer $195$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | Block number within the file: 29620 // 4096 = 7. ✓ <br> Blocks 0 to 9 are direct, 10 to 1033 are single indirect, and later ones are double indirect. ✓ <br> Answer: $1$ ✓ | 3 | M1 M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | The entry for 7 is 16. ✓ <br> Answer: $\texttt{17,\ 18,\ 7,\ 16}$ ✓ | 2 | M1 A1 | Final answer $\texttt{17,\ 18,\ 7,\ 16}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | $u = 0.5$. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (e) | Data disks: 12. ✓ <br> Answer: $48$ ✓ | 2 | M1 A1 | Final answer $48$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | Timeline: A 0-3, B 3-4, C 4-9, D 9-11, B 11-19. ✓ <br> The waiting times are A 0, B 7, C 0, D 2. ✓ <br> Correct method shown ✓ <br> Correct method shown ✓ <br> Answer: $2.25$ ✓ | 5 | M1 M1 M1 M1 A1 | Final answer $2.25$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | Use the definition of response time. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | Timeline: A 0-2, B 2-4, B 4-6, C 6-8, B 8-10, D 10-12, C 12-14, B 14-16, D 16-18, C 18-20, C 20-22. ✓ <br> The waiting times are A 0, B 7, C 9, D 6. ✓ <br> Correct method shown ✓ <br> Correct method shown ✓ <br> Answer: $5.5$ ✓ | 5 | M1 M1 M1 M1 A1 | Final answer $5.5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | the bandwidth-delay product is 1 Gbit/s × 0.25 s = 250 Mbit, about 31 MB ✓ <br> if the receive window or socket buffer is much smaller than this, throughput is limited to window divided by RTT ✓ <br> so window scaling must be enabled and the buffers enlarged ✓ <br> random loss causes the congestion window to be halved ✓ <br> adding one segment per RTT takes a very long time to recover when the RTT is 250 ms ✓ <br> remedies include a faster-recovering algorithm such as CUBIC, several parallel connections, or a server closer to the users ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
