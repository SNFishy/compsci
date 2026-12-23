---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "AP2-01"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP2-01"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP2-01 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP2-01", "where": "ms", "marks": 100})
```

> [!ms] AP2-01 Mark Scheme · A-level Paper 2 · Computer systems · Paper 1
> Maximum mark **100**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | MAX and MIN pick out one of the ages. ✓ <br> Answer: $53$ ✓ | 2 | M1 A1 | Final answer $53$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | After `UPDATE`, the stock values are 14, 15, 17, 27, 13. ✓ <br> After `DELETE`, the stock values are 14, 15, 17, 13. ✓ <br> Answer: $59$ ✓ | 3 | M1 M1 A1 | Final answer $59$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | There is no join condition, so every row is paired with every row of the other table. ✓ <br> Answer: $2{,}376$ ✓ | 2 | M1 A1 | Final answer $2{,}376$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Do a bitwise AND of the address and the mask. A mask byte of 255 keeps the byte and 0 clears it. ✓ <br> Byte 3: 244 is 11110100 and 240 is 11110000. AND gives 11110000 = 240. ✓ <br> Answer: $\texttt{192.168.240.0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{192.168.240.0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Time = 240 ÷ 100. ✓ <br> Answer: $2.4\text{ s}$ ✓ | 2 | M1 A1 | Final answer $2.4\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | $\log_2 32 = 5$, so each signal change carries 5 bits. ✓ <br> Answer: $5{,}000$ ✓ | 2 | M1 A1 | Final answer $5{,}000$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | Answer: $22$ ✓ | 1 | B1 | Final answer $22$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Rising edges happen on reaching steps 2, 5, 7. ✓ <br> At each of those steps Q copies D, and at every other step it keeps its value. ✓ <br> Answer: $\texttt{0000110}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0000110}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Work out each gate for each row, from the inside of the expression outwards. ✓ <br> Q is 1 in rows 001, 011, 110, 111. ✓ <br> Answer: $\texttt{01010011}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{01010011}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | $9 \times 4 = 36$ for the XOR gates. ✓ <br> Answer: $45$ ✓ | 2 | M1 A1 | Final answer $45$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | 2024 + 70 = 2094. ✓ <br> Answer: $2{,}094$ ✓ | 2 | M1 A1 | Final answer $2{,}094$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Answer: $500$ ✓ | 1 | B1 | Final answer $500$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Compare with 17.5 million and take the higher value. ✓ <br> Answer: $17.5$ ✓ | 2 | M1 A1 | Final answer $17.5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Power: 118 × 40 = 4720 W = 4.72 kW. ✓ <br> Time: 10 × 150 = 1500 hours. ✓ <br> Answer: $7080\text{ kWh}$ ✓ | 3 | M1 M1 A1 | Final answer $7080\text{ kWh}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | $2 = 2^1$, so 1 variable is removed. ✓ <br> Answer: $4$ ✓ | 2 | M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Fill in the truth table for F. ✓ <br> F is 1 for ABC = 001, 010, 100, 101, 110, 111. ✓ <br> Answer: $\texttt{1,\ 2,\ 4,\ 5,\ 6,\ 7}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{1,\ 2,\ 4,\ 5,\ 6,\ 7}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | In the order ABC = 000 to 111, F is 11000011. ✓ <br> In the same order, G is 11101010. ✓ <br> They differ for 010, 100, 111. ✓ <br> Answer: $3$ ✓ | 4 | M1 M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Shifting left by 1 multiplies by $2^1 = 2$ (no 1 is lost). ✓ <br> Answer: $230$ ✓ | 2 | M1 A1 | Final answer $230$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | $90$ is 01011010. ✓ <br> $-58$ is 11000110. ✓ <br> Answer: $\texttt{00100000}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{00100000}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | Shift the mantissa left 3 places: 1.0001000. ✓ <br> Reduce the exponent by 3: $0 - 3 = -3$, which is 1101. ✓ <br> Answer: $\texttt{10001000,\ 1101}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{10001000,\ 1101}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | Divide by the true value: $0.09 \div 7.41$. ✓ <br> Answer: $1.215$ ✓ | 2 | M1 A1 | Final answer $1.215$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | Saved: $288 - 36 = 252$ MB. ✓ <br> Answer: $87.5$ ✓ | 2 | M1 A1 | Final answer $87.5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | C to J, A to H, C to J, H to O, E to L. ✓ <br> Answer: $\texttt{JHJOL}$ ✓ | 2 | M1 A1 | Final answer $\texttt{JHJOL}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | XOR with the same key undoes the encryption. ✓ <br> Answer: $\texttt{1001100}$ ✓ | 2 | M1 A1 | Final answer $\texttt{1001100}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | Write out each letter the number of times given. ✓ <br> Answer: $\texttt{BWWWBWWWWWBBBWW}$ ✓ | 2 | M1 A1 | Final answer $\texttt{BWWWBWWWWWBBBWW}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (e) | Each of the 13 people pairs with 12 others, and each pair is counted twice. ✓ <br> Answer: $78$ ✓ | 2 | M1 A1 | Final answer $78$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | The loop runs 5 times, until R2 is 0. ✓ <br> Each pass adds R1 = 4 to R0. ✓ <br> Answer: $24$ ✓ | 3 | M1 M1 A1 | Final answer $24$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | The loop runs until n reaches 0, which is 3 times. ✓ <br> Each pass adds 6 to t. ✓ <br> Answer: $24$ ✓ | 3 | M1 M1 A1 | Final answer $24$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | The clock gives 1 billion cycles each second. ✓ <br> Answer: $24$ ✓ | 2 | M1 A1 | Final answer $24$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | Each pass takes 7 from the accumulator. ✓ <br> The values are 18, 11, 4 and then -3, which is negative, so the program halts. ✓ <br> Answer: $\texttt{18,\ 11,\ 4}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{18,\ 11,\ 4}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | Bits stored: $960000 \times 8 = 7680000$. ✓ <br> Bits per second: $48000 \times 8 \times 2 = 768000$. ✓ <br> Answer: $10$ ✓ | 3 | M1 M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | Answer: $74$ ✓ | 1 | B1 | Final answer $74$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | $1000 \times 480 = 480000$ pixels. ✓ <br> $480000 \times 24 = 11520000$ bits. ✓ <br> Answer: $1{,}440{,}000$ ✓ | 3 | M1 M1 A1 | Final answer $1{,}440{,}000$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (d) | $2^{11} = 2048$ is enough. ✓ <br> Answer: $11$ ✓ | 2 | M1 A1 | Final answer $11$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (e) | Digits multiplied by 3 add up to 31, giving $93$. ✓ <br> The total is 137, and $137 \operatorname{MOD} 10 = 7$. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | Priority 5 is higher than 3, so the first routine is paused and its registers are pushed onto the stack. ✓ <br> The second runs from 21 to 25, and the first then has 1 ms left. ✓ <br> Answer: $\texttt{26,\ 25}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{26,\ 25}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (b) | The order is A, B, C, D. ✓ <br> They finish at 5, 7, 15, 27. ✓ <br> Answer: $13.5$ ✓ | 3 | M1 M1 A1 | Final answer $13.5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (c) | Page: $1195 \operatorname{DIV} 1024 = 1$. ✓ <br> Offset: $1195 \operatorname{MOD} 1024 = 171$. ✓ <br> Page 1 is in frame 17. ✓ <br> Answer: $17{,}579$ ✓ | 4 | M1 M1 M1 A1 | Final answer $17{,}579$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (d) | They hold $15 \times 8 = 120$ KB. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 11
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 11 (a) | An interpreter is useful in development because code can be tested at once and errors are located quickly ✓ <br> A compiler should be used for release because machine code runs faster ✓ <br> Compiled code also hides the source and does not need a translator on the user's machine ✓ <br> The game must be compiled separately for each type of processor and operating system ✓ <br> Alternatively, bytecode runs on any machine with the virtual machine but is slower than machine code ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
