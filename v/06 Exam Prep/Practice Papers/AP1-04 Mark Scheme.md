---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "AP1-04"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP1-04"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP1-04 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP1-04", "where": "ms", "marks": 100})
```

> [!ms] AP1-04 Mark Scheme · A-level Paper 1 · Programming, data structures and algorithms · Paper 4
> Maximum mark **100**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | x is passed by reference, so a changes to 18. ✓ <br> y is passed by reference, so b changes to 26. ✓ <br> Answer: $\texttt{18,\ 26}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{18,\ 26}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | The running value starts at 0, and each step adds 3 times the next item. ✓ <br> That is $3 \times 32$. ✓ <br> Answer: $96$ ✓ | 3 | M1 M1 A1 | Final answer $96$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | The loop runs while x is less than 99. ✓ <br> x takes the values 4, 11, 25, 53, 109. ✓ <br> Answer: $\texttt{4,\ 109}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{4,\ 109}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | $333 \operatorname{MOD} 60 = 333 - 300 = 33$. ✓ <br> Answer: $\texttt{5,\ 33}$ ✓ | 2 | M1 A1 | Final answer $\texttt{5,\ 33}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | The expression removes the units digit, then takes the next one. ✓ <br> Answer: $4$ ✓ | 2 | M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Address = start + index × size. ✓ <br> Answer: $5{,}108$ ✓ | 2 | M1 A1 | Final answer $5{,}108$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | At `*`: pop 9 and 6, and push 54. ✓ <br> At `*`: pop 54 and 4, and push 216. ✓ <br> Answer: $216$ ✓ | 3 | M1 M1 A1 | Final answer $216$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Each pop removes the item pushed most recently. ✓ <br> Answer: $\texttt{20,\ 18,\ 9}$ ✓ | 2 | M1 A1 | Final answer $\texttt{20,\ 18,\ 9}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | The time is multiplied by $k$ with $k = 10$, which is 10. ✓ <br> Answer: $240$ ✓ | 2 | M1 A1 | Final answer $240$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | $2^{15} = 32768$ and $2^{16} = 65536$, so $\lfloor \log_2 40634 \rfloor = 15$. ✓ <br> Answer: $16$ ✓ | 2 | M1 A1 | Final answer $16$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Smaller items: 37, 50, 61, 20, 39, 55, 51. ✓ <br> Larger items: 79. ✓ <br> Answer: $\texttt{37,\ 50,\ 61,\ 20,\ 39,\ 55,\ 51,\ 65,\ 79}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{37,\ 50,\ 61,\ 20,\ 39,\ 55,\ 51,\ 65,\ 79}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | The loop runs while x is less than 138. ✓ <br> x takes the values 4, 15, 48, 147. ✓ <br> Answer: $\texttt{3,\ 147}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{3,\ 147}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | The inner loop makes 1, 2, 3 passes for i = 0 to 2. ✓ <br> Answer: $6$ ✓ | 2 | M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | The expression removes two digits, then takes the next one. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | 38 is less than 70: go left. ✓ <br> 38 is less than 43: go left. ✓ <br> Answer: $\texttt{70,\ 48,\ 43,\ 38}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{70,\ 48,\ 43,\ 38}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | Visit B (8): D = 15. ✓ <br> Visit D (15): no change. ✓ <br> Answer: $\texttt{A,\ C,\ B,\ E,\ D}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{A,\ C,\ B,\ E,\ D}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | Each edge is counted twice, so divide by 2. ✓ <br> Answer: $210$ ✓ | 2 | M1 A1 | Final answer $210$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | The superclass constructor sets `w` to $16 + 6 = 22$ and `n` to 1. ✓ <br> Then `n` becomes $1 + 4 = 5$. ✓ <br> Answer: $110$ ✓ | 3 | M1 M1 A1 | Final answer $110$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | Each combination needs its own class, so multiply the numbers of options. ✓ <br> Answer: $48$ ✓ | 2 | M1 A1 | Final answer $48$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | Q overrides f, giving $4 \times 3 = 12$. ✓ <br> R has no f of its own, so it inherits P's version. ✓ <br> Answer: $\texttt{13,\ 13,\ 13,\ 13}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{13,\ 13,\ 13,\ 13}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | After pass 2: 1, 10, 33, 22, 4, 36, 50. ✓ <br> After pass 3: 1, 10, 22, 4, 33, 36, 50. ✓ <br> Answer: $\texttt{1,\ 10,\ 22,\ 4,\ 33,\ 36,\ 50}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{1,\ 10,\ 22,\ 4,\ 33,\ 36,\ 50}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | Compare 12 and 19: take 12. ✓ <br> Compare 34 and 52: take 34. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | lo = 8, hi = 14, mid = 11: compare with 84. ✓ <br> lo = 12, hi = 14, mid = 13: compare with 92. ✓ <br> Answer: $\texttt{44,\ 84,\ 92}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{44,\ 84,\ 92}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | There are 5 choices for each of the 4 positions. ✓ <br> Answer: $625$ ✓ | 2 | M1 A1 | Final answer $625$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | S0 reads 1: go to S3. ✓ <br> S3 reads 0: go to S0. ✓ <br> Answer: $\texttt{S0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{S0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | S1 reads 0: output 1, go to S1. ✓ <br> S0 reads 1: output 0, go to S1. ✓ <br> Answer: $\texttt{001100}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{001100}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (d) | The matching strings are pp, ppqq. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | The output is 90, but the right total is 105. ✓ <br> Answer: $15$ ✓ | 2 | M1 A1 | Final answer $15$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (b) | Pass 2: a = 30, b = 7, c = 2. ✓ <br> Pass 4: a = 15, b = 9, c = 4. ✓ <br> Pass 5: a = 6, b = 10, c = 5. ✓ <br> Answer: $\texttt{6,\ 10,\ 5}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{6,\ 10,\ 5}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (c) | Each decision doubles the number of paths. ✓ <br> Answer: $128$ ✓ | 2 | M1 A1 | Final answer $128$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (d) | m is the total and c the number of items below 15. ✓ <br> Work along the list, updating m and c only when the condition is true. ✓ <br> Answer: $\texttt{18,\ 3}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{18,\ 3}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 11
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 11 (a) | `q = p` copies the reference, so p and q are the same object. ✓ <br> Both calls change it: $61 + 24 - 10 = 75$. ✓ <br> Answer: $\texttt{75,\ 75}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{75,\ 75}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 11 (b) | Q overrides f, giving $4 \times 4 = 16$. ✓ <br> R has no f of its own, so it inherits P's version. ✓ <br> Answer: $\texttt{10,\ 10,\ 16,\ 16}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{10,\ 10,\ 16,\ 16}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 11 (c) | For an A object, g gives 29, so h gives $29 \times 2 = 58$. ✓ <br> B inherits h, but `self.g()` finds B's own g first, which gives $29 + 27 = 56$. ✓ <br> Answer: $\texttt{58,\ 112}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{58,\ 112}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 11 (d) | Each combination needs its own class, so multiply the numbers of options. ✓ <br> Answer: $96$ ✓ | 2 | M1 A1 | Final answer $96$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 11 (e) | Q overrides f, giving $9 \times 6 = 54$. ✓ <br> R has no f of its own, so it inherits P's version. ✓ <br> Answer: $\texttt{12,\ 12,\ 54,\ 12}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{12,\ 12,\ 54,\ 12}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 12
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 12 (a) | Encapsulation protects data such as salaries because it is only changed through methods ✓ <br> Inheritance lets types of employee share code from one superclass ✓ <br> Polymorphism lets a pay method be called on any employee without testing the type ✓ <br> Classes can be developed and tested separately by different programmers and reused ✓ <br> It takes time and money to design and rewrite, and staff may need training ✓ <br> Method calls and extra structure can use more memory and time, though this rarely matters for payroll ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
