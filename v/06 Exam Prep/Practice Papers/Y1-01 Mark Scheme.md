---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y1-01"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y1-01"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y1-01 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y1-01", "where": "ms", "marks": 80})
```

> [!ms] Y1-01 Mark Scheme · University Year 1 examination · Paper 1
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Copies happen at sizes 10, 20, ..., 130, which is 13 times. ✓ <br> The total is 10 × (1 + 2 + ... + 13) = 10 × 91. ✓ <br> Answer: $910$ ✓ | 3 | M1 M1 A1 | Final answer $910$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | 80 mod 13 = 2: slot 2 is free. ✓ <br> 70 mod 13 = 5, placed in slot 9 after 5 probes. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | The inner loop runs 24 // i times: 24, 12, 8, 6, 4, 4, 3, 3, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1. ✓ <br> Add these numbers. ✓ <br> Answer: $84$ ✓ | 3 | M1 M1 A1 | Final answer $84$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Level 2 has $5^2 = 25$ nodes. ✓ <br> Each has size 64 ÷ 16 = 4 and does 4 work. ✓ <br> Answer: $100$ ✓ | 3 | M1 M1 A1 | Final answer $100$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | T(2) = 1 × 2 + 2 = 4. ✓ <br> T(8) = 1 × 8 + 8 = 16. ✓ <br> Answer: $32$ ✓ | 3 | M1 M1 A1 | Final answer $32$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Items before it: 1 x 5 + 3 = 8. ✓ <br> That is 8 x 2 = 16 bytes. ✓ <br> Answer: $4{,}088$ ✓ | 3 | M1 M1 A1 | Final answer $4{,}088$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The item is 10 x 8 = 80 bytes after the start. ✓ <br> Answer: $4{,}280$ ✓ | 2 | M1 A1 | Final answer $4{,}280$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | The 8-byte field starts at offset 8 after 7 bytes of padding. ✓ <br> The 1-byte field starts at offset 18. ✓ <br> The 4-byte field starts at offset 20 after 1 byte of padding. ✓ <br> Answer: $24$ ✓ | 4 | M1 M1 M1 A1 | Final answer $24$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | $A \setminus B = \{2, 7, 9\}$. ✓ <br> Answer: $\texttt{1,\ 2,\ 3,\ 5,\ 7,\ 8,\ 9}$ ✓ | 2 | M1 A1 | Final answer $\texttt{1,\ 2,\ 3,\ 5,\ 7,\ 8,\ 9}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | From 1 you can reach 2, 3, 4. ✓ <br> From 3 you can reach 2, 4. ✓ <br> From 5 you can reach 2, 4. ✓ <br> Answer: $8$ ✓ | 4 | M1 M1 M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Elements in both sets are counted twice, so subtract them once. ✓ <br> Answer: $86$ ✓ | 2 | M1 A1 | Final answer $86$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | $Q \rightarrow P$ is true in 3 of the 4 rows for P and Q. ✓ <br> Take R = true and R = false in turn: true rows when R is true: 4 and true rows when R is false: 1. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Flagged and faulty: 0.04 × 0.99 = 0.0396. ✓ <br> Flagged and not faulty: 0.96 × 0.01 = 0.0096. ✓ <br> Flagged in total: 0.0492. ✓ <br> Answer: $0.8049$ ✓ | 4 | M1 M1 M1 A1 | Final answer $0.8049$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | This is a combination: $\binom{8}{4}$. ✓ <br> Answer: $70$ ✓ | 2 | M1 A1 | Final answer $70$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | There are 6 letters, so $6! = 720$ orders if all were different. ✓ <br> Repeated letters: O appears 2 times. Divide by 2! = 2. ✓ <br> Answer: $360$ ✓ | 3 | M1 M1 A1 | Final answer $360$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Multiples of 9: 37. ✓ <br> Multiples of both are multiples of 18: 18. ✓ <br> Answer: $185$ ✓ | 3 | M1 M1 A1 | Final answer $185$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | f(2) = 2 × 8 + 4 = 20. ✓ <br> f(4) = 2 × 44 + 4 = 92. ✓ <br> Answer: $188$ ✓ | 3 | M1 M1 A1 | Final answer $188$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | 45 ÷ 3, rounded up, is 15. ✓ <br> Answer: $15$ ✓ | 2 | M1 A1 | Final answer $15$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | The invariant is 70 = q × 7 + rem. ✓ <br> The loop ends with rem less than 7, so q = 10 and rem = 0. ✓ <br> Answer: $1{,}000$ ✓ | 3 | M1 M1 A1 | Final answer $1{,}000$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | The sum is $n(n+1)/2$. ✓ <br> Answer: $276$ ✓ | 2 | M1 A1 | Final answer $276$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (e) | At n = 25: 625 and 650, so the claim holds. ✓ <br> At n = 26: 676 and 675, so it fails. ✓ <br> Answer: $26$ ✓ | 3 | M1 M1 A1 | Final answer $26$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | The slowest instruction is `lw`, which uses every unit and writes a register. ✓ <br> Answer: $780$ ✓ | 2 | M1 A1 | Final answer $780$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | `bne` branches when the registers are not equal, so the branch is not taken. ✓ <br> The next PC is PC + 4 = 272 + (4) = 276 in decimal. ✓ <br> Answer: $\texttt{114}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{114}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | In binary: 101001110101 10110 110 01011 0010011. ✓ <br> The immediate field is 101001110101, which is 2677 as an unsigned number. ✓ <br> Answer: $-1{,}419$ ✓ | 3 | M1 M1 A1 | Final answer $-1{,}419$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | The part that does not change takes 0.4 of the old time. ✓ <br> The improved part now takes 0.6 / 16 = 0.0375. ✓ <br> Answer: $2.286$ ✓ | 3 | M1 M1 A1 | Final answer $2.286$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (e) | `lw` needs 240 + 80 + 250 + 200 + 80 = 850 ps. ✓ <br> `beq` needs 240 + 80 + 250 = 570 ps. ✓ <br> Answer: $280$ ✓ | 3 | M1 M1 A1 | Final answer $280$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | Every object is on the heap and names hold references to it ✓ <br> Each object has a count of the references to it ✓ <br> The object is freed as soon as its count reaches zero ✓ <br> A garbage collector finds groups of objects in cycles that cannot be reached ✓ <br> This prevents most leaks and use-after-free bugs that occur when programmers free memory by hand ✓ <br> It costs time and memory for the counts and the collector, so manual management can be faster and more predictable ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
