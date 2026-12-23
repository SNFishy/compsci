---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y2-16"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-16"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-16 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-16", "where": "ms", "marks": 80})
```

> [!ms] Y2-16 Mark Scheme · University Year 2 examination · Paper 16
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The page number is 2 and the offset is 0xA70. ✓ <br> Page 2 is in frame 0x5. ✓ <br> Answer: $\texttt{5A70}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{5A70}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | In binary: 000100111 111001001 100101100 001101011010. ✓ <br> The level 2 index is 111001001. ✓ <br> Answer: $457$ ✓ | 3 | M1 M1 A1 | Final answer $457$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | put: a waiting consumer takes the item, so the buffer holds 0. ✓ <br> put: a waiting consumer takes the item, so the buffer holds 0. ✓ <br> Answer: $0$ ✓ | 3 | M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | If both read 28 and A writes last, x is 28 + 6 = 34. ✓ <br> If both read 28 and B writes last, x is 28 + 23 = 51. ✓ <br> Answer: $57$ ✓ | 3 | M1 M1 A1 | Final answer $57$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Up to the loss, each ACK rises by 500. ✓ <br> After the loss the receiver still wants byte 3301, so it repeats that number. ✓ <br> Answer: $\texttt{2801,\ 3301,\ 3301,\ 3301,\ 3301}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{2801,\ 3301,\ 3301,\ 3301,\ 3301}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | RTTVAR = 0.75 × 20 + 0.25 × 128 = 47 ms. ✓ <br> SRTT = 0.875 × 200 + 0.125 × 72 = 184 ms. ✓ <br> Answer: $372\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $372\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Bits in flight: 100 × 1000000 × 0.04 = 4000000 bits. ✓ <br> Answer: $500{,}000$ ✓ | 2 | M1 A1 | Final answer $500{,}000$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Apply the rule at each step to choose the next request. ✓ <br> Answer: $\texttt{123,\ 21,\ 42,\ 8,\ 25,\ 163}$ ✓ | 2 | M1 A1 | Final answer $\texttt{123,\ 21,\ 42,\ 8,\ 25,\ 163}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Written to flash: 500 + 450 = 950 GB. ✓ <br> Answer: $1.9$ ✓ | 2 | M1 A1 | Final answer $1.9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | The entry for 20 is 19. ✓ <br> Answer: $\texttt{15,\ 16,\ 7,\ 18,\ 20,\ 19}$ ✓ | 2 | M1 A1 | Final answer $\texttt{15,\ 16,\ 7,\ 18,\ 20,\ 19}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Count the 1s in each column: an odd number gives 1 and an even number gives 0. ✓ <br> Answer: $\texttt{10111101}$ ✓ | 2 | M1 A1 | Final answer $\texttt{10111101}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (e) | Data disks: 8. ✓ <br> Answer: $96$ ✓ | 2 | M1 A1 | Final answer $96$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | After item 2, the best values for capacities 0 to 7 are 0, 13, 13, 13, 13, 18, 31, 31. ✓ <br> After item 4, the best values for capacities 0 to 7 are 0, 18, 31, 38, 38, 38, 38, 49. ✓ <br> Correct method shown ✓ <br> Answer: $49$ ✓ | 4 | M1 M1 M1 A1 | Final answer $49$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Row C: 1, 1, 1, 1, 2, 2. ✓ <br> Row A: 1, 2, 3, 3, 3, 3. ✓ <br> Row D: 1, 2, 3, 3, 3, 4. ✓ <br> Answer: $4$ ✓ | 4 | M1 M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | W(n) = W(n-2) + W(n-3) + W(n-4), with W(0) = 1 and W of a negative number equal to 0. ✓ <br> W(0) to W(7) are 1, 0, 1, 1, 2, 2, 4, 5. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Use the definition of waiting time. ✓ <br> Answer: $3$ ✓ | 2 | M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | Timeline: A 0-9, E 9-10, C 10-12, B 12-18, D 18-26. ✓ <br> The turnaround times are A 9, B 15, C 8, D 21, E 4. ✓ <br> Correct method shown ✓ <br> Answer: $11.4$ ✓ | 4 | M1 M1 M1 A1 | Final answer $11.4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | Timeline: A 0-3, B 3-5, A 5-10, C 10-17. ✓ <br> The waiting times are A 2, B 0, C 6. ✓ <br> Correct method shown ✓ <br> Correct method shown ✓ <br> Answer: $2.667$ ✓ | 5 | M1 M1 M1 M1 A1 | Final answer $2.667$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | Without buffering: 54000 x 150 ns = 8.1 ms. ✓ <br> With buffering there are 540 calls (counted as an average), which cost 0.081 ms. ✓ <br> Answer: $8.019\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $8.019\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | The exit codes are 6, 10, 14, 18, 22. ✓ <br> The parent collects each code once, in any order. ✓ <br> Answer: $70$ ✓ | 3 | M1 M1 A1 | Final answer $70$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | Divide: 109516 / 1 = 109516. ✓ <br> Answer: $109{,}516$ ✓ | 2 | M1 A1 | Final answer $109{,}516$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | Without buffering: 52000 x 400 ns = 20.8 ms. ✓ <br> With buffering there are 520 calls (counted as an average), which cost 0.208 ms. ✓ <br> Answer: $20.59\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $20.59\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | The longest matching prefix is /20. ✓ <br> Answer: G ✓ | 2 | M1 A1 | Final answer $\text{G}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | The next network starts 32 addresses later, and the broadcast address is one before that. ✓ <br> Answer: $\texttt{10.48.77.191}$ ✓ | 2 | M1 A1 | Final answer $\texttt{10.48.77.191}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | Through D: 7 + 8 = 15. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | Largest data per fragment: 576 - 20 = 556, rounded down to a multiple of 8, gives 552 bytes. ✓ <br> Each offset rises by 552 / 8 = 69. ✓ <br> Answer: $\texttt{0,\ 69,\ 138,\ 207,\ 276}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 69,\ 138,\ 207,\ 276}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (e) | B is final at distance 4. ✓ <br> E is final at distance 15. ✓ <br> Answer: $15$ ✓ | 3 | M1 M1 A1 | Final answer $15$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | Dijkstra is fast at O((V + E) log V) with a heap ✓ <br> It may be wrong when weights are negative because it treats vertices as final too early ✓ <br> Bellman-Ford allows negative weights but takes O(VE) time ✓ <br> It also detects a negative cycle, in which case no cheapest route exists ✓ <br> If routes between all pairs are needed and the graph is small, Floyd-Warshall is simple and takes O(V^3) time ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
