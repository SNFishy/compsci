---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "AP1-03"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP1-03"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP1-03 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP1-03", "where": "ms", "marks": 100})
```

> [!ms] AP1-03 Mark Scheme · A-level Paper 1 · Programming, data structures and algorithms · Paper 3
> Maximum mark **100**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The items popped are 49, 48, 8. ✓ <br> Answer: $\texttt{41,\ 36}$ ✓ | 2 | M1 A1 | Final answer $\texttt{41,\ 36}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | $v = [-4, -1, -1]$. ✓ <br> Answer: $\texttt{16,\ 39,\ 34}$ ✓ | 2 | M1 A1 | Final answer $\texttt{16,\ 39,\ 34}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | The superclass constructor sets `w` to $15 + 5 = 20$ and `n` to 1. ✓ <br> Then `n` becomes $1 + 3 = 4$. ✓ <br> Answer: $80$ ✓ | 3 | M1 M1 A1 | Final answer $80$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | `q = p` copies the reference, so p and q are the same object. ✓ <br> Both calls change it: $62 + 17 - 10 = 69$. ✓ <br> Answer: $\texttt{69,\ 69}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{69,\ 69}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | There are 6 choices for each of the 3 positions. ✓ <br> Answer: $216$ ✓ | 2 | M1 A1 | Final answer $216$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The matching strings are 00, 000. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | S0 reads 1: go to S2. ✓ <br> S0 reads 0: go to S0. ✓ <br> Answer: $\texttt{S0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{S0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | `w[2:7]` is `CRYPT`. ✓ <br> Answer: $\texttt{CRYPT}$ ✓ | 2 | M1 A1 | Final answer $\texttt{CRYPT}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | The loop runs while x is less than 107. ✓ <br> x takes the values 4, 12, 28, 60, 124. ✓ <br> Answer: $\texttt{4,\ 124}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{4,\ 124}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | `x > 9` is False. ✓ <br> Answer: $\texttt{False}$ ✓ | 2 | M1 A1 | Final answer $\texttt{False}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | The new node takes over that pointer, so its Next is 3. ✓ <br> Then index 2 points to the new node at 5. ✓ <br> Answer: $\texttt{3,\ 5}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{3,\ 5}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | After enqueuing 3, the rear is at $(3 + 3) \bmod 8 = 6$. ✓ <br> After dequeuing 4, the front is at $(1 + 4) \bmod 8 = 5$. ✓ <br> Answer: $\texttt{5,\ 6}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{5,\ 6}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Address = start + index × size. ✓ <br> Answer: $3{,}212$ ✓ | 2 | M1 A1 | Final answer $3{,}212$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Visit E (3): D = 5. ✓ <br> Visit D (5): no change. ✓ <br> Answer: $\texttt{A,\ B,\ E,\ C,\ D}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{A,\ B,\ E,\ C,\ D}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | 57 is less than 88: go left. ✓ <br> 57 is more than 35: go right. ✓ <br> Answer: $\texttt{88,\ 35,\ 57}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{88,\ 35,\ 57}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | A tree with 54 vertices has 53 edges. ✓ <br> Answer: $752$ ✓ | 2 | M1 A1 | Final answer $752$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | The output is 22, but the right total is 30. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | Pass 2: a = 26, b = 9, c = 2. ✓ <br> Pass 4: a = 7, b = 11, c = 4. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{7,\ 11,\ 4}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{7,\ 11,\ 4}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | m is the largest item so far and c counts how many times it is replaced. ✓ <br> Work along the list, updating m and c only when the condition is true. ✓ <br> Answer: $\texttt{23,\ 2}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{23,\ 2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | For n below 3 the value is 1. ✓ <br> t(3) = 1 + 1 + 3 = 5. ✓ <br> Correct method shown ✓ <br> Answer: $9$ ✓ | 4 | M1 M1 M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | x is passed by reference, so a changes to 15. ✓ <br> y is passed by reference, so b changes to 59. ✓ <br> Answer: $\texttt{15,\ 59}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{15,\ 59}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | Inside f, x becomes $8 \times 4 = 32$ and the function returns $32 + 7 = 39$. ✓ <br> `global x` means the main program's x is changed. ✓ <br> Answer: $\texttt{32,\ 39}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{32,\ 39}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | x is passed by value, so a stays at 3. ✓ <br> y is passed by reference, so b changes to 11. ✓ <br> Answer: $\texttt{3,\ 11}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{3,\ 11}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | The calls stop when the argument is 0 or less. ✓ <br> Answer: $11$ ✓ | 2 | M1 A1 | Final answer $11$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | The running value starts at 0, and each step adds 4 times the next item. ✓ <br> That is $4 \times 40$. ✓ <br> Answer: $160$ ✓ | 3 | M1 M1 A1 | Final answer $160$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (d) | Inside f, x becomes $7 \times 5 = 35$ and the function returns $35 + 3 = 38$. ✓ <br> That x is local, so the main program's x is still 3. ✓ <br> Answer: $\texttt{3,\ 38}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{3,\ 38}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | After pass 1: 3, 9, 30, 34, 29, 58. ✓ <br> Answer: $\texttt{3,\ 9,\ 30,\ 34,\ 29,\ 58}$ ✓ | 2 | M1 A1 | Final answer $\texttt{3,\ 9,\ 30,\ 34,\ 29,\ 58}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (b) | The total is 8 × 7 ÷ 2. ✓ <br> Answer: $28$ ✓ | 2 | M1 A1 | Final answer $28$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (c) | Smaller items: 22, 17, 37, 57. ✓ <br> Larger items: 83, 75. ✓ <br> Answer: $\texttt{22,\ 17,\ 37,\ 57,\ 67,\ 83,\ 75}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{22,\ 17,\ 37,\ 57,\ 67,\ 83,\ 75}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (d) | $2^{9} = 512$ and $2^{10} = 1024$, so $\lfloor \log_2 697 \rfloor = 9$. ✓ <br> Answer: $10$ ✓ | 2 | M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (e) | The time is multiplied by $k^3$ with $k = 3$, which is 27. ✓ <br> Answer: $756$ ✓ | 2 | M1 A1 | Final answer $756$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 11
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 11 (a) | m is the largest item so far and c counts how many times it is replaced. ✓ <br> Work along the list, updating m and c only when the condition is true. ✓ <br> Answer: $\texttt{32,\ 2}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{32,\ 2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 11 (b) | There are $2^{9} = 512$ paths. ✓ <br> Answer: $3{,}072$ ✓ | 2 | M1 A1 | Final answer $3{,}072$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 11 (c) | The values just outside, 22 and 45, should be rejected. ✓ <br> Answer: $\texttt{22,\ 23,\ 44,\ 45}$ ✓ | 2 | M1 A1 | Final answer $\texttt{22,\ 23,\ 44,\ 45}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 11 (d) | The output is 60, but the right total is 72. ✓ <br> Answer: $12$ ✓ | 2 | M1 A1 | Final answer $12$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 11 (e) | Pass 2: a = 39, b = 9, c = 2. ✓ <br> Pass 4: a = 20, b = 11, c = 4. ✓ <br> Pass 5: a = 9, b = 12, c = 5. ✓ <br> Answer: $\texttt{9,\ 12,\ 5}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{9,\ 12,\ 5}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 12
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 12 (a) | Encapsulation protects data such as salaries because it is only changed through methods ✓ <br> Inheritance lets types of employee share code from one superclass ✓ <br> Polymorphism lets a pay method be called on any employee without testing the type ✓ <br> Classes can be developed and tested separately by different programmers and reused ✓ <br> It takes time and money to design and rewrite, and staff may need training ✓ <br> Method calls and extra structure can use more memory and time, though this rarely matters for payroll ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
