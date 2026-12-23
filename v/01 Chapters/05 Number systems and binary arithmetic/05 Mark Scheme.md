---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 5
page: "markscheme"
paper: "CH05"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 5"]]})
```

> [!tabs]
> [[05 Source Notes|Source]] [[05 Simple Notes|Simple]] [[05 Derivations|Proofs]] [[05 Flashcards|Flashcards]] [[05 Practice Questions|Questions]] [[05 Exam Paper|Paper]] **Mark scheme** [[05 Definitions|Defs]] [[05 Equations|Eqns]] [[04 Exam Paper|◀ 4]] [[06 Exam Paper|6 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/05 Number systems and binary arithmetic/05 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH05", "where": "ms", "marks": 57})
```

> [!ms] CH05 Mark Scheme · Chapter 5: Number systems and binary arithmetic
> Maximum mark **57**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Use the column values: $1 \times 256 + 2 \times 16 + 14 \times 1$. ✓ <br> Answer: $302$ ✓ | 2 | M1 A1 | Final answer $302$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Shifting right by 4 divides by $2^4 = 16$ and drops the remainder. ✓ <br> Answer: $3$ ✓ | 2 | M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | $-128 + 64 + 4 + 1$. ✓ <br> Answer: $-59$ ✓ | 2 | M1 A1 | Final answer $-59$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | Find the powers of 2 that add up to 124: $64 + 32 + 16 + 8 + 4$. ✓ <br> Answer: $\texttt{01111100}$ ✓ | 2 | M1 A1 | Final answer $\texttt{01111100}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (e) | Check in denary: $110 + 66 = 176$. ✓ <br> Answer: $\texttt{10110000}$ ✓ | 2 | M1 A1 | Final answer $\texttt{10110000}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Move the binary point until the number is between 0.5 and 1 in size (or exactly $-1$): $3.75 = 0.9375 \times 2^{2}$. ✓ <br> The mantissa 0.9375 in 8-bit two's complement is 0.1111000. ✓ <br> The exponent 2 is 0010. ✓ <br> Answer: $\texttt{01111000,\ 0010}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{01111000,\ 0010}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | The point moves 4 places, so divide by $2^4 = 16$. ✓ <br> Answer: $-6.6875$ ✓ | 2 | M1 A1 | Final answer $-6.6875$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | 48 in 8 bits is 00110000. ✓ <br> Flip every bit: 11001111. ✓ <br> Answer: $\texttt{11010000}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{11010000}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | OR gives 1 where at least one bit is 1, column by column. ✓ <br> Answer: $\texttt{11011101}$ ✓ | 2 | M1 A1 | Final answer $\texttt{11011101}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Divide by the true value: $0.02 \div 4.02$. ✓ <br> Answer: $0.4975$ ✓ | 2 | M1 A1 | Final answer $0.4975$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The exponent is 2. ✓ <br> The mantissa is -0.9375. ✓ <br> Answer: $-3.75$ ✓ | 3 | M1 M1 A1 | Final answer $-3.75$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | $33$ is 00100001. ✓ <br> $-67$ is 10111101. ✓ <br> Answer: $\texttt{11011110}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{11011110}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | $243 + 136 = 379$, which is more than 255, so overflow occurs. ✓ <br> Answer: $123$ ✓ | 2 | M1 A1 | Final answer $123$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | AND gives 1 only where both bits are 1, column by column. ✓ <br> Answer: $\texttt{01111100}$ ✓ | 2 | M1 A1 | Final answer $\texttt{01111100}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Find the powers of 2 that add up to 200: $128 + 64 + 8$. ✓ <br> Answer: $\texttt{11001000}$ ✓ | 2 | M1 A1 | Final answer $\texttt{11001000}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Divide by the true value: $0.05 \div 7.05$. ✓ <br> Answer: $0.7092$ ✓ | 2 | M1 A1 | Final answer $0.7092$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | The exponent is -3. ✓ <br> The mantissa is 0.6875. ✓ <br> Answer: $0.0859375$ ✓ | 3 | M1 M1 A1 | Final answer $0.0859375$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (e) | The point moves 3 places, so divide by $2^3 = 8$. ✓ <br> Answer: $-14.875$ ✓ | 2 | M1 A1 | Final answer $-14.875$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | The exponent is 1. ✓ <br> The mantissa is -0.5625. ✓ <br> Answer: $-1.125$ ✓ | 3 | M1 M1 A1 | Final answer $-1.125$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | $31$ is 00011111. ✓ <br> $-62$ is 11000010. ✓ <br> Answer: $\texttt{11100001}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{11100001}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | $183 + 209 = 392$, which is more than 255, so overflow occurs. ✓ <br> Answer: $136$ ✓ | 2 | M1 A1 | Final answer $136$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | OR gives 1 where at least one bit is 1, column by column. ✓ <br> Answer: $\texttt{11111110}$ ✓ | 2 | M1 A1 | Final answer $\texttt{11111110}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Floating point has a far greater range for the same number of bits, so it can hold both very large and very small values ✓ <br> Fixed point would overflow for large values or lose small ones to underflow ✓ <br> Floating point keeps a similar relative precision at all sizes, while fixed point has constant absolute precision ✓ <br> Floating point arithmetic is more complex and may be slower ✓ <br> Overall floating point is the better choice, with enough mantissa bits to limit rounding errors ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
