---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 31
page: "markscheme"
paper: "CH31"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 31"]]})
```

> [!tabs]
> [[31 Source Notes|Source]] [[31 Simple Notes|Simple]] [[31 Derivations|Proofs]] [[31 Flashcards|Flashcards]] [[31 Practice Questions|Questions]] [[31 Exam Paper|Paper]] **Mark scheme** [[31 Definitions|Defs]] [[31 Equations|Eqns]] [[30 Exam Paper|◀ 30]] [[32 Exam Paper|32 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/31 Dynamic programming/31 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH31", "where": "ms", "marks": 59})
```

> [!ms] CH31 Mark Scheme · Chapter 31: Dynamic programming
> Maximum mark **59**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Row A: 1, 1, 1, 1, 2, 2. ✓ <br> Row D: 1, 2, 2, 3, 3, 3. ✓ <br> Row A: 1, 2, 2, 3, 4, 4. ✓ <br> Answer: $4$ ✓ | 4 | M1 M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Request 1: p = 0, so B(1) = max(0, 5 + 0) = 5. ✓ <br> Request 3: p = 2, so B(3) = max(11, 4 + 11) = 15. ✓ <br> Request 4: p = 2, so B(4) = max(15, 1 + 11) = 15. ✓ <br> Answer: $15$ ✓ | 4 | M1 M1 M1 A1 | Final answer $15$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | W(n) = W(n-1) + W(n-2), with W(0) = 1 and W of a negative number equal to 0. ✓ <br> W(0) to W(6) are 1, 1, 2, 3, 5, 8, 13. ✓ <br> Answer: $13$ ✓ | 3 | M1 M1 A1 | Final answer $13$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | W(n) = W(n-2) + W(n-3) + W(n-4), with W(0) = 1 and W of a negative number equal to 0. ✓ <br> W(0) to W(7) are 1, 0, 1, 1, 2, 2, 4, 5. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Let B(i) be the best sum from the first i numbers. Then B(i) = max(B(i-1), B(i-2) + number i). ✓ <br> B(0) to B(6) are 0, 9, 15, 15, 29, 29, 49. ✓ <br> Answer: $49$ ✓ | 3 | M1 M1 A1 | Final answer $49$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | Row C: 0, 1, 2, 2, 2, 2, 2. ✓ <br> Row B: 0, 1, 2, 3, 3, 4, 4. ✓ <br> Row C: 0, 1, 2, 3, 4, 4, 5. ✓ <br> Answer: $5$ ✓ | 4 | M1 M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Request 1: p = 0, so B(1) = max(0, 8 + 0) = 8. ✓ <br> Request 3: p = 0, so B(3) = max(8, 3 + 0) = 8. ✓ <br> Request 5: p = 4, so B(5) = max(13, 1 + 13) = 14. ✓ <br> Answer: $14$ ✓ | 4 | M1 M1 M1 A1 | Final answer $14$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | W(n) = W(n-1) + W(n-2), with W(0) = 1 and W of a negative number equal to 0. ✓ <br> W(0) to W(7) are 1, 1, 2, 3, 5, 8, 13, 21. ✓ <br> Answer: $21$ ✓ | 3 | M1 M1 A1 | Final answer $21$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | After item 1, the best values for capacities 0 to 5 are 0, 0, 0, 0, 12, 12. ✓ <br> After item 2, the best values for capacities 0 to 5 are 0, 0, 18, 18, 18, 18. ✓ <br> After item 3, the best values for capacities 0 to 5 are 0, 0, 18, 18, 18, 18. ✓ <br> Answer: $18$ ✓ | 4 | M1 M1 M1 A1 | Final answer $18$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | W(n) = W(n-1) + W(n-3), with W(0) = 1 and W of a negative number equal to 0. ✓ <br> W(0) to W(6) are 1, 1, 1, 2, 3, 4, 6. ✓ <br> Answer: $6$ ✓ | 3 | M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | After item 1, the best values for capacities 0 to 7 are 0, 0, 0, 0, 0, 0, 13, 13. ✓ <br> After item 2, the best values for capacities 0 to 7 are 0, 0, 15, 15, 15, 15, 15, 15. ✓ <br> After item 3, the best values for capacities 0 to 7 are 0, 0, 15, 15, 22, 22, 22, 22. ✓ <br> Answer: $22$ ✓ | 4 | M1 M1 M1 A1 | Final answer $22$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Row A: 0, 0, 1, 2, 2. ✓ <br> Row D: 1, 1, 1, 2, 2. ✓ <br> Row A: 1, 1, 2, 2, 2. ✓ <br> Answer: $2$ ✓ | 4 | M1 M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Let B(i) be the best sum from the first i numbers. Then B(i) = max(B(i-1), B(i-2) + number i). ✓ <br> B(0) to B(6) are 0, 6, 14, 18, 23, 23, 26. ✓ <br> Answer: $26$ ✓ | 3 | M1 M1 A1 | Final answer $26$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Row D: 0, 0, 0, 1, 1, 1, 2. ✓ <br> Row D: 0, 1, 1, 2, 2, 2, 3. ✓ <br> Row A: 1, 1, 2, 2, 3, 3, 3. ✓ <br> Answer: $3$ ✓ | 4 | M1 M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | With coins up to 1, the numbers of ways for 0 to 18 are 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1. ✓ <br> With coins up to 3, the numbers of ways for 0 to 18 are 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5, 6, 6, 6, 7. ✓ <br> With coins up to 4, the numbers of ways for 0 to 18 are 1, 1, 1, 2, 3, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 15, 17, 18, 20. ✓ <br> Answer: $20$ ✓ | 4 | M1 M1 M1 A1 | Final answer $20$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Plain recursion is too slow when the same subproblems are repeated ✓ <br> Dynamic programming solves each subproblem once, so the time is the number of subproblems times the work for each ✓ <br> A greedy algorithm is faster but correct only if the greedy choice is always safe ✓ <br> For problems such as the 0/1 knapsack the choices must be compared, so dynamic programming is needed ✓ <br> Its cost is the memory for the table, and it helps little if there are too many different subproblems ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
