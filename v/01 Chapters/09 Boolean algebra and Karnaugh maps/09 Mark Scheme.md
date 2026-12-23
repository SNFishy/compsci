---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 9
page: "markscheme"
paper: "CH09"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 9"]]})
```

> [!tabs]
> [[09 Source Notes|Source]] [[09 Simple Notes|Simple]] [[09 Derivations|Proofs]] [[09 Flashcards|Flashcards]] [[09 Practice Questions|Questions]] [[09 Exam Paper|Paper]] **Mark scheme** [[09 Definitions|Defs]] [[09 Equations|Eqns]] [[08 Exam Paper|◀ 8]] [[10 Exam Paper|10 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/09 Boolean algebra and Karnaugh maps/09 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH09", "where": "ms", "marks": 59})
```

> [!ms] CH09 Mark Scheme · Chapter 9: Boolean algebra and Karnaugh maps
> Maximum mark **59**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | In the order ABC = 000 to 111, F is 11000011. ✓ <br> In the same order, G is 01010111. ✓ <br> They differ for 000, 011, 101. ✓ <br> Answer: $3$ ✓ | 4 | M1 M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Fill in the truth table for F. ✓ <br> F is 1 for ABC = 000, 010, 100, 101, 110. ✓ <br> Answer: $\texttt{0,\ 2,\ 4,\ 5,\ 6}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 2,\ 4,\ 5,\ 6}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | The first term covers 2 cells and the second covers 4. ✓ <br> They share 0 cells. ✓ <br> Answer: $6$ ✓ | 3 | M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | In the order ABC = 000 to 111, F is 01011101. ✓ <br> In the same order, G is 00001101. ✓ <br> They differ for 001, 011. ✓ <br> Answer: $2$ ✓ | 4 | M1 M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | The number of variables removed is $5 - 2 = 3$. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | Fill in the truth table for F. ✓ <br> F is 1 for ABC = 001, 101, 111. ✓ <br> Answer: $\texttt{1,\ 5,\ 7}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{1,\ 5,\ 7}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | $8 = 2^3$, so 3 variables are removed. ✓ <br> Answer: $1$ ✓ | 2 | M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | In the order ABC = 000 to 111, F is 10111011. ✓ <br> In the same order, G is 00100010. ✓ <br> They differ for 000, 011, 100, 111. ✓ <br> Answer: $4$ ✓ | 4 | M1 M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The number of variables removed is $5 - 4 = 1$. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Split any bar with De Morgan first if that makes it easier. ✓ <br> F is 1 for ABC = 001, 010, 011, 100, 101, 111. ✓ <br> Answer: $\texttt{01111101}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{01111101}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | The first term covers 2 cells and the second covers 2. ✓ <br> They share 0 cells. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | BC = 01: F = 1. ✓ <br> BC = 10: F = 0. ✓ <br> Answer: $\texttt{0110}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0110}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | The number of variables removed is $4 - 4 = 0$. ✓ <br> Answer: $1$ ✓ | 2 | M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | The first term covers 4 cells and the second covers 2. ✓ <br> They share 0 cells. ✓ <br> Answer: $6$ ✓ | 3 | M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Split any bar with De Morgan first if that makes it easier. ✓ <br> F is 1 for ABC = 000, 001, 101, 110. ✓ <br> Answer: $\texttt{11000110}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{11000110}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Split any bar with De Morgan first if that makes it easier. ✓ <br> F is 1 for ABC = 101, 110, 111. ✓ <br> Answer: $\texttt{00000111}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{00000111}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | The first term covers 2 cells and the second covers 2. ✓ <br> They share 0 cells. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | In the order ABC = 000 to 111, F is 11001111. ✓ <br> In the same order, G is 11001101. ✓ <br> They differ for 110. ✓ <br> Answer: $1$ ✓ | 4 | M1 M1 M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Identify the inputs and outputs and write a truth table ✓ <br> Write an AND term for each row with output 1 and join them with OR ✓ <br> Simplify using Boolean laws such as De Morgan and absorption ✓ <br> or use a Karnaugh map, grouping 1s in the largest blocks that are powers of 2 ✓ <br> Fewer gates means lower cost, less power and heat, and a shorter delay ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
