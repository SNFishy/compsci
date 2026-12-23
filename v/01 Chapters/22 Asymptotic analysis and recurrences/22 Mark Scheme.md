---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 22
page: "markscheme"
paper: "CH22"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 22"]]})
```

> [!tabs]
> [[22 Source Notes|Source]] [[22 Simple Notes|Simple]] [[22 Derivations|Proofs]] [[22 Flashcards|Flashcards]] [[22 Practice Questions|Questions]] [[22 Exam Paper|Paper]] **Mark scheme** [[22 Definitions|Defs]] [[22 Equations|Eqns]] [[21 Exam Paper|◀ 21]] [[23 Exam Paper|23 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/22 Asymptotic analysis and recurrences/22 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH22", "where": "ms", "marks": 59})
```

> [!ms] CH22 Mark Scheme · Chapter 22: Asymptotic analysis and recurrences
> Maximum mark **59**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | 43 ÷ 5 = 8.6, so round up if needed. ✓ <br> Answer: $9$ ✓ | 2 | M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | The inner loop runs 1, 2, ..., 31 times. ✓ <br> The sum is 31 × 32 ÷ 2. ✓ <br> Answer: $496$ ✓ | 3 | M1 M1 A1 | Final answer $496$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | Level 4 has $2^4 = 16$ nodes. ✓ <br> Each has size 4096 ÷ 256 = 16 and does $16^2 = 256$ work. ✓ <br> Answer: $4{,}096$ ✓ | 3 | M1 M1 A1 | Final answer $4{,}096$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | T(4) = 4 × 4 + 4 = 20. ✓ <br> T(16) = 4 × 20 + 16 = 96. ✓ <br> Answer: $448$ ✓ | 3 | M1 M1 A1 | Final answer $448$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | 68 ÷ 5 = 13.6, so round up if needed. ✓ <br> Answer: $14$ ✓ | 2 | M1 A1 | Final answer $14$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | T(4) = 3 × 13 + 16 = 55. ✓ <br> T(16) = 3 × 229 + 256 = 943. ✓ <br> Answer: $3{,}853$ ✓ | 3 | M1 M1 A1 | Final answer $3{,}853$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | Answer: $2.579$ ✓ | 1 | B1 | Final answer $2.579$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | Answer: $25$ ✓ | 1 | B1 | Final answer $25$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (e) | The inner loop runs 1, 2, ..., 12 times. ✓ <br> The sum is 12 × 13 ÷ 2. ✓ <br> Answer: $78$ ✓ | 3 | M1 M1 A1 | Final answer $78$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Answer: $2.854$ ✓ | 1 | B1 | Final answer $2.854$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The inner loop runs 1, 2, ..., 16 times. ✓ <br> The sum is 16 × 17 ÷ 2. ✓ <br> Answer: $136$ ✓ | 3 | M1 M1 A1 | Final answer $136$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | 56 ÷ 3 = 18.67, so round up if needed. ✓ <br> Answer: $19$ ✓ | 2 | M1 A1 | Final answer $19$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | Answer: $8$ ✓ | 1 | B1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (e) | T(3) = 3 × 5 + 3 = 18. ✓ <br> T(9) = 3 × 18 + 9 = 63. ✓ <br> Answer: $216$ ✓ | 3 | M1 M1 A1 | Final answer $216$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | 80 ÷ 1 = 80, so round up if needed. ✓ <br> Answer: $80$ ✓ | 2 | M1 A1 | Final answer $80$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | i takes the values 1, 2, 4, 8, 16, 32, 64, 128, 256, 512. ✓ <br> Add them: this is one less than the next power of 2. ✓ <br> Answer: $1{,}023$ ✓ | 3 | M1 M1 A1 | Final answer $1{,}023$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Answer: $2.048$ ✓ | 1 | B1 | Final answer $2.048$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | T(4) = 2 × 3 + 1 = 7. ✓ <br> T(16) = 2 × 7 + 1 = 15. ✓ <br> Answer: $31$ ✓ | 3 | M1 M1 A1 | Final answer $31$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (e) | T(4) = 3 × 4 + 1 = 13. ✓ <br> T(16) = 3 × 40 + 1 = 121. ✓ <br> Answer: $364$ ✓ | 3 | M1 M1 A1 | Final answer $364$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Answer: $1.485$ ✓ | 1 | B1 | Final answer $1.485$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | 21 ÷ 5 = 4.2, so round up if needed. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Level 2 has $4^2 = 16$ nodes. ✓ <br> Each has size 64 ÷ 16 = 4 and does 4 work. ✓ <br> Answer: $64$ ✓ | 3 | M1 M1 A1 | Final answer $64$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | i takes the values 1, 2, 4, 8, 16, 32, 64, 128, 256, 512. ✓ <br> Add them: this is one less than the next power of 2. ✓ <br> Answer: $1{,}023$ ✓ | 3 | M1 M1 A1 | Final answer $1{,}023$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (e) | Answer: $1.725$ ✓ | 1 | B1 | Final answer $1.725$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | count the recursive calls, their sizes and the work outside them, and write a recurrence ✓ <br> solve it with the master theorem if the subproblems are equal in size ✓ <br> otherwise use a recursion tree and confirm the result by substitution ✓ <br> the result describes growth for large inputs ✓ <br> it hides constant factors and lower order terms, so another algorithm may be faster on small inputs ✓ <br> it ignores effects such as caching and memory use, so the program should also be measured ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
