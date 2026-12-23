---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y2-14"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-14"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-14 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-14", "where": "ms", "marks": 80})
```

> [!ms] Y2-14 Mark Scheme · University Year 2 examination · Paper 14
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The search visits D, C, A, B, E, F, G, backtracking when all neighbours have been visited. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{D,\ C,\ A,\ B,\ E,\ F,\ G}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{D,\ C,\ A,\ B,\ E,\ F,\ G}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Two vertices are in the same component if each can reach the other. ✓ <br> The components are {A, B, C, E}, {D}. ✓ <br> Answer: $2$ ✓ | 3 | M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | The worst case is that every thread holds 2 and waits for one more. ✓ <br> That uses 3 x 2 = 6 resources. ✓ <br> Answer: $7$ ✓ | 3 | M1 M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | A reads 8. ✓ <br> B writes 8 + 7 = 15. ✓ <br> Answer: $15$ ✓ | 3 | M1 M1 A1 | Final answer $15$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | In binary: 000100001 000111001 111110111 000110101101. ✓ <br> The level 2 index is 000111001. ✓ <br> Answer: $57$ ✓ | 3 | M1 M1 A1 | Final answer $57$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The page size is 2^13 bytes, so the offset has 13 bits. ✓ <br> Answer: $11$ ✓ | 2 | M1 A1 | Final answer $11$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | The reach is the number of entries times the page size. ✓ <br> Answer: $1{,}024$ ✓ | 2 | M1 A1 | Final answer $1{,}024$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | After item 1, the best values for capacities 0 to 5 are 0, 0, 0, 0, 0, 0. ✓ <br> After item 2, the best values for capacities 0 to 5 are 0, 0, 0, 0, 0, 15. ✓ <br> After item 3, the best values for capacities 0 to 5 are 0, 0, 0, 0, 0, 15. ✓ <br> Answer: $15$ ✓ | 4 | M1 M1 M1 A1 | Final answer $15$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | W(n) = W(n-1) + W(n-2) + W(n-4), with W(0) = 1 and W of a negative number equal to 0. ✓ <br> W(0) to W(10) are 1, 1, 2, 3, 6, 10, 18, 31, 55, 96, 169. ✓ <br> Answer: $169$ ✓ | 3 | M1 M1 A1 | Final answer $169$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Divide: 466537 / 128 = 3644.82. ✓ <br> Answer: $3{,}645$ ✓ | 2 | M1 A1 | Final answer $3{,}645$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | The exit codes are 5, 11, 17. ✓ <br> The parent collects each code once, in any order. ✓ <br> Answer: $33$ ✓ | 3 | M1 M1 A1 | Final answer $33$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Count all the processes first. ✓ <br> Only the child goes on to the next fork, so each of the 3 forks adds one process: 3 + 1 = 4. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Block number within the file: 11625770 // 1024 = 11353. ✓ <br> Blocks 0 to 11 are direct, 12 to 267 are single indirect, and later ones are double indirect. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | One revolution takes 60000 / 5400 = 11.11 ms, so the average rotational delay is 5.556 ms. ✓ <br> Transfer: 2000000 / 160000000 s = 12.5 ms. ✓ <br> Answer: $28.06\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $28.06\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | The entry for 21 is 6. ✓ <br> Answer: $\texttt{2,\ 23,\ 14,\ 8,\ 21,\ 6}$ ✓ | 2 | M1 A1 | Final answer $\texttt{2,\ 23,\ 14,\ 8,\ 21,\ 6}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | Through C: 1 + 10 = 11. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | Data: 4120 - 20 = 4100 bytes. ✓ <br> Largest data per fragment: 1000 - 20 = 980, rounded down to a multiple of 8, gives 976 bytes. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | The next network starts 1024 addresses later, and the broadcast address is one before that. ✓ <br> Answer: $\texttt{172.26.11.255}$ ✓ | 2 | M1 A1 | Final answer $\texttt{172.26.11.255}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | 5 host bits give 30 hosts, which is enough. ✓ <br> Answer: $27$ ✓ | 2 | M1 A1 | Final answer $27$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | Join 14 and 24 to get 38. ✓ <br> Join 38 and 54 to get 92. ✓ <br> Correct method shown ✓ <br> Answer: $198$ ✓ | 4 | M1 M1 M1 A1 | Final answer $198$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | The job with deadline 11 finishes at 1, so its lateness is 0. ✓ <br> The job with deadline 15 finishes at 11, so its lateness is 0. ✓ <br> The job with deadline 19 finishes at 20, so its lateness is 1. ✓ <br> Answer: $1$ ✓ | 4 | M1 M1 M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | Largest first gives 12, 12, 1, 1, 1, 1, 1, 1, 1, which is 9 coins. ✓ <br> The best possible payment uses 4 coins. ✓ <br> Correct method shown ✓ <br> Answer: $5$ ✓ | 4 | M1 M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | Each period of 10 + 0.2 = 10.2 ms has 10 ms of useful work. ✓ <br> Answer: $98.04\text{ percent}$ ✓ | 2 | M1 A1 | Final answer $98.04\text{ percent}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | Timeline: A 0-3, B 3-6, C 6-9, D 9-12, B 12-15, C 15-18, D 18-19, C 19-20. ✓ <br> The waiting times are A 0, B 9, C 13, D 15. ✓ <br> Correct method shown ✓ <br> Correct method shown ✓ <br> Answer: $9.25$ ✓ | 5 | M1 M1 M1 M1 A1 | Final answer $9.25$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | Next estimate = alpha x last burst + (1 - alpha) x last estimate. ✓ <br> 0.8 x 11 + 0.2 x 15 = 11.8. ✓ <br> Answer: $3.96\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $3.96\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (d) | Use the definition of waiting time. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | State the greedy rule and the exact aim ✓ <br> Look for a counterexample with small inputs, because one is enough to reject the rule ✓ <br> If none is found, try to prove the greedy-choice property with an exchange argument ✓ <br> Check for optimal substructure, so that the remaining problem has the same form ✓ <br> If the rule fails, use dynamic programming or accept an approximate answer with a proved bound ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
