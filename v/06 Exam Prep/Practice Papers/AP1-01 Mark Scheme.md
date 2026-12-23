---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "AP1-01"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP1-01"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP1-01 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP1-01", "where": "ms", "marks": 100})
```

> [!ms] AP1-01 Mark Scheme · A-level Paper 1 · Programming, data structures and algorithms · Paper 1
> Maximum mark **100**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Each swap of neighbours fixes exactly one pair that is in the wrong order, so count those pairs. ✓ <br> Smaller items to the right of each item: 26 has 1, 35 has 2, 37 has 2, 31 has 1, 5 has 0. ✓ <br> Answer: $6$ ✓ | 3 | M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | After pass 1: 1, 9, 32, 36, 5, 37, 54, 58. ✓ <br> After pass 2: 1, 9, 32, 5, 36, 37, 54, 58. ✓ <br> Answer: $\texttt{1,\ 9,\ 32,\ 5,\ 36,\ 37,\ 54,\ 58}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{1,\ 9,\ 32,\ 5,\ 36,\ 37,\ 54,\ 58}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | The values just outside, 14 and 91, should be rejected. ✓ <br> Answer: $\texttt{14,\ 15,\ 90,\ 91}$ ✓ | 2 | M1 A1 | Final answer $\texttt{14,\ 15,\ 90,\ 91}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Pass 2: a = 18, b = 7, c = 2. ✓ <br> Pass 4: a = 3, b = 9, c = 4. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{3,\ 9,\ 4}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{3,\ 9,\ 4}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | S0 reads 0: output 0, go to S1. ✓ <br> S1 reads 0: output 1, go to S2. ✓ <br> Answer: $\texttt{010101}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{010101}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | S3 reads 0: go to S3. ✓ <br> S2 reads 0: go to S0. ✓ <br> Answer: $\texttt{S0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{S0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | `q = p` copies the reference, so p and q are the same object. ✓ <br> Both calls change it: $36 + 23 - 14 = 45$. ✓ <br> Answer: $\texttt{45,\ 45}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{45,\ 45}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Each combination needs its own class, so multiply the numbers of options. ✓ <br> Answer: $30$ ✓ | 2 | M1 A1 | Final answer $30$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Q overrides f, giving $9 \times 5 = 45$. ✓ <br> R has no f of its own, so it inherits P's version. ✓ <br> Answer: $\texttt{45,\ 12,\ 45,\ 45}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{45,\ 12,\ 45,\ 45}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | lo = 6, hi = 10, mid = 8: compare with 75. ✓ <br> lo = 6, hi = 7, mid = 6: compare with 65. ✓ <br> Answer: $\texttt{60,\ 75,\ 65}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{60,\ 75,\ 65}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | The outer loop runs 6 times. ✓ <br> Answer: $18$ ✓ | 2 | M1 A1 | Final answer $18$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | After inserting 62: 62, 64, 10, 43, 24, 56, 15, 32. ✓ <br> After inserting 10: 10, 62, 64, 43, 24, 56, 15, 32. ✓ <br> Answer: $\texttt{10,\ 62,\ 64,\ 43,\ 24,\ 56,\ 15,\ 32}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{10,\ 62,\ 64,\ 43,\ 24,\ 56,\ 15,\ 32}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | x is passed by value, so a stays at 14. ✓ <br> y is passed by reference, so b changes to 52. ✓ <br> Answer: $\texttt{14,\ 52}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{14,\ 52}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | The calls stop when the argument is 1 or less. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | map gives [35, 20, 55, 25, 60]. ✓ <br> filter keeps the even values: [20, 60]. ✓ <br> Answer: $80$ ✓ | 3 | M1 M1 A1 | Final answer $80$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | Inside f, x becomes $6 \times 5 = 30$ and the function returns $30 + 7 = 37$. ✓ <br> That x is local, so the main program's x is still 2. ✓ <br> Answer: $\texttt{2,\ 37}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{2,\ 37}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | The new node takes over that pointer, so its Next is 2. ✓ <br> Then index 1 points to the new node at 5. ✓ <br> Answer: $\texttt{2,\ 5}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{2,\ 5}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | Items before it: $9 \times 12 + 8 = 116$. ✓ <br> Correct method shown ✓ <br> Answer: $6{,}664$ ✓ | 3 | M1 M1 A1 | Final answer $6{,}664$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | $54 \bmod 7 = 5$, so 54 goes in 5. ✓ <br> $21 \bmod 7 = 0$, so 21 goes in 0. ✓ <br> $77 \bmod 7 = 0$, which is taken, so 77 moves along to 1. ✓ <br> Answer: $\texttt{4,\ 5,\ 6,\ 0,\ 1}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{4,\ 5,\ 6,\ 0,\ 1}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | Multiply matching components: $0 \times 3 = 0$, $1 \times 5 = 5$, $9 \times 5 = 45$. ✓ <br> Answer: $50$ ✓ | 2 | M1 A1 | Final answer $50$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | Only the first true branch runs. ✓ <br> Answer: $28$ ✓ | 2 | M1 A1 | Final answer $28$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | `x + y == 13` is True. ✓ <br> Answer: $\texttt{False}$ ✓ | 2 | M1 A1 | Final answer $\texttt{False}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | The loop runs while x is less than 161. ✓ <br> x takes the values 4, 15, 48, 147, 444. ✓ <br> Answer: $\texttt{4,\ 444}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{4,\ 444}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | `i` takes the values 1, 3, 5, 7, 9, 11. ✓ <br> The amounts added are 1, 3, 5, 7, 9, 11. ✓ <br> Answer: $36$ ✓ | 3 | M1 M1 A1 | Final answer $36$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (e) | The inner loop makes 0, 1, 2, 3, 4, 5, 6 passes for i = 0 to 6. ✓ <br> Answer: $21$ ✓ | 2 | M1 A1 | Final answer $21$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | The superclass constructor sets `w` to $9 + 6 = 15$ and `n` to 1. ✓ <br> Then `n` becomes $1 + 2 = 3$. ✓ <br> Answer: $45$ ✓ | 3 | M1 M1 A1 | Final answer $45$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | `q = p` copies the reference, so p and q are the same object. ✓ <br> Both calls change it: $44 + 7 - 13 = 38$. ✓ <br> Answer: $\texttt{38,\ 38}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{38,\ 38}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | Q overrides f, giving $4 \times 8 = 32$. ✓ <br> R has no f of its own, so it inherits P's version. ✓ <br> Answer: $\texttt{6,\ 6,\ 6,\ 32}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{6,\ 6,\ 6,\ 32}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (d) | For an A object, g gives 24, so h gives $24 \times 5 = 120$. ✓ <br> B inherits h, but `self.g()` finds B's own g first, which gives $24 + 13 = 37$. ✓ <br> Answer: $\texttt{120,\ 185}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{120,\ 185}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | 31 is less than 93: go left. ✓ <br> 31 is more than 29: go right. ✓ <br> Answer: $\texttt{20,\ 93,\ 39,\ 23,\ 29,\ 31}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{20,\ 93,\ 39,\ 23,\ 29,\ 31}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (b) | Left subtree: H, E, R. ✓ <br> Right subtree: W, F. ✓ <br> Answer: $\texttt{H,\ E,\ R,\ D,\ W,\ F}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{H,\ E,\ R,\ D,\ W,\ F}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (c) | Take C from the queue: nothing new. ✓ <br> Take A from the queue: nothing new. ✓ <br> Answer: $\texttt{F,\ B,\ C,\ D,\ E,\ A}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{F,\ B,\ C,\ D,\ E,\ A}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (d) | The root is 30. ✓ <br> 30 has right child 36; 36 has right child 85; 85 has left child 79; 79 has left child 53; 53 has right child 72. ✓ <br> Post-order visits left, right, node. ✓ <br> Answer: $\texttt{72,\ 53,\ 79,\ 85,\ 36,\ 30}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{72,\ 53,\ 79,\ 85,\ 36,\ 30}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 11
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 11 (a) | a finite state machine has a fixed number of states and no other memory ✓ <br> it accepts exactly the regular languages, which regular expressions describe ✓ <br> BNF describes context-free languages, which include nested structures such as brackets ✓ <br> a Turing machine has an infinite tape that it can read and write, so its memory is unlimited ✓ <br> a Turing machine can compute anything that is computable ✓ <br> some problems, such as the halting problem, cannot be solved even by a Turing machine ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
