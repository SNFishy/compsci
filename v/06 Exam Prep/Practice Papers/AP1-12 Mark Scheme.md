---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "AP1-12"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP1-12"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP1-12 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP1-12", "where": "ms", "marks": 100})
```

> [!ms] AP1-12 Mark Scheme · A-level Paper 1 · Programming, data structures and algorithms · Paper 12
> Maximum mark **100**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The values just outside, 16 and 38, should be rejected. ✓ <br> Answer: $\texttt{16,\ 17,\ 37,\ 38}$ ✓ | 2 | M1 A1 | Final answer $\texttt{16,\ 17,\ 37,\ 38}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | $4v = [20, -16]$. ✓ <br> Answer: $\texttt{30,\ -12}$ ✓ | 2 | M1 A1 | Final answer $\texttt{30,\ -12}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | After enqueuing 3, the rear is at $(0 + 3) \bmod 5 = 3$. ✓ <br> After dequeuing 3, the front is at $(4 + 3) \bmod 5 = 2$. ✓ <br> Answer: $\texttt{2,\ 3}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{2,\ 3}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Visit B (2): no change. ✓ <br> Visit E (4): no change. ✓ <br> Visit D (7): no change. ✓ <br> Answer: $7$ ✓ | 4 | M1 M1 M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Take C from the queue: nothing new. ✓ <br> Take F from the queue: nothing new. ✓ <br> Answer: $\texttt{A,\ B,\ C,\ D,\ E,\ F}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{A,\ B,\ C,\ D,\ E,\ F}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | f(1) = 4. ✓ <br> f(2) = 4. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | The calls are g(10, 13), g(20, 6), g(40, 3), g(80, 1), g(160, 0). ✓ <br> The last call is the base case, and the results are then passed back up. ✓ <br> Answer: $130$ ✓ | 3 | M1 M1 A1 | Final answer $130$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Inside f, x becomes $4 \times 2 = 8$ and the function returns $8 + 2 = 10$. ✓ <br> That x is local, so the main program's x is still 11. ✓ <br> Answer: $\texttt{11,\ 10}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{11,\ 10}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | After enqueuing 1, the rear is at $(4 + 1) \bmod 5 = 0$. ✓ <br> After dequeuing 1, the front is at $(4 + 1) \bmod 5 = 0$. ✓ <br> Answer: $\texttt{0,\ 0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Items before it: $1 \times 16 + 2 = 18$. ✓ <br> Correct method shown ✓ <br> Answer: $8{,}736$ ✓ | 3 | M1 M1 A1 | Final answer $8{,}736$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | The new node takes over that pointer, so its Next is 0. ✓ <br> Then index 3 points to the new node at 5. ✓ <br> Answer: $\texttt{0,\ 5}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 5}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Each pop removes the item pushed most recently. ✓ <br> Answer: $\texttt{18,\ 22}$ ✓ | 2 | M1 A1 | Final answer $\texttt{18,\ 22}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | The matching strings are aba, abaa. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | There are 3 choices for each of the 4 positions. ✓ <br> Answer: $81$ ✓ | 2 | M1 A1 | Final answer $81$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | S0 reads 0: go to S0. ✓ <br> S0 reads 1: go to S0. ✓ <br> Answer: $\texttt{S0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{S0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | S1 reads 0: write 0, move right, go to S0. ✓ <br> S1 reads 0: write 0, move right, go to S0. ✓ <br> S0 reads B: write 0, move right, go to Halt. ✓ <br> Answer: $\texttt{10100}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{10100}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | $3 + 2 + 2 = 7$ option classes. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | `q = p` copies the reference, so p and q are the same object. ✓ <br> Both calls change it: $41 + 17 - 14 = 44$. ✓ <br> Answer: $\texttt{44,\ 44}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{44,\ 44}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | Q overrides f, giving $5 \times 7 = 35$. ✓ <br> R has no f of its own, so it inherits P's version. ✓ <br> Answer: $\texttt{10,\ 10,\ 35,\ 35}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{10,\ 10,\ 35,\ 35}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | The superclass constructor sets `w` to $11 + 6 = 17$ and `n` to 1. ✓ <br> Then `n` becomes $1 + 9 = 10$. ✓ <br> Answer: $170$ ✓ | 3 | M1 M1 A1 | Final answer $170$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | $500 \operatorname{MOD} 60 = 500 - 480 = 20$. ✓ <br> Answer: $\texttt{8,\ 20}$ ✓ | 2 | M1 A1 | Final answer $\texttt{8,\ 20}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | `i` takes the values 2, 4, 6, 8, 10. ✓ <br> The amounts added are 2, 4, 6, 8, 10. ✓ <br> Answer: $30$ ✓ | 3 | M1 M1 A1 | Final answer $30$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | The loop runs while x is less than 171. ✓ <br> x takes the values 2, 6, 14, 30, 62, 126, 254. ✓ <br> Answer: $\texttt{6,\ 254}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{6,\ 254}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | `w[6]` is `R`. ✓ <br> Answer: $\texttt{SOFTR}$ ✓ | 2 | M1 A1 | Final answer $\texttt{SOFTR}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (e) | Only the first true branch runs. ✓ <br> Answer: $26$ ✓ | 2 | M1 A1 | Final answer $26$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | The time is multiplied by $k^3$ with $k = 4$, which is 64. ✓ <br> Answer: $448$ ✓ | 2 | M1 A1 | Final answer $448$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | Smaller items: 1. ✓ <br> Larger items: 19, 88, 52, 46, 23, 86, 35. ✓ <br> Answer: $\texttt{1,\ 18,\ 19,\ 88,\ 52,\ 46,\ 23,\ 86,\ 35}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{1,\ 18,\ 19,\ 88,\ 52,\ 46,\ 23,\ 86,\ 35}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | After pass 1: 11, 18, 8, 2, 3, 32. ✓ <br> After pass 2: 11, 8, 2, 3, 18, 32. ✓ <br> Answer: $\texttt{11,\ 8,\ 2,\ 3,\ 18,\ 32}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{11,\ 8,\ 2,\ 3,\ 18,\ 32}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (d) | Compare 37 and 20: take 20. ✓ <br> Compare 37 and 33: take 33. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (e) | $2^{14} = 16384$ and $2^{15} = 32768$, so $\lfloor \log_2 17192 \rfloor = 14$. ✓ <br> Answer: $15$ ✓ | 2 | M1 A1 | Final answer $15$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | Inside f, x becomes $8 \times 4 = 32$ and the function returns $32 + 1 = 33$. ✓ <br> `global x` means the main program's x is changed. ✓ <br> Answer: $\texttt{32,\ 33}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{32,\ 33}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (b) | The calls stop when the argument is 1 or less. ✓ <br> Answer: $20$ ✓ | 2 | M1 A1 | Final answer $20$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (c) | f(1) = 4. ✓ <br> f(2) = 6. ✓ <br> Answer: $9$ ✓ | 3 | M1 M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (d) | filter keeps [9, 10, 12, 13]. ✓ <br> map gives [5, 6, 8, 9]. ✓ <br> Answer: $28$ ✓ | 3 | M1 M1 A1 | Final answer $28$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (e) | $f(4) = 15$. ✓ <br> Answer: $220$ ✓ | 2 | M1 A1 | Final answer $220$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 11
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 11 (a) | Encapsulation protects data such as salaries because it is only changed through methods ✓ <br> Inheritance lets types of employee share code from one superclass ✓ <br> Polymorphism lets a pay method be called on any employee without testing the type ✓ <br> Classes can be developed and tested separately by different programmers and reused ✓ <br> It takes time and money to design and rewrite, and staff may need training ✓ <br> Method calls and extra structure can use more memory and time, though this rarely matters for payroll ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
