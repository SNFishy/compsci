---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 16
page: "markscheme"
paper: "CH16"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 16"]]})
```

> [!tabs]
> [[16 Source Notes|Source]] [[16 Simple Notes|Simple]] [[16 Derivations|Proofs]] [[16 Flashcards|Flashcards]] [[16 Practice Questions|Questions]] [[16 Exam Paper|Paper]] **Mark scheme** [[16 Definitions|Defs]] [[16 Equations|Eqns]] [[15 Exam Paper|◀ 15]] [[17 Exam Paper|17 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/16 Databases and SQL/16 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH16", "where": "ms", "marks": 61})
```

> [!ms] CH16 Mark Scheme · Chapter 16: Databases and SQL
> Maximum mark **61**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Each of the 53 rows of Song matches exactly one row of Artist. ✓ <br> Answer: $53$ ✓ | 2 | M1 A1 | Final answer $53$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Keep the orders with Total more than 29: 22, 24, 25. ✓ <br> Answer: $3$ ✓ | 2 | M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | After `DELETE`, the stock values are 19, 21, 15. ✓ <br> After `UPDATE`, the stock values are 23, 25, 19. ✓ <br> Answer: $67$ ✓ | 3 | M1 M1 A1 | Final answer $67$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | The WHERE clause keeps: Dev, Finn, Beth. ✓ <br> Sort by Name in ascending order. ✓ <br> Answer: $\texttt{Beth,\ Dev,\ Finn}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{Beth,\ Dev,\ Finn}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | After `DELETE`, the stock values are 7. ✓ <br> After `UPDATE`, the stock values are 10. ✓ <br> Answer: $10$ ✓ | 3 | M1 M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | The stored level is 49. ✓ <br> The correct level is 58 - 9 - 3 = 46. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | Each of the 9 rows of Van matches exactly one row of Driver. ✓ <br> Answer: $9$ ✓ | 2 | M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | The WHERE clause keeps: Hugo, Gita. ✓ <br> Sort by Name in ascending order. ✓ <br> Answer: $\texttt{Gita,\ Hugo}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{Gita,\ Hugo}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | The WHERE clause keeps: Hugo, Gita, Amir. ✓ <br> Sort by Age in ascending order. ✓ <br> Answer: $\texttt{Gita,\ Amir,\ Hugo}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{Gita,\ Amir,\ Hugo}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Amir has CustID 1. ✓ <br> Totals of orders with CustID 1: 31. ✓ <br> Answer: $31$ ✓ | 3 | M1 M1 A1 | Final answer $31$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Jude writes 61 - 9 = 52, which overwrites the other change. ✓ <br> Answer: $52$ ✓ | 2 | M1 A1 | Final answer $52$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | After `DELETE`, the stock values are 12, 9, 10. ✓ <br> After `UPDATE`, the stock values are 21, 18, 19. ✓ <br> Answer: $58$ ✓ | 3 | M1 M1 A1 | Final answer $58$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | MAX and MIN pick out one of the ages. ✓ <br> Answer: $38$ ✓ | 2 | M1 A1 | Final answer $38$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | There is no join condition, so every row is paired with every row of the other table. ✓ <br> Answer: $3{,}354$ ✓ | 2 | M1 A1 | Final answer $3{,}354$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | The WHERE clause keeps: Gita, Amir. ✓ <br> Sort by Age in descending order. ✓ <br> Answer: $\texttt{Gita,\ Amir}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{Gita,\ Amir}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Keep the orders with Total more than 35: 20, 22, 24, 25. ✓ <br> Answer: $4$ ✓ | 2 | M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (e) | The WHERE clause keeps: Kofi, Lena. ✓ <br> Sort by Age in ascending order. ✓ <br> Answer: $\texttt{Kofi,\ Lena}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{Kofi,\ Lena}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | MAX and MIN pick out one of the ages. ✓ <br> Answer: $24$ ✓ | 2 | M1 A1 | Final answer $24$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | After `UPDATE`, the stock values are 20, 23, 14, 30, 39. ✓ <br> After `DELETE`, the stock values are 20, 14. ✓ <br> Answer: $34$ ✓ | 3 | M1 M1 A1 | Final answer $34$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | The stored level is 22. ✓ <br> The correct level is 30 - 3 - 8 = 19. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Lena has CustID 2. ✓ <br> Totals of orders with CustID 2: 25, 44, 35, 10. ✓ <br> Answer: $114$ ✓ | 3 | M1 M1 A1 | Final answer $114$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | two customers could read the same seat as free at the same time ✓ <br> both could book it, so that one update overwrites the other ✓ <br> record locking stops a second user changing the seat until the first has finished ✓ <br> locking can cause deadlock if two transactions wait for each other ✓ <br> each booking and payment should be a transaction that fully completes or is rolled back ✓ <br> methods such as serialisation or timestamp ordering give the same result as running the transactions one at a time ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
