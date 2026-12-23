---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "AP1-07"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP1-07"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP1-07 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP1-07", "where": "ms", "marks": 100})
```

> [!ms] AP1-07 Mark Scheme · A-level Paper 1 · Programming, data structures and algorithms · Paper 7
> Maximum mark **100**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | There are $2^{8} = 256$ paths. ✓ <br> Answer: $1{,}024$ ✓ | 2 | M1 A1 | Final answer $1{,}024$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | The values just outside, 10 and 88, should be rejected. ✓ <br> Answer: $\texttt{10,\ 11,\ 87,\ 88}$ ✓ | 2 | M1 A1 | Final answer $\texttt{10,\ 11,\ 87,\ 88}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | The output is 77, but the right total is 90. ✓ <br> Answer: $13$ ✓ | 2 | M1 A1 | Final answer $13$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Smaller items: 27, 40, 13, 26. ✓ <br> Larger items: 59, 62, 76. ✓ <br> Answer: $\texttt{27,\ 40,\ 13,\ 26,\ 57,\ 59,\ 62,\ 76}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{27,\ 40,\ 13,\ 26,\ 57,\ 59,\ 62,\ 76}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | $2^{12} = 4096$ and $2^{13} = 8192$, so $\lfloor \log_2 5261 \rfloor = 12$. ✓ <br> Answer: $13$ ✓ | 2 | M1 A1 | Final answer $13$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | Compare 63 and 45: take 45. ✓ <br> Compare 67 and 73: take 67. ✓ <br> Answer: $7$ ✓ | 3 | M1 M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | m is the largest item so far and c counts how many times it is replaced. ✓ <br> Work along the list, updating m and c only when the condition is true. ✓ <br> Answer: $\texttt{38,\ 2}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{38,\ 2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | There are $2^{5} = 32$ paths. ✓ <br> Answer: $128$ ✓ | 2 | M1 A1 | Final answer $128$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | The values just outside, -1 and 88, should be rejected. ✓ <br> Answer: $\texttt{-1,\ 0,\ 87,\ 88}$ ✓ | 2 | M1 A1 | Final answer $\texttt{-1,\ 0,\ 87,\ 88}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | The output is 117, but the right total is 133. ✓ <br> Answer: $16$ ✓ | 2 | M1 A1 | Final answer $16$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | `y <= 9` is True. ✓ <br> Answer: $\texttt{False}$ ✓ | 2 | M1 A1 | Final answer $\texttt{False}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | `i` takes the values 1, 2, 3, 4. ✓ <br> The amounts added are 1, 2, 3, 4. ✓ <br> Answer: $10$ ✓ | 3 | M1 M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | The expression adds the first digit to the last digit. ✓ <br> Answer: $6$ ✓ | 2 | M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | $51 \operatorname{MOD} 12 = 51 - 48 = 3$. ✓ <br> Answer: $\texttt{4,\ 3}$ ✓ | 2 | M1 A1 | Final answer $\texttt{4,\ 3}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | f(Q) = 15, f(V) = 16, f(P) = 20, f(T) = 17. ✓ <br> Answer: Q ✓ | 2 | M1 A1 | Final answer $\text{Q}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | 9 is less than 74: go left. ✓ <br> 9 is less than 10: go left. ✓ <br> Answer: $\texttt{74,\ 45,\ 10,\ 9}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{74,\ 45,\ 10,\ 9}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Visit B (2): no change. ✓ <br> Visit C (10): no change. ✓ <br> Visit E (21): no change. ✓ <br> Answer: $21$ ✓ | 4 | M1 M1 M1 A1 | Final answer $21$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | S1 reads 0: output 1, go to S2. ✓ <br> S1 reads 0: output 1, go to S2. ✓ <br> Answer: $\texttt{001101}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{001101}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | S0 reads 0: write 0, move right, go to S0. ✓ <br> S1 reads 1: write 0, move left, go to S1. ✓ <br> S1 reads 0: write 1, move left, go to Halt. ✓ <br> Answer: $\texttt{010100}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{010100}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | S0 reads 1: go to S1. ✓ <br> S0 reads 0: go to S0. ✓ <br> Answer: $\texttt{S0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{S0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | The new node takes over that pointer, so its Next is 0. ✓ <br> Then index 3 points to the new node at 5. ✓ <br> Answer: $\texttt{0,\ 5}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 5}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | $98 \bmod 13 = 7$, so 98 goes in 7. ✓ <br> $85 \bmod 13 = 7$, which is taken, so 85 moves along to 10. ✓ <br> $55 \bmod 13 = 3$, so 55 goes in 3. ✓ <br> Answer: $\texttt{9,\ 7,\ 8,\ 10,\ 3}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{9,\ 7,\ 8,\ 10,\ 3}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | At `+`: pop 7 and 1, and push 8. ✓ <br> At `*`: pop 8 and 9, and push 72. ✓ <br> Answer: $72$ ✓ | 3 | M1 M1 A1 | Final answer $72$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | For an A object, g gives 16, so h gives $16 \times 5 = 80$. ✓ <br> B inherits h, but `self.g()` finds B's own g first, which gives 13. ✓ <br> Answer: $\texttt{80,\ 65}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{80,\ 65}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | $4 + 4 + 4 = 12$ option classes. ✓ <br> Answer: $13$ ✓ | 2 | M1 A1 | Final answer $13$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | The superclass constructor sets `w` to $10 + 2 = 12$ and `n` to 1. ✓ <br> Then `n` becomes $1 + 9 = 10$. ✓ <br> Answer: $120$ ✓ | 3 | M1 M1 A1 | Final answer $120$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | Q overrides f, giving $6 \times 7 = 42$. ✓ <br> R has no f of its own, so it inherits P's version. ✓ <br> Answer: $\texttt{8,\ 8,\ 8,\ 8}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{8,\ 8,\ 8,\ 8}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | The calls stop when the argument is 1 or less. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | f(1) = 11. ✓ <br> f(3) = 47. ✓ <br> Answer: $95$ ✓ | 3 | M1 M1 A1 | Final answer $95$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | x is passed by value, so a stays at 15. ✓ <br> y is passed by reference, so b changes to 20. ✓ <br> Answer: $\texttt{15,\ 20}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{15,\ 20}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (d) | filter keeps [10, 14]. ✓ <br> map gives [1, 5]. ✓ <br> Answer: $6$ ✓ | 3 | M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | After inserting 69: 36, 55, 69, 37, 24, 31, 46. ✓ <br> After inserting 24: 24, 36, 37, 55, 69, 31, 46. ✓ <br> Answer: $\texttt{24,\ 36,\ 37,\ 55,\ 69,\ 31,\ 46}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{24,\ 36,\ 37,\ 55,\ 69,\ 31,\ 46}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (b) | count goes up by 1 for each halving. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (c) | The time is multiplied by $k^3$ with $k = 4$, which is 64. ✓ <br> Answer: $1{,}600$ ✓ | 2 | M1 A1 | Final answer $1{,}600$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (d) | $2^{13} = 8192$ and $2^{14} = 16384$, so $\lfloor \log_2 10000 \rfloor = 13$. ✓ <br> Answer: $14$ ✓ | 2 | M1 A1 | Final answer $14$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (e) | After pass 1: 5, 23, 30, 6, 45, 12, 40, 59. ✓ <br> Answer: $\texttt{5,\ 23,\ 30,\ 6,\ 45,\ 12,\ 40,\ 59}$ ✓ | 2 | M1 A1 | Final answer $\texttt{5,\ 23,\ 30,\ 6,\ 45,\ 12,\ 40,\ 59}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 11
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 11 (a) | a linear search needs up to 2 million comparisons per search ✓ <br> a binary search needs at most 21 comparisons ✓ <br> the array must be sorted first, for example with a merge sort in $O(n \log n)$ time ✓ <br> the sorting cost is paid once and is shared over thousands of searches, so it is worth it ✓ <br> new records must be inserted in the right place, which means shifting items and costs $O(n)$ ✓ <br> if records change very often, another structure such as a hash table or a balanced tree may be better ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
