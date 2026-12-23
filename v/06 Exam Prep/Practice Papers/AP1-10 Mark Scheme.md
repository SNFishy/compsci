---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "AP1-10"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP1-10"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP1-10 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP1-10", "where": "ms", "marks": 100})
```

> [!ms] AP1-10 Mark Scheme · A-level Paper 1 · Programming, data structures and algorithms · Paper 10
> Maximum mark **100**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The calls stop when the argument is 1 or less. ✓ <br> Answer: $9$ ✓ | 2 | M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Inside f, x becomes $8 \times 4 = 32$ and the function returns $32 + 1 = 33$. ✓ <br> That x is local, so the main program's x is still 18. ✓ <br> Answer: $\texttt{18,\ 33}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{18,\ 33}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | $g(2) = 5$. ✓ <br> Answer: $16$ ✓ | 2 | M1 A1 | Final answer $16$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | f(T) = 22, f(U) = 6, f(P) = 16, f(R) = 4. ✓ <br> Answer: R ✓ | 2 | M1 A1 | Final answer $\text{R}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Visit A. ✓ <br> Visit F. ✓ <br> Answer: $\texttt{D,\ C,\ A,\ B,\ E,\ F}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{D,\ C,\ A,\ B,\ E,\ F}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | Visit B (2): D = 16, E = 11. ✓ <br> Visit D (8): no change. ✓ <br> Visit E (11): no change. ✓ <br> Answer: $11$ ✓ | 4 | M1 M1 M1 A1 | Final answer $11$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Answer: $25$ ✓ | 1 | B1 | Final answer $25$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The matching strings are y. ✓ <br> Answer: $1$ ✓ | 2 | M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | S1 reads 1: write 1, move right, go to S0. ✓ <br> S1 reads B: write 1, move right, go to Halt. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{1111}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{1111}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | S0 reads 1: output 0, go to S1. ✓ <br> S1 reads 1: output 1, go to S1. ✓ <br> Answer: $\texttt{10011}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{10011}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | `y <= 7` is True. ✓ <br> Answer: $\texttt{True}$ ✓ | 2 | M1 A1 | Final answer $\texttt{True}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | The expression removes two digits, then takes the next one. ✓ <br> Answer: $1$ ✓ | 2 | M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | $63 \operatorname{MOD} 7 = 63 - 63 = 0$. ✓ <br> Answer: $\texttt{9,\ 0}$ ✓ | 2 | M1 A1 | Final answer $\texttt{9,\ 0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | `w[2]` is `C`. ✓ <br> Answer: $\texttt{CCRYP}$ ✓ | 2 | M1 A1 | Final answer $\texttt{CCRYP}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (e) | The inner loop makes 0, 1, 2, 3, 4 passes for i = 0 to 4. ✓ <br> Answer: $10$ ✓ | 2 | M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | At `+`: pop 5 and 2, and push 7. ✓ <br> At `-`: pop 16 and 7, and push -9. ✓ <br> Answer: $-9$ ✓ | 3 | M1 M1 A1 | Final answer $-9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | $27 \bmod 13 = 1$, so 27 goes in 1. ✓ <br> $10 \bmod 13 = 10$, which is taken, so 10 moves along to 11. ✓ <br> $44 \bmod 13 = 5$, so 44 goes in 5. ✓ <br> Answer: $\texttt{10,\ 1,\ 2,\ 11,\ 5}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{10,\ 1,\ 2,\ 11,\ 5}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Items before it: $2 \times 20 + 13 = 53$. ✓ <br> Correct method shown ✓ <br> Answer: $8{,}153$ ✓ | 3 | M1 M1 A1 | Final answer $8{,}153$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Smaller items: 2, 23, 29. ✓ <br> Larger items: 55, 77, 58, 68, 67. ✓ <br> Answer: $\texttt{2,\ 23,\ 29,\ 52,\ 55,\ 77,\ 58,\ 68,\ 67}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{2,\ 23,\ 29,\ 52,\ 55,\ 77,\ 58,\ 68,\ 67}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | After inserting 19: 19, 44, 45, 43, 10, 68, 26. ✓ <br> After inserting 10: 10, 19, 43, 44, 45, 68, 26. ✓ <br> Answer: $\texttt{10,\ 19,\ 43,\ 44,\ 45,\ 68,\ 26}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{10,\ 19,\ 43,\ 44,\ 45,\ 68,\ 26}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | Compare 23 and 47: take 23. ✓ <br> Compare 48 and 58: take 48. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | $2^{19} = 524288$ and $2^{20} = 1048576$, so $\lfloor \log_2 1000000 \rfloor = 19$. ✓ <br> Answer: $20$ ✓ | 2 | M1 A1 | Final answer $20$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | S0 reads 0: write 0, move right, go to S0. ✓ <br> S0 reads B: write B, move left, go to S1. ✓ <br> S1 reads 0: write 1, move left, go to Halt. ✓ <br> Answer: $\texttt{0101000}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{0101000}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | There are 3 choices for each of the 5 positions. ✓ <br> Answer: $243$ ✓ | 2 | M1 A1 | Final answer $243$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | The matching strings are 0110. ✓ <br> Answer: $1$ ✓ | 2 | M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | S0 reads 0: output 0, go to S0. ✓ <br> S0 reads 0: output 0, go to S0. ✓ <br> Answer: $\texttt{0000110}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0000110}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | There are $2^{3} = 8$ paths. ✓ <br> Answer: $48$ ✓ | 2 | M1 A1 | Final answer $48$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | The output is 21, but the right total is 30. ✓ <br> Answer: $9$ ✓ | 2 | M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | Pass 1: a = 14, b = 7, c = 1. ✓ <br> Pass 2: a = 7, b = 8, c = 2. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{7,\ 8,\ 2}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{7,\ 8,\ 2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | m adds up the rises between neighbouring items and c counts the rises. ✓ <br> Work along the list, updating m and c only when the condition is true. ✓ <br> Answer: $\texttt{11,\ 2}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{11,\ 2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (e) | The values just outside, 32 and 65, should be rejected. ✓ <br> Answer: $\texttt{32,\ 33,\ 64,\ 65}$ ✓ | 2 | M1 A1 | Final answer $\texttt{32,\ 33,\ 64,\ 65}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | $3 + 7 + 4 = 14$ option classes. ✓ <br> Answer: $15$ ✓ | 2 | M1 A1 | Final answer $15$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | `q = p` copies the reference, so p and q are the same object. ✓ <br> Both calls change it: $86 + 22 - 14 = 94$. ✓ <br> Answer: $\texttt{94,\ 94}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{94,\ 94}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | Q overrides f, giving $9 \times 6 = 54$. ✓ <br> R has no f of its own, so it inherits P's version. ✓ <br> Answer: $\texttt{16,\ 16,\ 54,\ 16}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{16,\ 16,\ 54,\ 16}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (d) | For an A object, g gives 25, so h gives $25 \times 3 = 75$. ✓ <br> B inherits h, but `self.g()` finds B's own g first, which gives 24. ✓ <br> Answer: $\texttt{75,\ 72}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{75,\ 72}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (e) | The superclass constructor sets `w` to $7 + 6 = 13$ and `n` to 1. ✓ <br> Then `n` becomes $1 + 5 = 6$. ✓ <br> Answer: $78$ ✓ | 3 | M1 M1 A1 | Final answer $78$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | The structure is recursive, as each folder contains smaller folders, so recursion matches it naturally ✓ <br> The recursive code is shorter and easier to read ✓ <br> An iterative version would need its own stack to remember folders still to visit ✓ <br> Each recursive call uses a stack frame, so very deep nesting could cause a stack overflow ✓ <br> Overall recursion is suitable because folders are rarely nested deeply enough for this to matter ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
