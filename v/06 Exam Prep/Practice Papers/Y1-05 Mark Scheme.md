---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y1-05"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y1-05"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y1-05 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y1-05", "where": "ms", "marks": 80})
```

> [!ms] Y1-05 Mark Scheme · University Year 1 examination · Paper 5
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The lowest bit changes every time, the next every 2nd time, the next every 4th time, and so on. ✓ <br> 72 + 36 + 18 + 9 + 4 + 2 + 1. ✓ <br> Answer: $142$ ✓ | 3 | M1 M1 A1 | Final answer $142$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Slot 5: 45, 77. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | rs2 = 26 = 11010, rs1 = 4 = 00100, rd = 12 = 01100. ✓ <br> Together: 0000000 11010 00100 000 01100 0110011. ✓ <br> In groups of four: 0000 0001 1010 0010 0000 0110 0011 0011. ✓ <br> Answer: $\texttt{01A20633}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{01A20633}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | The slowest instruction is `lw`, which uses every unit and writes a register. ✓ <br> Answer: $680$ ✓ | 2 | M1 A1 | Final answer $680$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | The pivot is 8. ✓ <br> Correct method shown ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{8,\ 47,\ 24,\ 32,\ 48,\ 31,\ 36,\ 15}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{8,\ 47,\ 24,\ 32,\ 48,\ 31,\ 36,\ 15}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Compare 33 and 38: output 33. ✓ <br> Compare 40 and 48: output 40. ✓ <br> Answer: $8$ ✓ | 3 | M1 M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | There are 6 letters, so $6! = 720$ orders if all were different. ✓ <br> Repeated letters: M appears 2 times. Divide by 2! = 2. ✓ <br> Answer: $360$ ✓ | 3 | M1 M1 A1 | Final answer $360$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Find the probability of no collision: $100/100 \times 99/100 \times \dots$ with 19 factors, the last being 82/100. ✓ <br> No collision: 0.16099. ✓ <br> Answer: $0.839$ ✓ | 3 | M1 M1 A1 | Final answer $0.839$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | With 2 items in every box there are 4 × 2 = 8 items and no box holds 3. ✓ <br> Answer: $9$ ✓ | 2 | M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Order matters and there are no repeats, so multiply the choices for each position. ✓ <br> Answer: $2{,}520$ ✓ | 2 | M1 A1 | Final answer $2{,}520$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Swap 42 with its smaller child 29. ✓ <br> Swap 42 with its smaller child 38. ✓ <br> Answer: $\texttt{29,\ 38,\ 49,\ 42,\ 41,\ 66,\ 64,\ 58,\ 78}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{29,\ 38,\ 49,\ 42,\ 41,\ 66,\ 64,\ 58,\ 78}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | After index 2: 8, 22, 1, 46, 39, 28, 14. ✓ <br> After index 1: 8, 22, 1, 46, 39, 28, 14. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{1,\ 22,\ 8,\ 46,\ 39,\ 28,\ 14}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{1,\ 22,\ 8,\ 46,\ 39,\ 28,\ 14}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | The values are 1, 2, 4, 7, 12, 20, 33, 54, 88, 143. ✓ <br> N(8) = 88 is at most 92, but N(9) = 143 is more than 92. ✓ <br> Answer: $8$ ✓ | 3 | M1 M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | The 4-byte field starts at offset 4 after 2 bytes of padding. ✓ <br> The 4-byte field starts at offset 12 after 2 bytes of padding. ✓ <br> The fields end at 24. Rounding up to a multiple of 8 gives 24 bytes. ✓ <br> Answer: $4$ ✓ | 4 | M1 M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | At the start of the call p refers to the same list as x. ✓ <br> p is rebound to a copy first, so the caller's list is not changed. ✓ <br> Answer: $\texttt{[12,\ 14]}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{[12,\ 14]}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | Address 48 holds 40. ✓ <br> Answer: $40$ ✓ | 2 | M1 A1 | Final answer $40$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | The bytes in order are 8F 86 60 9F. ✓ <br> Answer: $\texttt{86}$ ✓ | 2 | M1 A1 | Final answer $\texttt{86}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | $P \leftrightarrow Q$ is true in 2 of the 4 rows for P and Q. ✓ <br> Take R = true and R = false in turn: true rows when R is true: 2 and true rows when R is false: 4. ✓ <br> Answer: $6$ ✓ | 3 | M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | From 1 you can reach nothing. ✓ <br> From 3 you can reach 1, 2, 3. ✓ <br> From 4 you can reach nothing. ✓ <br> Answer: $6$ ✓ | 4 | M1 M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | Elements in both sets are counted twice, so subtract them once. ✓ <br> Answer: $61$ ✓ | 2 | M1 A1 | Final answer $61$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | Answer: $4$ ✓ | 1 | B1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (e) | $A \cap B = \{12\}$. ✓ <br> Answer: $\texttt{1,\ 2,\ 5,\ 7,\ 11,\ 12}$ ✓ | 2 | M1 A1 | Final answer $\texttt{1,\ 2,\ 5,\ 7,\ 11,\ 12}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | The other 31 stages add 31 x 20 = 620 ps. ✓ <br> Answer: $660$ ✓ | 2 | M1 A1 | Final answer $660$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | M = 0, so the adder receives B unchanged: 10000, with a first carry in of 0. ✓ <br> 11001 + 10000 + 0 = 101001. ✓ <br> Answer: $\texttt{01001}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{01001}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | Without a limit it would hold 5 + 20 x 3 = 65. ✓ <br> A 4-bit register works modulo 16. ✓ <br> Answer: $1$ ✓ | 3 | M1 M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | n address bits select 2^n lines. ✓ <br> Answer: $9$ ✓ | 2 | M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (e) | (1, 0) sets Q to 1, (0, 1) resets it to 0, and (0, 0) holds the old value. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{0,\ 0,\ 1,\ 1,\ 1,\ 1,\ 0,\ 0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 0,\ 1,\ 1,\ 1,\ 1,\ 0,\ 0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | state the postcondition: the output is in order and is a permutation of the input ✓ <br> invariant for the outer loop: before the iteration with index i, the first i items are sorted and are the original first i items ✓ <br> initialisation: with i = 1 a single item is sorted ✓ <br> maintenance: the inner loop shifts larger items right and puts the new item in its place, so the first i + 1 items are sorted ✓ <br> termination: the outer loop runs a fixed number of times, and the inner index falls each time so it must stop ✓ <br> at the end i = n, so the invariant says that the whole list is sorted ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
