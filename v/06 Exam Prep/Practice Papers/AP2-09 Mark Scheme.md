---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "AP2-09"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP2-09"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP2-09 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP2-09", "where": "ms", "marks": 100})
```

> [!ms] AP2-09 Mark Scheme · A-level Paper 2 · Computer systems · Paper 9
> Maximum mark **100**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Saved: $5 - 2 = 3$ MB. ✓ <br> Answer: $60$ ✓ | 2 | M1 A1 | Final answer $60$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | XOR each pair of bits: 1 where they differ and 0 where they match. ✓ <br> Answer: $\texttt{0001111}$ ✓ | 2 | M1 A1 | Final answer $\texttt{0001111}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Answer: $21{,}800$ ✓ | 1 | B1 | Final answer $21{,}800$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Digits multiplied by 3 add up to 34, giving $102$. ✓ <br> The total is 133, and $133 \operatorname{MOD} 10 = 3$. ✓ <br> Answer: $7$ ✓ | 3 | M1 M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | The total must be even, so the parity bit is 0. ✓ <br> Answer: $\texttt{00010001}$ ✓ | 2 | M1 A1 | Final answer $\texttt{00010001}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | The tokens are `if`, `y`, `>`, `8`, `:`. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The order is D, A, B, C. ✓ <br> They finish at 2, 5, 11, 19. ✓ <br> Answer: $9.25$ ✓ | 3 | M1 M1 A1 | Final answer $9.25$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | They hold $76 \times 4 = 304$ KB. ✓ <br> Answer: $3$ ✓ | 2 | M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | $2280 \operatorname{MOD} 512 = 232$. ✓ <br> Answer: $\texttt{4,\ 232}$ ✓ | 2 | M1 A1 | Final answer $\texttt{4,\ 232}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Keep the orders with Total more than 23: 20, 21, 22, 23, 24, 25. ✓ <br> Answer: $6$ ✓ | 2 | M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | After `UPDATE`, the stock values are 16, 8, 6, 36, 14. ✓ <br> After `DELETE`, the stock values are 8, 6, 14. ✓ <br> Answer: $28$ ✓ | 3 | M1 M1 A1 | Final answer $28$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | MAX and MIN pick out one of the ages. ✓ <br> Answer: $17$ ✓ | 2 | M1 A1 | Final answer $17$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | The stored level is 77. ✓ <br> The correct level is 83 - 3 - 6 = 74. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | BC = 01: F = 0. ✓ <br> BC = 10: F = 1. ✓ <br> Answer: $\texttt{0011}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0011}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | In the order ABC = 000 to 111, F is 01011010. ✓ <br> In the same order, G is 11011100. ✓ <br> They differ for 000, 101, 110. ✓ <br> Answer: $3$ ✓ | 4 | M1 M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Split any bar with De Morgan first if that makes it easier. ✓ <br> F is 1 for ABC = 000, 001, 010, 011, 110. ✓ <br> Answer: $\texttt{11110010}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{11110010}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | The exponent is 1. ✓ <br> The mantissa is 0.6875. ✓ <br> Answer: $1.375$ ✓ | 3 | M1 M1 A1 | Final answer $1.375$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | Split into nibbles: 0001 1011. ✓ <br> Answer: $\texttt{1B}$ ✓ | 2 | M1 A1 | Final answer $\texttt{1B}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | The point moves 3 places, so divide by $2^3 = 8$. ✓ <br> Answer: $2.875$ ✓ | 2 | M1 A1 | Final answer $2.875$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | Values are $1 \div 8 = 0.125$ apart. ✓ <br> The nearest to 2.6 is 2.625. ✓ <br> Answer: $0.025$ ✓ | 3 | M1 M1 A1 | Final answer $0.025$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | Answer: Tuesday ✓ | 1 | B1 | Final answer $\text{Tuesday}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | Rate for X: 26 ÷ 120 = 0.2167. ✓ <br> Rate for Y: 43 ÷ 60 = 0.7167. ✓ <br> Answer: $0.3023$ ✓ | 3 | M1 M1 A1 | Final answer $0.3023$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | Innocent people flagged: 2500. ✓ <br> Wanted people flagged: 32. ✓ <br> Answer: $1.264$ ✓ | 3 | M1 M1 A1 | Final answer $1.264$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | Compare with 17.5 million and take the higher value. ✓ <br> Answer: $85.44$ ✓ | 2 | M1 A1 | Final answer $85.44$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (e) | 1993 + 70 = 2063. ✓ <br> Answer: $2{,}063$ ✓ | 2 | M1 A1 | Final answer $2{,}063$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | Rising edges happen on reaching steps 2, 4, 6. ✓ <br> At each of those steps Q copies D, and at every other step it keeps its value. ✓ <br> Answer: $\texttt{0110000}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0110000}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | Column 1: $0 + 0 + 0$ gives sum 0, carry 0. ✓ <br> Column 3: $1 + 1 + 0$ gives sum 0, carry 1. ✓ <br> Answer: $\texttt{0,\ 0,\ 0,\ 1}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 0,\ 0,\ 1}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | Work out each gate for each row, from the inside of the expression outwards. ✓ <br> Q is 1 in rows 010, 011, 100, 110. ✓ <br> Answer: $\texttt{00111010}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{00111010}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | $7 \times 1 = 7$ for the NOT gates. ✓ <br> Answer: $23$ ✓ | 2 | M1 A1 | Final answer $23$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | STA z changes z to 37. ✓ <br> ADD z gives 101. ✓ <br> Answer: $101$ ✓ | 3 | M1 M1 A1 | Final answer $101$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | Each pass takes 5 from the accumulator. ✓ <br> The values are 12, 7, 2 and then -3, which is negative, so the program halts. ✓ <br> Answer: $\texttt{12,\ 7,\ 2}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{12,\ 7,\ 2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | The loop runs 4 times, until R2 is 0. ✓ <br> Each pass doubles R0 with a left shift. ✓ <br> Answer: $48$ ✓ | 3 | M1 M1 A1 | Final answer $48$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (d) | The clock gives 4 billion cycles each second. ✓ <br> Answer: $2.5$ ✓ | 2 | M1 A1 | Final answer $2.5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | There are 26 network bits, so 32 - 26 = 6 host bits. ✓ <br> $2^{6} = 64$ addresses in all. ✓ <br> Answer: $62$ ✓ | 3 | M1 M1 A1 | Final answer $62$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (b) | Number of packets: 4380 ÷ 1000, rounded up, is 5. ✓ <br> Headers: 5 × 20 = 100 bytes. ✓ <br> Answer: $4{,}480$ ✓ | 3 | M1 M1 A1 | Final answer $4{,}480$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (c) | Bits per signal change: 30000 ÷ 5000 = 6. ✓ <br> Answer: $64$ ✓ | 2 | M1 A1 | Final answer $64$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (d) | Sum of the shares: 1 ÷ 3 + 1.5 ÷ 2 = 1.0833. ✓ <br> PR(A) = 0.15 + 0.85 × 1.0833. ✓ <br> Answer: $1.071$ ✓ | 3 | M1 M1 A1 | Final answer $1.071$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (e) | Time = 608 ÷ 8. ✓ <br> Answer: $76\text{ s}$ ✓ | 2 | M1 A1 | Final answer $76\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 11
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 11 (a) | An interpreter is useful in development because code can be tested at once and errors are located quickly ✓ <br> A compiler should be used for release because machine code runs faster ✓ <br> Compiled code also hides the source and does not need a translator on the user's machine ✓ <br> The game must be compiled separately for each type of processor and operating system ✓ <br> Alternatively, bytecode runs on any machine with the virtual machine but is slower than machine code ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
