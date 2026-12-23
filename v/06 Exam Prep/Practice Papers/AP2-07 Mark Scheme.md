---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "AP2-07"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "AP2-07"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/AP2-07 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "AP2-07", "where": "ms", "marks": 100})
```

> [!ms] AP2-07 Mark Scheme · A-level Paper 2 · Computer systems · Paper 7
> Maximum mark **100**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The total must be even, so the parity bit is 0. ✓ <br> Answer: $\texttt{01001000}$ ✓ | 2 | M1 A1 | Final answer $\texttt{01001000}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | $500 \times 600 = 300000$ pixels. ✓ <br> $300000 \times 16 = 4800000$ bits. ✓ <br> Answer: $600{,}000$ ✓ | 3 | M1 M1 A1 | Final answer $600{,}000$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Priority 2 is lower than 7, so the second interrupt waits. ✓ <br> The first runs from 20 to 27, and the second then runs. ✓ <br> Answer: $\texttt{27,\ 31}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{27,\ 31}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | They hold $9 \times 16 = 144$ KB. ✓ <br> Answer: $11$ ✓ | 2 | M1 A1 | Final answer $11$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | XOR with the same key undoes the encryption. ✓ <br> Answer: $\texttt{1010101}$ ✓ | 2 | M1 A1 | Final answer $\texttt{1010101}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The runs are 7 W, 3 B, 4 W, 3 B, 5 W, 7 B. ✓ <br> Answer: $\texttt{7W3B4W3B5W7B}$ ✓ | 2 | M1 A1 | Final answer $\texttt{7W3B4W3B5W7B}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Each of the 8 people pairs with 7 others, and each pair is counted twice. ✓ <br> Answer: $28$ ✓ | 2 | M1 A1 | Final answer $28$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Do a bitwise AND of the address and the mask. A mask byte of 255 keeps the byte and 0 clears it. ✓ <br> Byte 3: 188 is 10111100 and 254 is 11111110. AND gives 10111100 = 188. ✓ <br> Answer: $\texttt{10.44.188.0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{10.44.188.0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | The network address is 192.168.1.144. ✓ <br> There are 4 host bits. Set them all to 1. ✓ <br> Answer: $\texttt{192.168.1.159}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{192.168.1.159}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | In the order ABC = 000 to 111, F is 11111010. ✓ <br> In the same order, G is 10100000. ✓ <br> They differ for 001, 011, 100, 110. ✓ <br> Answer: $4$ ✓ | 4 | M1 M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Split any bar with De Morgan first if that makes it easier. ✓ <br> F is 1 for ABC = 000, 100, 101. ✓ <br> Answer: $\texttt{10001100}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{10001100}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | OR gives 1 where at least one bit is 1, column by column. ✓ <br> Answer: $\texttt{11111110}$ ✓ | 2 | M1 A1 | Final answer $\texttt{11111110}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | $-128 + 32 + 4 + 1$. ✓ <br> Answer: $-91$ ✓ | 2 | M1 A1 | Final answer $-91$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | Values are $1 \div 4 = 0.25$ apart. ✓ <br> The nearest to 5.97 is 6. ✓ <br> Answer: $0.03$ ✓ | 3 | M1 M1 A1 | Final answer $0.03$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | $156 + 197 = 353$, which is more than 255, so overflow occurs. ✓ <br> Answer: $97$ ✓ | 2 | M1 A1 | Final answer $97$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | 1958 + 70 = 2028. ✓ <br> Answer: $2{,}028$ ✓ | 2 | M1 A1 | Final answer $2{,}028$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | Answer: $19$ ✓ | 1 | B1 | Final answer $19$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | Answer: $250$ ✓ | 1 | B1 | Final answer $250$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | Compare with 17.5 million and take the higher value. ✓ <br> Answer: $17.5$ ✓ | 2 | M1 A1 | Final answer $17.5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (e) | Rate for X: 10 ÷ 40 = 0.2500. ✓ <br> Rate for Y: 31 ÷ 50 = 0.6200. ✓ <br> Answer: $0.4032$ ✓ | 3 | M1 M1 A1 | Final answer $0.4032$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | STA z changes z to 94. ✓ <br> ADD x gives 112. ✓ <br> Answer: $112$ ✓ | 3 | M1 M1 A1 | Final answer $112$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | Each pass takes 6 from the accumulator. ✓ <br> The values are 24, 18, 12, 6, 0 and then -6, which is negative, so the program halts. ✓ <br> Answer: $\texttt{24,\ 18,\ 12,\ 6,\ 0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{24,\ 18,\ 12,\ 6,\ 0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | The loop runs until n reaches 0, which is 3 times. ✓ <br> Each pass adds 5 to t. ✓ <br> Answer: $22$ ✓ | 3 | M1 M1 A1 | Final answer $22$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | The operand is the value itself. ✓ <br> Answer: $39$ ✓ | 2 | M1 A1 | Final answer $39$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | $4 \times 4 = 16$ for the XOR gates. ✓ <br> Answer: $52$ ✓ | 2 | M1 A1 | Final answer $52$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | Work out each gate for each row, from the inside of the expression outwards. ✓ <br> Q is 1 in rows 000, 001, 010, 011, 100. ✓ <br> Answer: $\texttt{11111000}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{11111000}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | With 3 inputs there are 8 rows. ✓ <br> Q is 1 for 000, 001, 010, 011, 110 (in the order ABC). ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (d) | Column 1: $0 + 0 + 0$ gives sum 0, carry 0. ✓ <br> Column 3: $1 + 1 + 0$ gives sum 0, carry 1. ✓ <br> Answer: $\texttt{0,\ 0,\ 0,\ 1}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 0,\ 0,\ 1}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | Page: $2281 \operatorname{DIV} 512 = 4$. ✓ <br> Offset: $2281 \operatorname{MOD} 512 = 233$. ✓ <br> Page 4 is in frame 1. ✓ <br> Answer: $745$ ✓ | 4 | M1 M1 M1 A1 | Final answer $745$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (b) | The tokens are `while`, `x`, `<`, `tax`, `+`, `80`, `:`. ✓ <br> Answer: $7$ ✓ | 2 | M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (c) | They hold $20 \times 16 = 320$ KB. ✓ <br> Answer: $14$ ✓ | 2 | M1 A1 | Final answer $14$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (d) | The order is C, D, B, A. ✓ <br> They finish at 2, 5, 15, 27. ✓ <br> Answer: $12.25$ ✓ | 3 | M1 M1 A1 | Final answer $12.25$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 10 (e) | The tokens are `while`, `price`, `<`, `tax`, `+`, `36`, `:`. ✓ <br> Answer: $7$ ✓ | 2 | M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 11
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 11 (a) | MAX and MIN pick out one of the ages. ✓ <br> Answer: $17$ ✓ | 2 | M1 A1 | Final answer $17$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 11 (b) | The WHERE clause keeps: Kofi, Finn. ✓ <br> Sort by Age in descending order. ✓ <br> Answer: $\texttt{Kofi,\ Finn}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{Kofi,\ Finn}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 11 (c) | After `DELETE`, the stock values are 4. ✓ <br> After `UPDATE`, the stock values are 7. ✓ <br> Answer: $7$ ✓ | 3 | M1 M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 11 (d) | The stored level is 22. ✓ <br> The correct level is 28 - 6 - 9 = 13. ✓ <br> Answer: $9$ ✓ | 3 | M1 M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 11 (e) | Keep the orders with Total more than 25: 20, 22, 23, 24, 25. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 12
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 12 (a) | Identify the inputs and outputs and write a truth table ✓ <br> Write an AND term for each row with output 1 and join them with OR ✓ <br> Simplify using Boolean laws such as De Morgan and absorption ✓ <br> or use a Karnaugh map, grouping 1s in the largest blocks that are powers of 2 ✓ <br> Fewer gates means lower cost, less power and heat, and a shorter delay ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
