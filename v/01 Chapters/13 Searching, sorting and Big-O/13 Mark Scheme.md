---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 13
page: "markscheme"
paper: "CH13"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 13"]]})
```

> [!tabs]
> [[13 Source Notes|Source]] [[13 Simple Notes|Simple]] [[13 Derivations|Proofs]] [[13 Flashcards|Flashcards]] [[13 Practice Questions|Questions]] [[13 Exam Paper|Paper]] **Mark scheme** [[13 Definitions|Defs]] [[13 Equations|Eqns]] [[12 Exam Paper|◀ 12]] [[14 Exam Paper|14 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/13 Searching, sorting and Big-O/13 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH13", "where": "ms", "marks": 61})
```

> [!ms] CH13 Mark Scheme · Chapter 13: Searching, sorting and Big-O
> Maximum mark **61**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The time is multiplied by $k^2$ with $k = 4$, which is 16. ✓ <br> Answer: $480$ ✓ | 2 | M1 A1 | Final answer $480$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Compare 52 and 43: take 43. ✓ <br> Compare 76 and 62: take 62. ✓ <br> Answer: $6$ ✓ | 3 | M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | The outer loop runs 7 times. ✓ <br> Answer: $28$ ✓ | 2 | M1 A1 | Final answer $28$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | $2^{14} = 16384$ and $2^{15} = 32768$, so $\lfloor \log_2 31368 \rfloor = 14$. ✓ <br> Answer: $15$ ✓ | 2 | M1 A1 | Final answer $15$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (e) | lo = 8, hi = 14, mid = 11: compare with 72. ✓ <br> lo = 12, hi = 12, mid = 12: compare with 86. ✓ <br> Answer: $\texttt{46,\ 72,\ 87,\ 86}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{46,\ 72,\ 87,\ 86}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | $2^{14} = 16384$ and $2^{15} = 32768$, so $\lfloor \log_2 18616 \rfloor = 14$. ✓ <br> Answer: $15$ ✓ | 2 | M1 A1 | Final answer $15$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | After inserting 27: 27, 34, 52, 21, 68, 16, 11, 12. ✓ <br> After inserting 52: 27, 34, 52, 21, 68, 16, 11, 12. ✓ <br> Answer: $\texttt{27,\ 34,\ 52,\ 21,\ 68,\ 16,\ 11,\ 12}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{27,\ 34,\ 52,\ 21,\ 68,\ 16,\ 11,\ 12}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | Compare 31 and 36: take 31. ✓ <br> Compare 37 and 46: take 37. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | Each swap of neighbours fixes exactly one pair that is in the wrong order, so count those pairs. ✓ <br> Smaller items to the right of each item: 19 has 1, 1 has 0, 32 has 1, 30 has 0, 39 has 0. ✓ <br> Answer: $2$ ✓ | 3 | M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | The time is multiplied by $k^2$ with $k = 2$, which is 4. ✓ <br> Answer: $72$ ✓ | 2 | M1 A1 | Final answer $72$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Compare 28 and 54: take 28. ✓ <br> Compare 58 and 61: take 58. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | $2^{15} = 32768$ and $2^{16} = 65536$, so $\lfloor \log_2 58482 \rfloor = 15$. ✓ <br> Answer: $16$ ✓ | 2 | M1 A1 | Final answer $16$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | lo = 7, hi = 12, mid = 9: compare with 78. ✓ <br> lo = 8, hi = 8, mid = 8: compare with 76. ✓ <br> Answer: $\texttt{53,\ 78,\ 62,\ 76}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{53,\ 78,\ 62,\ 76}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | count goes up by 1 for each halving. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | $2^{9} = 512$ and $2^{10} = 1024$, so $\lfloor \log_2 913 \rfloor = 9$. ✓ <br> Answer: $10$ ✓ | 2 | M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | lo = 8, hi = 14, mid = 11: compare with 84. ✓ <br> lo = 12, hi = 12, mid = 12: compare with 86. ✓ <br> Answer: $\texttt{44,\ 84,\ 88,\ 86}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{44,\ 84,\ 88,\ 86}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | The time is multiplied by $k^2$ with $k = 3$, which is 9. ✓ <br> Answer: $27$ ✓ | 2 | M1 A1 | Final answer $27$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (e) | The time is multiplied by $k^2$ with $k = 5$, which is 25. ✓ <br> Answer: $525$ ✓ | 2 | M1 A1 | Final answer $525$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Each swap of neighbours fixes exactly one pair that is in the wrong order, so count those pairs. ✓ <br> Smaller items to the right of each item: 22 has 2, 24 has 2, 20 has 1, 38 has 1, 7 has 0. ✓ <br> Answer: $6$ ✓ | 3 | M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | lo = 0, hi = 4, mid = 2: compare with 18. ✓ <br> lo = 3, hi = 4, mid = 3: compare with 32. ✓ <br> Answer: $\texttt{53,\ 18,\ 32}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{53,\ 18,\ 32}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | After inserting 62: 4, 11, 62, 5, 52, 44. ✓ <br> After inserting 5: 4, 5, 11, 62, 52, 44. ✓ <br> Answer: $\texttt{4,\ 5,\ 11,\ 62,\ 52,\ 44}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{4,\ 5,\ 11,\ 62,\ 52,\ 44}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | The total is 10 × 9 ÷ 2. ✓ <br> Answer: $45$ ✓ | 2 | M1 A1 | Final answer $45$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | a linear search needs up to 2 million comparisons per search ✓ <br> a binary search needs at most 21 comparisons ✓ <br> the array must be sorted first, for example with a merge sort in $O(n \log n)$ time ✓ <br> the sorting cost is paid once and is shared over thousands of searches, so it is worth it ✓ <br> new records must be inserted in the right place, which means shifting items and costs $O(n)$ ✓ <br> if records change very often, another structure such as a hash table or a balanced tree may be better ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
