---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "AP1-06"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP1-06"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP1-06 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP1-06", "where": "ms", "marks": 100})
```

> [!ms] AP1-06 Mark Scheme · A-level Paper 1 · Programming, data structures and algorithms · Paper 6
> Maximum mark **100**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The calls are g(76, 21), g(21, 13), g(13, 8), g(8, 5), g(5, 3), g(3, 2), g(2, 1), g(1, 0). ✓ <br> The last call is the base case, and the results are then passed back up. ✓ <br> Answer: $1$ ✓ | 3 | M1 M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | x is passed by value, so a stays at 13. ✓ <br> y is passed by reference, so b changes to 58. ✓ <br> Answer: $\texttt{13,\ 58}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{13,\ 58}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | count goes up by 1 for each halving. ✓ <br> Answer: $9$ ✓ | 2 | M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Compare 27 and 51: take 27. ✓ <br> Compare 54 and 57: take 54. ✓ <br> Answer: $6$ ✓ | 3 | M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | Each swap of neighbours fixes exactly one pair that is in the wrong order, so count those pairs. ✓ <br> Smaller items to the right of each item: 35 has 4, 1 has 0, 12 has 1, 9 has 0, 27 has 0. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | S0 reads 0: go to S0. ✓ <br> S0 reads 0: go to S0. ✓ <br> Answer: $\texttt{S0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{S0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Answer: $16$ ✓ | 1 | B1 | Final answer $16$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | S0 reads 1: output 0, go to S0. ✓ <br> S0 reads 1: output 0, go to S0. ✓ <br> Answer: $\texttt{10000}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{10000}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | The matching strings are qp. ✓ <br> Answer: $1$ ✓ | 2 | M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | `i` takes the values 4, 5, 6, 7, 8, 9. ✓ <br> The amounts added are 1, 2, 0, 1, 2, 0. ✓ <br> Answer: $6$ ✓ | 3 | M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | The inner loop makes 5, 5, 5, 5 passes for i = 0 to 3. ✓ <br> Answer: $20$ ✓ | 2 | M1 A1 | Final answer $20$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | The expression removes two digits, then takes the next one. ✓ <br> Answer: $7$ ✓ | 2 | M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | The loop runs while x is less than 218. ✓ <br> x takes the values 4, 11, 25, 53, 109, 221. ✓ <br> Answer: $\texttt{5,\ 221}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{5,\ 221}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | The superclass constructor sets `w` to $2 + 5 = 7$ and `n` to 1. ✓ <br> Then `n` becomes $1 + 3 = 4$. ✓ <br> Answer: $28$ ✓ | 3 | M1 M1 A1 | Final answer $28$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Q overrides f, giving $7 \times 8 = 56$. ✓ <br> R has no f of its own, so it inherits P's version. ✓ <br> Answer: $\texttt{14,\ 56,\ 14,\ 14}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{14,\ 56,\ 14,\ 14}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | For an A object, g gives 6, so h gives $6 \times 4 = 24$. ✓ <br> B inherits h, but `self.g()` finds B's own g first, which gives 17. ✓ <br> Answer: $\texttt{24,\ 68}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{24,\ 68}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Each combination needs its own class, so multiply the numbers of options. ✓ <br> Answer: $36$ ✓ | 2 | M1 A1 | Final answer $36$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | The time is multiplied by $k^3$ with $k = 2$, which is 8. ✓ <br> Answer: $200$ ✓ | 2 | M1 A1 | Final answer $200$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | $2^{7} = 128$ and $2^{8} = 256$, so $\lfloor \log_2 246 \rfloor = 7$. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | The outer loop runs 8 times. ✓ <br> Answer: $32$ ✓ | 2 | M1 A1 | Final answer $32$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | Each swap of neighbours fixes exactly one pair that is in the wrong order, so count those pairs. ✓ <br> Smaller items to the right of each item: 24 has 4, 9 has 0, 22 has 1, 19 has 0, 23 has 0. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (e) | After inserting 35: 30, 35, 49, 26, 57, 33, 5, 48. ✓ <br> After inserting 57: 26, 30, 35, 49, 57, 33, 5, 48. ✓ <br> Answer: $\texttt{26,\ 30,\ 35,\ 49,\ 57,\ 33,\ 5,\ 48}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{26,\ 30,\ 35,\ 49,\ 57,\ 33,\ 5,\ 48}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | The output is 95, but the right total is 110. ✓ <br> Answer: $15$ ✓ | 2 | M1 A1 | Final answer $15$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | Pass 3: a = 39, b = 5, c = 3. ✓ <br> Pass 6: a = 21, b = 8, c = 6. ✓ <br> Pass 8: a = 4, b = 10, c = 8. ✓ <br> Answer: $\texttt{4,\ 10,\ 8}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{4,\ 10,\ 8}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | m adds up the rises between neighbouring items and c counts the rises. ✓ <br> Work along the list, updating m and c only when the condition is true. ✓ <br> Answer: $\texttt{30,\ 3}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{30,\ 3}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | The values just outside, 30 and 47, should be rejected. ✓ <br> Answer: $\texttt{30,\ 31,\ 46,\ 47}$ ✓ | 2 | M1 A1 | Final answer $\texttt{30,\ 31,\ 46,\ 47}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (e) | Each decision doubles the number of paths. ✓ <br> Answer: $512$ ✓ | 2 | M1 A1 | Final answer $512$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | At `-`: pop 4 and 3, and push -1. ✓ <br> At `*`: pop -1 and 7, and push -7. ✓ <br> Answer: $-7$ ✓ | 3 | M1 M1 A1 | Final answer $-7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | The items popped are 38, 3. ✓ <br> Answer: $\texttt{45,\ 36,\ 31,\ 12}$ ✓ | 2 | M1 A1 | Final answer $\texttt{45,\ 36,\ 31,\ 12}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | Start at index 4. ✓ <br> The indexes visited are 4, 0, 1, 2, 3. ✓ <br> Answer: $\texttt{Cat,\ Rat,\ Yak,\ Bee,\ Hen}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{Cat,\ Rat,\ Yak,\ Bee,\ Hen}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | After enqueuing 1, the rear is at $(1 + 1) \bmod 7 = 2$. ✓ <br> After dequeuing 2, the front is at $(0 + 2) \bmod 7 = 2$. ✓ <br> Answer: $\texttt{2,\ 2}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{2,\ 2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (e) | Address = start + index × size. ✓ <br> Answer: $4{,}164$ ✓ | 2 | M1 A1 | Final answer $4{,}164$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | Visit C (2): E = 12. ✓ <br> Visit B (6): F = 9. ✓ <br> Visit E (12): no change. ✓ <br> Answer: $12$ ✓ | 4 | M1 M1 M1 A1 | Final answer $12$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | 68 is more than 41: go right. ✓ <br> 68 is more than 65: go right. ✓ <br> Answer: $\texttt{39,\ 41,\ 91,\ 56,\ 65,\ 68}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{39,\ 41,\ 91,\ 56,\ 65,\ 68}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | f(W) = 21, f(S) = 7, f(R) = 14, f(T) = 11. ✓ <br> Answer: S ✓ | 2 | M1 A1 | Final answer $\text{S}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (d) | Each edge is counted twice, so divide by 2. ✓ <br> Answer: $1{,}081$ ✓ | 2 | M1 A1 | Final answer $1{,}081$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (e) | f(P) = 25, f(W) = 9, f(R) = 19, f(Q) = 13. ✓ <br> Answer: W ✓ | 2 | M1 A1 | Final answer $\text{W}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | The structure is recursive, as each folder contains smaller folders, so recursion matches it naturally ✓ <br> The recursive code is shorter and easier to read ✓ <br> An iterative version would need its own stack to remember folders still to visit ✓ <br> Each recursive call uses a stack frame, so very deep nesting could cause a stack overflow ✓ <br> Overall recursion is suitable because folders are rarely nested deeply enough for this to matter ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
