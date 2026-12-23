---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "AP1-05"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP1-05"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP1-05 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP1-05", "where": "ms", "marks": 100})
```

> [!ms] AP1-05 Mark Scheme · A-level Paper 1 · Programming, data structures and algorithms · Paper 5
> Maximum mark **100**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | After enqueuing 1, the rear is at $(1 + 1) \bmod 6 = 2$. ✓ <br> After dequeuing 4, the front is at $(4 + 4) \bmod 6 = 2$. ✓ <br> Answer: $\texttt{2,\ 2}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{2,\ 2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | The items popped are 26, 7, 8. ✓ <br> Answer: $\texttt{47,\ 36}$ ✓ | 2 | M1 A1 | Final answer $\texttt{47,\ 36}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | In reverse Polish it is `8 4 5 + 5 - *`. ✓ <br> Answer: $\texttt{8\ 4\ 5\ +\ 5\ -\ *}$ ✓ | 2 | M1 A1 | Final answer $\texttt{8\ 4\ 5\ +\ 5\ -\ *}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | S0 reads 0: write 0, move right, go to S0. ✓ <br> S0 reads B: write B, move left, go to S1. ✓ <br> S1 reads 0: write 1, move left, go to Halt. ✓ <br> Answer: $\texttt{0011000}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{0011000}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | S0 reads 0: go to S3. ✓ <br> S2 reads 0: go to S0. ✓ <br> Answer: $\texttt{S0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{S0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Inside f, x becomes $1 \times 4 = 4$ and the function returns $4 + 4 = 8$. ✓ <br> `global x` means the main program's x is changed. ✓ <br> Answer: $\texttt{4,\ 8}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{4,\ 8}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | x is passed by reference, so a changes to 18. ✓ <br> y is passed by reference, so b changes to 28. ✓ <br> Answer: $\texttt{18,\ 28}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{18,\ 28}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | The calls stop when the argument is 0 or less. ✓ <br> Answer: $36$ ✓ | 2 | M1 A1 | Final answer $36$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Each combination needs its own class, so multiply the numbers of options. ✓ <br> Answer: $126$ ✓ | 2 | M1 A1 | Final answer $126$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | The superclass constructor sets `w` to $18 + 2 = 20$ and `n` to 1. ✓ <br> Then `n` becomes $1 + 9 = 10$. ✓ <br> Answer: $200$ ✓ | 3 | M1 M1 A1 | Final answer $200$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Q overrides f, giving $3 \times 9 = 27$. ✓ <br> R has no f of its own, so it inherits P's version. ✓ <br> Answer: $\texttt{14,\ 14,\ 14,\ 14}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{14,\ 14,\ 14,\ 14}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Each swap of neighbours fixes exactly one pair that is in the wrong order, so count those pairs. ✓ <br> Smaller items to the right of each item: 24 has 3, 6 has 0, 32 has 3, 17 has 1, 13 has 0, 29 has 0. ✓ <br> Answer: $7$ ✓ | 3 | M1 M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | lo = 8, hi = 14, mid = 11: compare with 84. ✓ <br> lo = 12, hi = 12, mid = 12: compare with 86. ✓ <br> Answer: $\texttt{58,\ 84,\ 89,\ 86}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{58,\ 84,\ 89,\ 86}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | $2^{13} = 8192$ and $2^{14} = 16384$, so $\lfloor \log_2 9942 \rfloor = 13$. ✓ <br> Answer: $14$ ✓ | 2 | M1 A1 | Final answer $14$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | The root is 47. ✓ <br> 47 has left child 15 and right child 62; 15 has right child 34; 34 has left child 20 and right child 43; 20 has left child 19 and right child 29. ✓ <br> Post-order visits left, right, node. ✓ <br> Answer: $\texttt{19,\ 29,\ 20,\ 43,\ 34,\ 15,\ 62,\ 47}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{19,\ 29,\ 20,\ 43,\ 34,\ 15,\ 62,\ 47}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | Left subtree: T, E, D. ✓ <br> Right subtree: F. ✓ <br> Answer: $\texttt{T,\ E,\ D,\ F,\ L}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{T,\ E,\ D,\ F,\ L}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | Each edge is counted twice, so divide by 2. ✓ <br> Answer: $1{,}770$ ✓ | 2 | M1 A1 | Final answer $1{,}770$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | `w[1]` is `A`. ✓ <br> Answer: $\texttt{RDWA}$ ✓ | 2 | M1 A1 | Final answer $\texttt{RDWA}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | The loop runs while x is less than 42. ✓ <br> x takes the values 4, 12, 28, 60. ✓ <br> Answer: $\texttt{3,\ 60}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{3,\ 60}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | Only the first true branch runs. ✓ <br> Answer: $21$ ✓ | 2 | M1 A1 | Final answer $21$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | `x + y == 8` is True. ✓ <br> Answer: $\texttt{True}$ ✓ | 2 | M1 A1 | Final answer $\texttt{True}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (e) | The expression adds the first digit to the last digit. ✓ <br> Answer: $16$ ✓ | 2 | M1 A1 | Final answer $16$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | The values just outside, 25 and 69, should be rejected. ✓ <br> Answer: $\texttt{25,\ 26,\ 68,\ 69}$ ✓ | 2 | M1 A1 | Final answer $\texttt{25,\ 26,\ 68,\ 69}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | m is the largest item so far and c counts how many times it is replaced. ✓ <br> Work along the list, updating m and c only when the condition is true. ✓ <br> Answer: $\texttt{29,\ 3}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{29,\ 3}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | The output is 26, but the right total is 35. ✓ <br> Answer: $9$ ✓ | 2 | M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | Pass 1: a = 10, b = 6, c = 1. ✓ <br> Pass 2: a = 4, b = 7, c = 2. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{4,\ 7,\ 2}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{4,\ 7,\ 2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | The matching strings are qpq, pppq. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | S0 reads 1: go to S3. ✓ <br> S3 reads 0: go to S1. ✓ <br> Answer: $\texttt{S1}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{S1}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | There are 2 choices for each of the 3 positions. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (d) | S0 reads 0: write 0, move right, go to S0. ✓ <br> S0 reads B: write B, move left, go to S1. ✓ <br> S1 reads 0: write 1, move left, go to Halt. ✓ <br> Answer: $\texttt{01100}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{01100}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (e) | Answer: $48$ ✓ | 1 | B1 | Final answer $48$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | f(1) = 5. ✓ <br> f(2) = 9. ✓ <br> Answer: $15$ ✓ | 3 | M1 M1 A1 | Final answer $15$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (b) | $g(7) = 41$. ✓ <br> Answer: $127$ ✓ | 2 | M1 A1 | Final answer $127$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (c) | Inside f, x becomes $1 \times 3 = 3$ and the function returns $3 + 9 = 12$. ✓ <br> `global x` means the main program's x is changed. ✓ <br> Answer: $\texttt{3,\ 12}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{3,\ 12}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (d) | map gives [9, 15, 39, 6, 30]. ✓ <br> filter keeps the even values: [6, 30]. ✓ <br> Answer: $36$ ✓ | 3 | M1 M1 A1 | Final answer $36$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (e) | The calls stop when the argument is 1 or less. ✓ <br> Answer: $34$ ✓ | 2 | M1 A1 | Final answer $34$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 11
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 11 (a) | The project is safety-critical, so risks must be identified and reduced ✓ <br> The spiral model suits it because each cycle includes risk analysis ✓ <br> Waterfall could also suit, as requirements are stable and full documentation is needed ✓ <br> Black-box testing should check every requirement, with boundary and erroneous data such as doses just over the limit ✓ <br> White-box testing should make sure that every branch of the code has been run ✓ <br> Acceptance testing by hospital staff is needed before use, while an ordinary public beta test would be unsafe ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
