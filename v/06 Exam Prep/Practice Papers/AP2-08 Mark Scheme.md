---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "AP2-08"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP2-08"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP2-08 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP2-08", "where": "ms", "marks": 100})
```

> [!ms] AP2-08 Mark Scheme · A-level Paper 2 · Computer systems · Paper 8
> Maximum mark **100**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Each run needs $8 + 8 = 16$ bits. ✓ <br> Answer: $48$ ✓ | 2 | M1 A1 | Final answer $48$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | L to X, O to A, G to S, I to U, C to O. ✓ <br> Answer: $\texttt{XASUO}$ ✓ | 2 | M1 A1 | Final answer $\texttt{XASUO}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | Saved: $144 - 36 = 108$ MB. ✓ <br> Answer: $75$ ✓ | 2 | M1 A1 | Final answer $75$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Rising edges happen on reaching steps 2, 4, 6, 8. ✓ <br> At each of those steps Q copies D, and at every other step it keeps its value. ✓ <br> Answer: $\texttt{11100000}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{11100000}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Work out each gate for each row, from the inside of the expression outwards. ✓ <br> Q is 1 in rows 100. ✓ <br> Answer: $\texttt{00001000}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{00001000}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Digits multiplied by 3 add up to 37, giving $111$. ✓ <br> The total is 145, and $145 \operatorname{MOD} 10 = 5$. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Groups 1, 3, 5 contain an error that is corrected. ✓ <br> Answer: $\texttt{11101}$ ✓ | 2 | M1 A1 | Final answer $\texttt{11101}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Answer: $85$ ✓ | 1 | B1 | Final answer $85$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Check in denary: $54 + 71 = 125$. ✓ <br> Answer: $\texttt{01111101}$ ✓ | 2 | M1 A1 | Final answer $\texttt{01111101}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | The point moves 3 places, so divide by $2^3 = 8$. ✓ <br> Answer: $-13.125$ ✓ | 2 | M1 A1 | Final answer $-13.125$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | AND gives 1 only where both bits are 1, column by column. ✓ <br> Answer: $\texttt{10110100}$ ✓ | 2 | M1 A1 | Final answer $\texttt{10110100}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Shifting left by 3 multiplies by $2^3 = 8$ (no 1 is lost). ✓ <br> Answer: $200$ ✓ | 2 | M1 A1 | Final answer $200$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Power: 171 × 30 = 5130 W = 5.13 kW. ✓ <br> Time: 9 × 100 = 900 hours. ✓ <br> Answer: $4617\text{ kWh}$ ✓ | 3 | M1 M1 A1 | Final answer $4617\text{ kWh}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Rate for X: 8 ÷ 50 = 0.1600. ✓ <br> Rate for Y: 168 ÷ 250 = 0.6720. ✓ <br> Answer: $0.2381$ ✓ | 3 | M1 M1 A1 | Final answer $0.2381$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | 2008 + 70 = 2078. ✓ <br> Answer: $2{,}078$ ✓ | 2 | M1 A1 | Final answer $2{,}078$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | The loop runs until n reaches 0, which is 5 times. ✓ <br> Each pass takes 8 from t. ✓ <br> Answer: $15$ ✓ | 3 | M1 M1 A1 | Final answer $15$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | The loop runs 5 times, until R2 is 0. ✓ <br> Each pass adds R1 = 3 to R0. ✓ <br> Answer: $22$ ✓ | 3 | M1 M1 A1 | Final answer $22$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | The operand is the value itself. ✓ <br> Answer: $43$ ✓ | 2 | M1 A1 | Final answer $43$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | In the order ABC = 000 to 111, F is 11101110. ✓ <br> In the same order, G is 10001000. ✓ <br> They differ for 001, 010, 101, 110. ✓ <br> Answer: $4$ ✓ | 4 | M1 M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | $4 = 2^2$, so 2 variables are removed. ✓ <br> Answer: $1$ ✓ | 2 | M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | BC = 01: F = 1. ✓ <br> BC = 10: F = 0. ✓ <br> Answer: $\texttt{0100}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0100}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | The order of running is A 0 to 2; B 2 to 4; C 4 to 6; D 6 to 7; A 7 to 9; C 9 to 11; A 11 to 13; C 13 to 15; A 15 to 16; C 16 to 18. ✓ <br> They finish at B 4, D 7, A 16, C 18. ✓ <br> Answer: $\texttt{B,\ D,\ A,\ C}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{B,\ D,\ A,\ C}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | They hold $180 \times 2 = 360$ KB. ✓ <br> Answer: $1$ ✓ | 2 | M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | The order is A, B, C, D. ✓ <br> They finish at 2, 6, 9, 19. ✓ <br> Answer: $9$ ✓ | 3 | M1 M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | The tokens are `while`, `rate`, `<`, `score`, `+`, `40`, `:`. ✓ <br> Answer: $7$ ✓ | 2 | M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | The other 197 each finish one cycle later. ✓ <br> Answer: $200$ ✓ | 2 | M1 A1 | Final answer $200$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | The opcode has $16 - 9 = 7$ bits. ✓ <br> Answer: $128$ ✓ | 2 | M1 A1 | Final answer $128$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | STA z changes z to 33. ✓ <br> ADD x gives 13. ✓ <br> Answer: $13$ ✓ | 3 | M1 M1 A1 | Final answer $13$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (d) | Location 21 holds 37, which is the address of the data. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (e) | The clock gives 2 billion cycles each second. ✓ <br> Answer: $18$ ✓ | 2 | M1 A1 | Final answer $18$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | Time = 408 ÷ 10. ✓ <br> Answer: $40.8\text{ s}$ ✓ | 2 | M1 A1 | Final answer $40.8\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (b) | There are 25 network bits, so 32 - 25 = 7 host bits. ✓ <br> $2^{7} = 128$ addresses in all. ✓ <br> Answer: $126$ ✓ | 3 | M1 M1 A1 | Final answer $126$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (c) | Answer: $21$ ✓ | 1 | B1 | Final answer $21$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (d) | Bits per signal change: 28800 ÷ 9600 = 3. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (e) | Sum of the shares: 1 ÷ 1 + 0.5 ÷ 2 = 1.2500. ✓ <br> PR(A) = 0.15 + 0.85 × 1.2500. ✓ <br> Answer: $1.212$ ✓ | 3 | M1 M1 A1 | Final answer $1.212$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 11
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 11 (a) | MAX and MIN pick out one of the ages. ✓ <br> Answer: $62$ ✓ | 2 | M1 A1 | Final answer $62$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 11 (b) | Lena has CustID 3. ✓ <br> Totals of orders with CustID 3: 37. ✓ <br> Answer: $37$ ✓ | 3 | M1 M1 A1 | Final answer $37$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 11 (c) | After `DELETE`, the stock values are 26, 1, 6, 20. ✓ <br> After `UPDATE`, the stock values are 26, 6, 11, 20. ✓ <br> Answer: $63$ ✓ | 3 | M1 M1 A1 | Final answer $63$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 11 (d) | The WHERE clause keeps: Dev, Lena, Iris, Hugo. ✓ <br> Sort by Age in descending order. ✓ <br> Answer: $\texttt{Iris,\ Lena,\ Hugo,\ Dev}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{Iris,\ Lena,\ Hugo,\ Dev}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 12
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 12 (a) | A half adder uses XOR for the sum and AND for the carry of two bits ✓ <br> A full adder also takes a carry in, using two half adders and an OR gate ✓ <br> Eight full adders are joined so that each carry out feeds the next carry in ✓ <br> The answer is only right after the carry has passed through all the columns ✓ <br> The outputs go to the D inputs of eight flip-flops, which form a register ✓ <br> On the clock edge the result is stored and held until the next edge ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
