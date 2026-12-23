---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "AP2-03"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP2-03"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP2-03 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP2-03", "where": "ms", "marks": 100})
```

> [!ms] AP2-03 Mark Scheme · A-level Paper 2 · Computer systems · Paper 3
> Maximum mark **100**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Size in megabits: $64 \times 8 = 512$. ✓ <br> Answer: $102.4$ ✓ | 2 | M1 A1 | Final answer $102.4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Answer: $14{,}800$ ✓ | 1 | B1 | Final answer $14{,}800$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | The total must be odd, so the parity bit is 0. ✓ <br> Answer: $\texttt{01011101}$ ✓ | 2 | M1 A1 | Final answer $\texttt{01011101}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | Groups 2, 3, 4 contain an error that is corrected. ✓ <br> Answer: $\texttt{11101}$ ✓ | 2 | M1 A1 | Final answer $\texttt{11101}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Each of the 86 rows of Cinema matches exactly one row of Film. ✓ <br> Answer: $86$ ✓ | 2 | M1 A1 | Final answer $86$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Keep the orders with Total more than 22: 21, 22, 24, 25. ✓ <br> Answer: $4$ ✓ | 2 | M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | The stored level is 70. ✓ <br> The correct level is 78 - 9 - 8 = 61. ✓ <br> Answer: $9$ ✓ | 3 | M1 M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | $\log_2 64 = 6$, so each signal change carries 6 bits. ✓ <br> Answer: $3{,}600$ ✓ | 2 | M1 A1 | Final answer $3{,}600$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Do a bitwise AND of the address and the mask. A mask byte of 255 keeps the byte and 0 clears it. ✓ <br> Byte 3: 134 is 10000110 and 252 is 11111100. AND gives 10000100 = 132. ✓ <br> Answer: $\texttt{192.168.132.0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{192.168.132.0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | 25104 ÷ 1200 = 20.920. ✓ <br> Answer: $21$ ✓ | 2 | M1 A1 | Final answer $21$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | STA z changes z to 32. ✓ <br> ADD y gives 4. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | The address is $35 + 3 = 38$. ✓ <br> Answer: $74$ ✓ | 2 | M1 A1 | Final answer $74$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Each pass takes 5 from the accumulator. ✓ <br> The values are 8, 3 and then -2, which is negative, so the program halts. ✓ <br> Answer: $\texttt{8,\ 3}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{8,\ 3}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Innocent people flagged: 250. ✓ <br> Wanted people flagged: 18. ✓ <br> Answer: $6.716$ ✓ | 3 | M1 M1 A1 | Final answer $6.716$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Compare with 17.5 million and take the higher value. ✓ <br> Answer: $17.5$ ✓ | 2 | M1 A1 | Final answer $17.5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Rate for X: 39 ÷ 120 = 0.3250. ✓ <br> Rate for Y: 166 ÷ 250 = 0.6640. ✓ <br> Answer: $0.4895$ ✓ | 3 | M1 M1 A1 | Final answer $0.4895$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | The order is B, D, C, A. ✓ <br> They finish at 4, 11, 20, 32. ✓ <br> Answer: $16.75$ ✓ | 3 | M1 M1 A1 | Final answer $16.75$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | $12103 \operatorname{MOD} 2048 = 1863$. ✓ <br> Answer: $\texttt{5,\ 1863}$ ✓ | 2 | M1 A1 | Final answer $\texttt{5,\ 1863}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | Answer: $21$ ✓ | 1 | B1 | Final answer $21$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | The tokens are `tax`, `=`, `(`, `score`, `+`, `price`, `)`, `*`, `52`. ✓ <br> Answer: $9$ ✓ | 2 | M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | OR gives 1 where at least one bit is 1, column by column. ✓ <br> Answer: $\texttt{01111111}$ ✓ | 2 | M1 A1 | Final answer $\texttt{01111111}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | Divide by the true value: $0.07 \div 6.43$. ✓ <br> Answer: $1.089$ ✓ | 2 | M1 A1 | Final answer $1.089$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | $-128 + 64 + 16 + 2 + 1$. ✓ <br> Answer: $-45$ ✓ | 2 | M1 A1 | Final answer $-45$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | The most negative mantissa is 1.0000000, which is $-1$. ✓ <br> The largest exponent is 3. ✓ <br> Answer: $-8$ ✓ | 3 | M1 M1 A1 | Final answer $-8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | Write out each letter the number of times given. ✓ <br> Answer: $\texttt{BBBBWWBWWBBBBWW}$ ✓ | 2 | M1 A1 | Final answer $\texttt{BBBBWWBWWBBBBWW}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | E to T, Z to O, H to W, P to E, C to R. ✓ <br> Answer: $\texttt{TOWER}$ ✓ | 2 | M1 A1 | Final answer $\texttt{TOWER}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | Original: $100 \times 24 = 2400$ bits. ✓ <br> Encoded: $4 \times (8 + 24) = 128$ bits. ✓ <br> Answer: $2{,}272$ ✓ | 3 | M1 M1 A1 | Final answer $2{,}272$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | XOR each pair of bits: 1 where they differ and 0 where they match. ✓ <br> Answer: $\texttt{0100010}$ ✓ | 2 | M1 A1 | Final answer $\texttt{0100010}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | Gate 2: 0 XOR 1 = 1. ✓ <br> Gate 4: 0 OR 0 = 0. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{1,\ 1,\ 0,\ 0}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{1,\ 1,\ 0,\ 0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | Work out each gate for each row, from the inside of the expression outwards. ✓ <br> Q is 1 in rows 010, 110, 111. ✓ <br> Answer: $\texttt{00100011}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{00100011}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | $8 \times 1 = 8$ for the NOT gates. ✓ <br> Answer: $48$ ✓ | 2 | M1 A1 | Final answer $48$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | The first term covers 2 cells and the second covers 2. ✓ <br> They share 0 cells. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (b) | Split any bar with De Morgan first if that makes it easier. ✓ <br> F is 1 for ABC = 011, 101, 111. ✓ <br> Answer: $\texttt{00010101}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{00010101}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (c) | BC = 01: F = 1. ✓ <br> BC = 10: F = 1. ✓ <br> Answer: $\texttt{0101}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0101}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (d) | The number of variables removed is $5 - 1 = 4$. ✓ <br> Answer: $16$ ✓ | 2 | M1 A1 | Final answer $16$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 11
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 11 (a) | Number of packets: 74702 ÷ 500, rounded up, is 150. ✓ <br> Headers: 150 × 60 = 9000 bytes. ✓ <br> Answer: $83{,}702$ ✓ | 3 | M1 M1 A1 | Final answer $83{,}702$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 11 (b) | Answer: $25$ ✓ | 1 | B1 | Final answer $25$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 11 (c) | Sum of the shares: 1 ÷ 5 + 2 ÷ 2 = 1.2000. ✓ <br> PR(A) = 0.15 + 0.85 × 1.2000. ✓ <br> Answer: $1.17$ ✓ | 3 | M1 M1 A1 | Final answer $1.17$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 11 (d) | $\log_2 32 = 5$, so each signal change carries 5 bits. ✓ <br> Answer: $6{,}000$ ✓ | 2 | M1 A1 | Final answer $6{,}000$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 11 (e) | The network address is 10.18.117.0. ✓ <br> There are 5 host bits. Set them all to 1. ✓ <br> Answer: $\texttt{10.18.117.31}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{10.18.117.31}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 12
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 12 (a) | An interpreter is useful in development because code can be tested at once and errors are located quickly ✓ <br> A compiler should be used for release because machine code runs faster ✓ <br> Compiled code also hides the source and does not need a translator on the user's machine ✓ <br> The game must be compiled separately for each type of processor and operating system ✓ <br> Alternatively, bytecode runs on any machine with the virtual machine but is slower than machine code ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
