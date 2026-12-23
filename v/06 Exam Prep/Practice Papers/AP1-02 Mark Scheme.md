---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "AP1-02"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP1-02"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP1-02 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP1-02", "where": "ms", "marks": 100})
```

> [!ms] AP1-02 Mark Scheme · A-level Paper 1 · Programming, data structures and algorithms · Paper 2
> Maximum mark **100**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Multiply matching components: $2 \times 3 = 6$, $4 \times 1 = 4$. ✓ <br> Answer: $10$ ✓ | 2 | M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | At `+`: pop 2 and 8, and push 10. ✓ <br> At `*`: pop 3 and 10, and push 30. ✓ <br> Answer: $30$ ✓ | 3 | M1 M1 A1 | Final answer $30$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | The items popped are 24, 22. ✓ <br> Answer: $\texttt{37,\ 34,\ 12,\ 25}$ ✓ | 2 | M1 A1 | Final answer $\texttt{37,\ 34,\ 12,\ 25}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Each combination needs its own class, so multiply the numbers of options. ✓ <br> Answer: $24$ ✓ | 2 | M1 A1 | Final answer $24$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | p and q are separate objects. p has $59 + 9 = 68$. ✓ <br> q has $43 - 19 = 24$. ✓ <br> Answer: $\texttt{68,\ 24}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{68,\ 24}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | The superclass constructor sets `w` to $7 + 5 = 12$ and `n` to 1. ✓ <br> Then `n` becomes $1 + 8 = 9$. ✓ <br> Answer: $108$ ✓ | 3 | M1 M1 A1 | Final answer $108$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | The root is 75. ✓ <br> 75 has left child 59 and right child 94; 94 has left child 76; 59 has left child 26 and right child 68. ✓ <br> Post-order visits left, right, node. ✓ <br> Answer: $\texttt{26,\ 68,\ 59,\ 76,\ 94,\ 75}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{26,\ 68,\ 59,\ 76,\ 94,\ 75}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | f(U) = 14, f(V) = 18, f(P) = 5, f(S) = 16. ✓ <br> Answer: P ✓ | 2 | M1 A1 | Final answer $\text{P}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | 20 is less than 57: go left. ✓ <br> 20 is more than 11: go right. ✓ <br> Answer: $\texttt{57,\ 11,\ 20}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{57,\ 11,\ 20}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | S1 reads 1: go to S1. ✓ <br> S3 reads 1: go to S1. ✓ <br> Answer: $\texttt{S1}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{S1}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Answer: $50$ ✓ | 1 | B1 | Final answer $50$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | S0 reads 0: write 0, move right, go to S0. ✓ <br> S0 reads 0: write 0, move right, go to S0. ✓ <br> S1 reads 0: write 1, move left, go to Halt. ✓ <br> Answer: $\texttt{010001}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{010001}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | The matching strings are xxy, xx. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | x is passed by reference, so a changes to 10. ✓ <br> y is passed by reference, so b changes to 31. ✓ <br> Answer: $\texttt{10,\ 31}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{10,\ 31}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | The calls stop when the argument is 1 or less. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | The calls are g(10, 7), g(20, 3), g(40, 1), g(80, 0). ✓ <br> The last call is the base case, and the results are then passed back up. ✓ <br> Answer: $70$ ✓ | 3 | M1 M1 A1 | Final answer $70$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | map gives [16, 2, 12, 10, 4]. ✓ <br> filter keeps the even values: [16, 2, 12, 10, 4]. ✓ <br> Answer: $44$ ✓ | 3 | M1 M1 A1 | Final answer $44$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | $217 \operatorname{MOD} 60 = 217 - 180 = 37$. ✓ <br> Answer: $\texttt{3,\ 37}$ ✓ | 2 | M1 A1 | Final answer $\texttt{3,\ 37}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | Only the first true branch runs. ✓ <br> Answer: $38$ ✓ | 2 | M1 A1 | Final answer $38$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | `i` takes the values 3, 4, 5, 6, 7. ✓ <br> The amounts added are 0, 1, 2, 0, 1. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | `x > 8` is False. ✓ <br> Answer: $\texttt{False}$ ✓ | 2 | M1 A1 | Final answer $\texttt{False}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (e) | `w[0:4]` is `INTE`. ✓ <br> Answer: $\texttt{INTE}$ ✓ | 2 | M1 A1 | Final answer $\texttt{INTE}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | The matrix has 29 × 29 = 841 entries. ✓ <br> Each edge gives two 1s, so there are 718 ones. ✓ <br> Answer: $123$ ✓ | 3 | M1 M1 A1 | Final answer $123$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | The root is 55. ✓ <br> 55 has left child 17 and right child 74; 17 has right child 47; 74 has left child 65; 47 has left child 23; 23 has right child 43. ✓ <br> Pre-order visits node, left, right. ✓ <br> Answer: $\texttt{55,\ 17,\ 47,\ 23,\ 43,\ 74,\ 65}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{55,\ 17,\ 47,\ 23,\ 43,\ 74,\ 65}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | Visit C. ✓ <br> Visit F. ✓ <br> Answer: $\texttt{A,\ B,\ C,\ D,\ E,\ F}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{A,\ B,\ C,\ D,\ E,\ F}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | f(Q) = 15, f(T) = 19, f(U) = 15, f(R) = 9. ✓ <br> Answer: R ✓ | 2 | M1 A1 | Final answer $\text{R}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | The values just outside, 32 and 50, should be rejected. ✓ <br> Answer: $\texttt{32,\ 33,\ 49,\ 50}$ ✓ | 2 | M1 A1 | Final answer $\texttt{32,\ 33,\ 49,\ 50}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | m is the total and c the number of items below 15. ✓ <br> Work along the list, updating m and c only when the condition is true. ✓ <br> Answer: $\texttt{17,\ 2}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{17,\ 2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | Pass 2: a = 24, b = 9, c = 2. ✓ <br> Pass 4: a = 5, b = 11, c = 4. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{5,\ 11,\ 4}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{5,\ 11,\ 4}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | The output is 88, but the right total is 102. ✓ <br> Answer: $14$ ✓ | 2 | M1 A1 | Final answer $14$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (e) | Each decision doubles the number of paths. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | Compare 69 and 40: take 40. ✓ <br> Compare 76 and 73: take 73. ✓ <br> Answer: $7$ ✓ | 3 | M1 M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | $2^{14} = 16384$ and $2^{15} = 32768$, so $\lfloor \log_2 26732 \rfloor = 14$. ✓ <br> Answer: $15$ ✓ | 2 | M1 A1 | Final answer $15$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | After pass 1: 14, 7, 5, 8, 40, 23, 52. ✓ <br> After pass 2: 7, 5, 8, 14, 23, 40, 52. ✓ <br> Answer: $\texttt{7,\ 5,\ 8,\ 14,\ 23,\ 40,\ 52}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{7,\ 5,\ 8,\ 14,\ 23,\ 40,\ 52}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (d) | Smaller items: 38, 72, 29, 57. ✓ <br> Larger items: 85, 84. ✓ <br> Answer: $\texttt{38,\ 72,\ 29,\ 57,\ 78,\ 85,\ 84}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{38,\ 72,\ 29,\ 57,\ 78,\ 85,\ 84}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (e) | The time is multiplied by $k$ with $k = 4$, which is 4. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | a linear search needs up to 2 million comparisons per search ✓ <br> a binary search needs at most 21 comparisons ✓ <br> the array must be sorted first, for example with a merge sort in $O(n \log n)$ time ✓ <br> the sorting cost is paid once and is shared over thousands of searches, so it is worth it ✓ <br> new records must be inserted in the right place, which means shifting items and costs $O(n)$ ✓ <br> if records change very often, another structure such as a hash table or a balanced tree may be better ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
