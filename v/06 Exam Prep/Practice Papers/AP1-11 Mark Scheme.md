---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "AP1-11"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP1-11"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP1-11 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP1-11", "where": "ms", "marks": 100})
```

> [!ms] AP1-11 Mark Scheme · A-level Paper 1 · Programming, data structures and algorithms · Paper 11
> Maximum mark **100**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Each pop removes the item pushed most recently. ✓ <br> Answer: $\texttt{37,\ 31}$ ✓ | 2 | M1 A1 | Final answer $\texttt{37,\ 31}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Items before it: $3 \times 15 + 11 = 56$. ✓ <br> Correct method shown ✓ <br> Answer: $9{,}024$ ✓ | 3 | M1 M1 A1 | Final answer $9{,}024$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Pass 2: a = 41, b = 7, c = 2. ✓ <br> Pass 4: a = 26, b = 9, c = 4. ✓ <br> Pass 6: a = 7, b = 11, c = 6. ✓ <br> Answer: $\texttt{7,\ 11,\ 6}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{7,\ 11,\ 6}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | The output is 13, but the right total is 21. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Multiply matching components: $9 \times 5 = 45$, $2 \times 9 = 18$. ✓ <br> Answer: $63$ ✓ | 2 | M1 A1 | Final answer $63$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The new node takes over that pointer, so its Next is 0. ✓ <br> Then index 1 points to the new node at 5. ✓ <br> Answer: $\texttt{0,\ 5}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 5}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | In reverse Polish it is `8 3 8 * + 3 -`. ✓ <br> Answer: $\texttt{8\ 3\ 8\ *\ +\ 3\ -}$ ✓ | 2 | M1 A1 | Final answer $\texttt{8\ 3\ 8\ *\ +\ 3\ -}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Left subtree: C, L, K. ✓ <br> Right subtree: W. ✓ <br> Answer: $\texttt{C,\ L,\ K,\ J,\ W}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{C,\ L,\ K,\ J,\ W}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | f(U) = 17, f(P) = 19, f(V) = 17, f(W) = 14. ✓ <br> Answer: W ✓ | 2 | M1 A1 | Final answer $\text{W}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Visit D. ✓ <br> Visit C. ✓ <br> Answer: $\texttt{B,\ A,\ D,\ F,\ E,\ C}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{B,\ A,\ D,\ F,\ E,\ C}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | For an A object, g gives 11, so h gives $11 \times 5 = 55$. ✓ <br> B inherits h, but `self.g()` finds B's own g first, which gives 14. ✓ <br> Answer: $\texttt{55,\ 70}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{55,\ 70}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Q overrides f, giving $7 \times 11 = 77$. ✓ <br> R has no f of its own, so it inherits P's version. ✓ <br> Answer: $\texttt{77,\ 12,\ 77,\ 77}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{77,\ 12,\ 77,\ 77}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | `q = p` copies the reference, so p and q are the same object. ✓ <br> Both calls change it: $51 + 8 - 5 = 54$. ✓ <br> Answer: $\texttt{54,\ 54}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{54,\ 54}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Visit C. ✓ <br> Visit E. ✓ <br> Answer: $\texttt{B,\ A,\ C,\ D,\ F,\ E}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{B,\ A,\ C,\ D,\ F,\ E}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | Visit D (9): no change. ✓ <br> Visit B (10): no change. ✓ <br> Visit C (10): no change. ✓ <br> Answer: $10$ ✓ | 4 | M1 M1 M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | f(Q) = 28, f(S) = 11, f(W) = 17, f(U) = 26. ✓ <br> Answer: S ✓ | 2 | M1 A1 | Final answer $\text{S}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | Answer: $20$ ✓ | 1 | B1 | Final answer $20$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | The matching strings are aab, aabb, abbb, ab. ✓ <br> Answer: $4$ ✓ | 2 | M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | S0 reads 1: go to S2. ✓ <br> S2 reads 0: go to S0. ✓ <br> Answer: $\texttt{S0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{S0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | S2 reads 1: output 0, go to S1. ✓ <br> S1 reads 1: output 1, go to S2. ✓ <br> Answer: $\texttt{1010011}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{1010011}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | Only the first true branch runs. ✓ <br> Answer: $24$ ✓ | 2 | M1 A1 | Final answer $24$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | `w[3:7]` is `TOCO`. ✓ <br> Answer: $\texttt{TOCO}$ ✓ | 2 | M1 A1 | Final answer $\texttt{TOCO}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | The inner loop makes 3, 3, 3, 3, 3, 3 passes for i = 0 to 5. ✓ <br> Answer: $18$ ✓ | 2 | M1 A1 | Final answer $18$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | `i` takes the values 3, 6, 9, 12, 15. ✓ <br> The amounts added are 7, 4, 1, -2, -5. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | The superclass constructor sets `w` to $15 + 5 = 20$ and `n` to 1. ✓ <br> Then `n` becomes $1 + 5 = 6$. ✓ <br> Answer: $120$ ✓ | 3 | M1 M1 A1 | Final answer $120$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | For an A object, g gives 9, so h gives $9 \times 2 = 18$. ✓ <br> B inherits h, but `self.g()` finds B's own g first, which gives 7. ✓ <br> Answer: $\texttt{18,\ 14}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{18,\ 14}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | p and q are separate objects. p has $80 + 24 = 104$. ✓ <br> q has $22 - 19 = 3$. ✓ <br> Answer: $\texttt{104,\ 3}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{104,\ 3}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | x is passed by reference, so a changes to 7. ✓ <br> y is passed by reference, so b changes to 51. ✓ <br> Answer: $\texttt{7,\ 51}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{7,\ 51}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (b) | The calls are g(48, 42), g(42, 6), g(6, 0). ✓ <br> The last call is the base case, and the results are then passed back up. ✓ <br> Answer: $6$ ✓ | 3 | M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (c) | Inside f, x becomes $5 \times 5 = 25$ and the function returns $25 + 1 = 26$. ✓ <br> `global x` means the main program's x is changed. ✓ <br> Answer: $\texttt{25,\ 26}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{25,\ 26}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (d) | The calls stop when the argument is 0 or less. ✓ <br> Answer: $3$ ✓ | 2 | M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 11
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 11 (a) | Compare 75 and 21: take 21. ✓ <br> Compare 75 and 68: take 68. ✓ <br> Answer: $7$ ✓ | 3 | M1 M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 11 (b) | After inserting 29: 29, 60, 68, 5, 28, 38. ✓ <br> After inserting 5: 5, 29, 60, 68, 28, 38. ✓ <br> Answer: $\texttt{5,\ 29,\ 60,\ 68,\ 28,\ 38}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{5,\ 29,\ 60,\ 68,\ 28,\ 38}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 11 (c) | After pass 2: 14, 1, 22, 28, 35, 39. ✓ <br> After pass 3: 1, 14, 22, 28, 35, 39. ✓ <br> Answer: $\texttt{1,\ 14,\ 22,\ 28,\ 35,\ 39}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{1,\ 14,\ 22,\ 28,\ 35,\ 39}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 11 (d) | lo = 0, hi = 12, mid = 6: compare with 35. ✓ <br> lo = 0, hi = 5, mid = 2: compare with 9. ✓ <br> Answer: $\texttt{35,\ 9}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{35,\ 9}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 12
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 12 (a) | a finite state machine has a fixed number of states and no other memory ✓ <br> it accepts exactly the regular languages, which regular expressions describe ✓ <br> BNF describes context-free languages, which include nested structures such as brackets ✓ <br> a Turing machine has an infinite tape that it can read and write, so its memory is unlimited ✓ <br> a Turing machine can compute anything that is computable ✓ <br> some problems, such as the halting problem, cannot be solved even by a Turing machine ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
