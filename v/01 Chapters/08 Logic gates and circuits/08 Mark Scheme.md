---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 8
page: "markscheme"
paper: "CH08"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 8"]]})
```

> [!tabs]
> [[08 Source Notes|Source]] [[08 Simple Notes|Simple]] [[08 Derivations|Proofs]] [[08 Flashcards|Flashcards]] [[08 Practice Questions|Questions]] [[08 Exam Paper|Paper]] **Mark scheme** [[08 Definitions|Defs]] [[08 Equations|Eqns]] [[07 Exam Paper|◀ 7]] [[09 Exam Paper|9 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/08 Logic gates and circuits/08 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH08", "where": "ms", "marks": 61})
```

> [!ms] CH08 Mark Scheme · Chapter 8: Logic gates and circuits
> Maximum mark **61**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Rising edges happen on reaching steps 2, 4, 7. ✓ <br> At each of those steps Q copies D, and at every other step it keeps its value. ✓ <br> Answer: $\texttt{0000001}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0000001}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Column 1: $1 + 0 + 1$ gives sum 0, carry 1. ✓ <br> Column 3: $0 + 0 + 0$ gives sum 0, carry 0. ✓ <br> Answer: $\texttt{0100,\ 0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0100,\ 0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | $11 \times 3 = 33$ for the OR gates. ✓ <br> Answer: $57$ ✓ | 2 | M1 A1 | Final answer $57$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | Work out each gate for each row, from the inside of the expression outwards. ✓ <br> Q is 1 in rows 011, 100, 101, 110. ✓ <br> Answer: $\texttt{00011110}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{00011110}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Rising edges happen on reaching steps 2, 4, 6. ✓ <br> At each of those steps Q copies D, and at every other step it keeps its value. ✓ <br> Answer: $\texttt{1000000}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{1000000}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Gate 2: 0 XOR 0 = 0. ✓ <br> Gate 4: 0 OR 1 = 1. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{0,\ 0,\ 0,\ 1}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{0,\ 0,\ 0,\ 1}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | Work out each gate for each row, from the inside of the expression outwards. ✓ <br> Q is 1 in rows 100, 111. ✓ <br> Answer: $\texttt{00001001}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{00001001}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Work out each gate for each row, from the inside of the expression outwards. ✓ <br> Q is 1 in rows 010, 110, 111. ✓ <br> Answer: $\texttt{00100011}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{00100011}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | With 3 inputs there are 8 rows. ✓ <br> Q is 1 for 010, 111 (in the order ABC). ✓ <br> Answer: $2$ ✓ | 3 | M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Gate 2: 1 NOR 0 = 0. ✓ <br> Gate 4: 0 AND 1 = 0. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{1,\ 0,\ 0,\ 0}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{1,\ 0,\ 0,\ 0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Gate 2: 0 NAND 1 = 1. ✓ <br> Gate 4: 1 NAND 0 = 1. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{0,\ 1,\ 1,\ 1}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{0,\ 1,\ 1,\ 1}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Work out each gate for each row, from the inside of the expression outwards. ✓ <br> Q is 1 in rows 010. ✓ <br> Answer: $\texttt{00100000}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{00100000}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | $8 \times 1 = 8$ for the NOT gates. ✓ <br> Answer: $48$ ✓ | 2 | M1 A1 | Final answer $48$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Rising edges happen on reaching steps 2, 4, 7. ✓ <br> At each of those steps Q copies D, and at every other step it keeps its value. ✓ <br> Answer: $\texttt{0111111}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0111111}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Rising edges happen on reaching steps 2, 4, 6. ✓ <br> At each of those steps Q copies D, and at every other step it keeps its value. ✓ <br> Answer: $\texttt{0001111}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0001111}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Gate 2: 0 XOR 1 = 1. ✓ <br> Gate 4: 0 AND 1 = 0. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{1,\ 1,\ 0,\ 0}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{1,\ 1,\ 0,\ 0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | $10 \times 4 = 40$ for the XOR gates. ✓ <br> Answer: $64$ ✓ | 2 | M1 A1 | Final answer $64$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Column 1: $1 + 0 + 0$ gives sum 1, carry 0. ✓ <br> Column 3: $1 + 1 + 1$ gives sum 1, carry 1. ✓ <br> Answer: $\texttt{1011,\ 1}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{1011,\ 1}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | A half adder uses XOR for the sum and AND for the carry of two bits ✓ <br> A full adder also takes a carry in, using two half adders and an OR gate ✓ <br> Eight full adders are joined so that each carry out feeds the next carry in ✓ <br> The answer is only right after the carry has passed through all the columns ✓ <br> The outputs go to the D inputs of eight flip-flops, which form a register ✓ <br> On the clock edge the result is stored and held until the next edge ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
