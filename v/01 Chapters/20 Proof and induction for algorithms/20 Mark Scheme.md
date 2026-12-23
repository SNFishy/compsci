---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 20
page: "markscheme"
paper: "CH20"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 20"]]})
```

> [!tabs]
> [[20 Source Notes|Source]] [[20 Simple Notes|Simple]] [[20 Derivations|Proofs]] [[20 Flashcards|Flashcards]] [[20 Practice Questions|Questions]] [[20 Exam Paper|Paper]] **Mark scheme** [[20 Definitions|Defs]] [[20 Equations|Eqns]] [[19 Exam Paper|◀ 19]] [[21 Exam Paper|21 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/20 Proof and induction for algorithms/20 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH20", "where": "ms", "marks": 59})
```

> [!ms] CH20 Mark Scheme · Chapter 20: Proof and induction for algorithms
> Maximum mark **59**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | (9, 7): 9 mod 7 = 2. ✓ <br> (2, 1): 2 mod 1 = 0. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | The first values are 11, 13, 17, 23, 31, and so on, which are prime. ✓ <br> At n = 10 the value is 121 = 11 × 11. ✓ <br> Answer: $10$ ✓ | 3 | M1 M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | If 4 amounts in a row can be made, every later amount can be made by adding 4p stamps. ✓ <br> 17p cannot be made. ✓ <br> 18p to 21p can all be made, which is 4 amounts in a row. ✓ <br> Answer: $18$ ✓ | 4 | M1 M1 M1 A1 | Final answer $18$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | If 8 amounts in a row can be made, every later amount can be made by adding 8p stamps. ✓ <br> 69p cannot be made. ✓ <br> 70p to 77p can all be made, which is 8 amounts in a row. ✓ <br> Answer: $70$ ✓ | 4 | M1 M1 M1 A1 | Final answer $70$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | The invariant is that total + a × b never changes. ✓ <br> It starts as 0 + 36 × 23 and the loop ends with a = 0. ✓ <br> Answer: $828$ ✓ | 3 | M1 M1 A1 | Final answer $828$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | The sum is $n(n+1)/2$. ✓ <br> Answer: $6{,}441$ ✓ | 2 | M1 A1 | Final answer $6{,}441$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | 83 ÷ 6, rounded up, is 14. ✓ <br> Answer: $14$ ✓ | 2 | M1 A1 | Final answer $14$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | The invariant is 59 = q × 6 + rem. ✓ <br> The loop ends with rem less than 6, so q = 9 and rem = 5. ✓ <br> Answer: $905$ ✓ | 3 | M1 M1 A1 | Final answer $905$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | (7, 4): 7 mod 4 = 3. ✓ <br> (3, 1): 3 mod 1 = 0. ✓ <br> Answer: $1$ ✓ | 3 | M1 M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | f(2) = 3 × 12 + 6 = 42. ✓ <br> f(4) = 3 × 132 + 6 = 402. ✓ <br> Answer: $1{,}212$ ✓ | 3 | M1 M1 A1 | Final answer $1{,}212$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | That is 6 iterations. ✓ <br> Answer: $6$ ✓ | 2 | M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | 142 ÷ 6, rounded up, is 24. ✓ <br> Answer: $24$ ✓ | 2 | M1 A1 | Final answer $24$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | The sum is $2^{n+1} - 1$. ✓ <br> Answer: $255$ ✓ | 2 | M1 A1 | Final answer $255$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | f(2) = 3 × 15 + 3 = 48. ✓ <br> f(5) = 3 × 444 + 3 = 1335. ✓ <br> Answer: $4{,}008$ ✓ | 3 | M1 M1 A1 | Final answer $4{,}008$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | The first values are 7, which are prime. ✓ <br> At n = 1 the value is 9 = 3 × 3. ✓ <br> Answer: $1$ ✓ | 3 | M1 M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | 194 ÷ 4, rounded up, is 49. ✓ <br> Answer: $49$ ✓ | 2 | M1 A1 | Final answer $49$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | If 7 amounts in a row can be made, every later amount can be made by adding 7p stamps. ✓ <br> 59p cannot be made. ✓ <br> 60p to 66p can all be made, which is 7 amounts in a row. ✓ <br> Answer: $60$ ✓ | 4 | M1 M1 M1 A1 | Final answer $60$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | At n = 6: 36 and 42, so the claim holds. ✓ <br> At n = 7: 49 and 48, so it fails. ✓ <br> Answer: $7$ ✓ | 3 | M1 M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | The last term is 2n - 1 = 77, so n = 39. ✓ <br> Answer: $1{,}521$ ✓ | 2 | M1 A1 | Final answer $1{,}521$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | state the postcondition: the output is in order and is a permutation of the input ✓ <br> invariant for the outer loop: before the iteration with index i, the first i items are sorted and are the original first i items ✓ <br> initialisation: with i = 1 a single item is sorted ✓ <br> maintenance: the inner loop shifts larger items right and puts the new item in its place, so the first i + 1 items are sorted ✓ <br> termination: the outer loop runs a fixed number of times, and the inner index falls each time so it must stop ✓ <br> at the end i = n, so the invariant says that the whole list is sorted ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
