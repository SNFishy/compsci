---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y2-06"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y2-06"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y2-06 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y2-06", "where": "ms", "marks": 80})
```

> [!ms] Y2-06 Mark Scheme · University Year 2 examination · Paper 6
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | After item 2, the best values for capacities 0 to 6 are 0, 0, 0, 0, 20, 20, 20. ✓ <br> After item 4, the best values for capacities 0 to 6 are 0, 0, 15, 15, 20, 20, 35. ✓ <br> Correct method shown ✓ <br> Answer: $35$ ✓ | 4 | M1 M1 M1 A1 | Final answer $35$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | RTTVAR = 0.75 × 4 + 0.25 × 120 = 33 ms. ✓ <br> SRTT = 0.875 × 80 + 0.125 × 200 = 95 ms. ✓ <br> Answer: $227\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $227\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Window in bits: 64000 × 8 = 512000. ✓ <br> Per round trip: 512000 / 0.05 s = 10.24 Mbit/s. ✓ <br> Answer: $10.24\text{ Mbit/s}$ ✓ | 3 | M1 M1 A1 | Final answer $10.24\text{ Mbit/s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | 9001 divided by 1024 is 8 remainder 809, so it is page 8 with offset 809. ✓ <br> The frame starts at 8 x 1024 = 8192. ✓ <br> Answer: $9{,}001$ ✓ | 3 | M1 M1 A1 | Final answer $9{,}001$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Faults add 2000000 / 10000 = 200 ns on average. ✓ <br> The rest add (1 - 1/10000) x 80, which is about 80 ns. ✓ <br> Answer: $280\text{ ns}$ ✓ | 3 | M1 M1 A1 | Final answer $280\text{ ns}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Follow the waits from each thread and look for a cycle. ✓ <br> The cycle contains T1, T2, T3, T6. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | put: the buffer holds 4. ✓ <br> put: the buffer is full, so this producer waits. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Timeline: A 0-7, B 7-11, C 11-14. ✓ <br> The waiting times are A 0, B 7, C 11. ✓ <br> Correct method shown ✓ <br> Answer: $6$ ✓ | 4 | M1 M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Next estimate = alpha x last burst + (1 - alpha) x last estimate. ✓ <br> 0.75 x 11 + 0.25 x 19 = 13. ✓ <br> Answer: $10.75\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $10.75\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Use the definition of waiting time. ✓ <br> Answer: $16$ ✓ | 2 | M1 A1 | Final answer $16$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Pointers per block: 4096 / 4 = 1024. ✓ <br> Single indirect: 1024 blocks. Double indirect: 1024 × 1024 = 1048576 blocks. ✓ <br> Answer: $1{,}049{,}612$ ✓ | 3 | M1 M1 A1 | Final answer $1{,}049{,}612$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | One revolution takes 60000 / 6000 = 10 ms, so the average rotational delay is 5 ms. ✓ <br> Transfer: 500000 / 125000000 s = 4 ms. ✓ <br> Answer: $15\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $15\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | `0101` XOR `1111` = `1010`. ✓ <br> Answer: $\texttt{1101}$ ✓ | 2 | M1 A1 | Final answer $\texttt{1101}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | Written to flash: 100 + 300 = 400 GB. ✓ <br> Answer: $4$ ✓ | 2 | M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | Divide: 233587 / 128 = 1824.898. ✓ <br> Answer: $1{,}825$ ✓ | 2 | M1 A1 | Final answer $1{,}825$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | Without buffering: 22000 x 400 ns = 8.8 ms. ✓ <br> With buffering there are 110 calls (counted as an average), which cost 0.044 ms. ✓ <br> Answer: $8.756\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $8.756\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | One period is 200 + 1 = 201 microseconds. ✓ <br> Answer: $0.4975\text{ percent}$ ✓ | 2 | M1 A1 | Final answer $0.4975\text{ percent}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | The exit codes are 4, 7, 10, 13. ✓ <br> The parent collects each code once, in any order. ✓ <br> Answer: $34$ ✓ | 3 | M1 M1 A1 | Final answer $34$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | Distance 1: B, C, F. ✓ <br> Distance 3: D. ✓ <br> Answer: $\texttt{E,\ B,\ C,\ F,\ A,\ D}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{E,\ B,\ C,\ F,\ A,\ D}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | The search visits G, C, A, B, D, F, E, backtracking when all neighbours have been visited. ✓ <br> A vertex finishes after all the vertices visited from it. ✓ <br> Answer: $\texttt{D,\ F,\ B,\ A,\ E,\ C,\ G}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{D,\ F,\ B,\ A,\ E,\ C,\ G}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | The route through 4 costs 9 + 12 = 21. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | Two vertices are in the same component if each can reach the other. ✓ <br> The components are {A, D}, {B}, {C}, {E}. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | Take items in decreasing order of value per kilogram: D 14, A 13, B 12, C 2. ✓ <br> Take 2 kg of D, worth 28. ✓ <br> Take 9 kg of A, worth 117. ✓ <br> Answer: $145$ ✓ | 4 | M1 M1 M1 A1 | Final answer $145$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | The job with deadline 5 finishes at 3, so its lateness is 0. ✓ <br> The job with deadline 11 finishes at 9, so its lateness is 0. ✓ <br> The job with deadline 15 finishes at 13, so its lateness is 0. ✓ <br> Answer: $0$ ✓ | 4 | M1 M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | Join 11 and 13 to get 24. ✓ <br> Join 26 and 47 to get 73. ✓ <br> Correct method shown ✓ <br> Answer: $157$ ✓ | 4 | M1 M1 M1 A1 | Final answer $157$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | Share as little mutable data as possible, for example by passing messages through queues ✓ <br> Protect each piece of shared data with one particular lock and use it for every access ✓ <br> Keep a check and the update that depends on it in the same critical section ✓ <br> Acquire several locks in one fixed order so that circular wait cannot happen ✓ <br> Keep critical sections short and avoid slow operations while holding a lock ✓ <br> Do not rely on testing alone, because bad timings may be very rare ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
