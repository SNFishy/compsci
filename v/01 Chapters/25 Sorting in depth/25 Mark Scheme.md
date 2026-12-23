---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 25
page: "markscheme"
paper: "CH25"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 25"]]})
```

> [!tabs]
> [[25 Source Notes|Source]] [[25 Simple Notes|Simple]] [[25 Derivations|Proofs]] [[25 Flashcards|Flashcards]] [[25 Practice Questions|Questions]] [[25 Exam Paper|Paper]] **Mark scheme** [[25 Definitions|Defs]] [[25 Equations|Eqns]] [[24 Exam Paper|◀ 24]] [[26 Exam Paper|26 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/25 Sorting in depth/25 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH25", "where": "ms", "marks": 61})
```

> [!ms] CH25 Mark Scheme · Chapter 25: Sorting in depth
> Maximum mark **61**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | There are 48 / 12 = 4 passes. ✓ <br> b = 2^12 = 4096. ✓ <br> Answer: $36{,}384$ ✓ | 3 | M1 M1 A1 | Final answer $36{,}384$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | After the swap: 14, 51, 25, 33, 38, 16, 55. The last item is now in its final place. ✓ <br> Sift 14 down among the first 6 items. ✓ <br> Answer: $\texttt{51,\ 38,\ 25,\ 33,\ 14,\ 16,\ 55}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{51,\ 38,\ 25,\ 33,\ 14,\ 16,\ 55}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | 19 is at most 24: the list is 19, 28, 14, 4, 54, 13, 24 and i = 1. ✓ <br> 4 is at most 24: the list is 19, 14, 4, 28, 54, 13, 24 and i = 3. ✓ <br> 13 is at most 24: the list is 19, 14, 4, 13, 54, 28, 24 and i = 4. ✓ <br> Answer: $\texttt{19,\ 14,\ 4,\ 13,\ 24,\ 28,\ 54}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{19,\ 14,\ 4,\ 13,\ 24,\ 28,\ 54}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Each pass is stable, so items with the same digit keep their order. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{100,\ 971,\ 601,\ 912,\ 213,\ 647,\ 147}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{100,\ 971,\ 601,\ 912,\ 213,\ 647,\ 147}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | After the swap: 22, 14, 44, 3, 12, 6, 58. The last item is now in its final place. ✓ <br> Sift 22 down among the first 6 items. ✓ <br> Answer: $\texttt{44,\ 14,\ 22,\ 3,\ 12,\ 6,\ 58}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{44,\ 14,\ 22,\ 3,\ 12,\ 6,\ 58}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | 39 is at most 48: the list is 39, 50, 53, 20, 46, 48 and i = 1. ✓ <br> 46 is at most 48: the list is 39, 20, 46, 50, 53, 48 and i = 3. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{39,\ 20,\ 46,\ 48,\ 53,\ 50}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{39,\ 20,\ 46,\ 48,\ 53,\ 50}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | A binary tree of height h has at most 2^h leaves, and one leaf is needed for each possibility. ✓ <br> 2^9 = 512 is too small and 2^10 = 1024 is enough. ✓ <br> Answer: $10$ ✓ | 3 | M1 M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The counts are 3, 2, 2, 1, 4. ✓ <br> Each start is the sum of the counts of all smaller keys. ✓ <br> Answer: $\texttt{0,\ 3,\ 5,\ 7,\ 8}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 3,\ 5,\ 7,\ 8}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | After the swap: 19, 11, 33, 2, 3, 26, 58. The last item is now in its final place. ✓ <br> Sift 19 down among the first 6 items. ✓ <br> Answer: $\texttt{33,\ 11,\ 26,\ 2,\ 3,\ 19,\ 58}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{33,\ 11,\ 26,\ 2,\ 3,\ 19,\ 58}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | A binary tree of height h has at most 2^h leaves, and one leaf is needed for each possibility. ✓ <br> 2^6 = 64 is too small and 2^7 = 128 is enough. ✓ <br> Answer: $7$ ✓ | 3 | M1 M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | After the swap: 24, 35, 26, 20, 30, 8, 59. The last item is now in its final place. ✓ <br> Sift 24 down among the first 6 items. ✓ <br> Answer: $\texttt{35,\ 30,\ 26,\ 20,\ 24,\ 8,\ 59}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{35,\ 30,\ 26,\ 20,\ 24,\ 8,\ 59}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | The pivot is always the largest item, so one side is empty and the other has k - 1 items. ✓ <br> The total is 253 + 252 + ... + 1. ✓ <br> Answer: $32{,}131$ ✓ | 3 | M1 M1 A1 | Final answer $32{,}131$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | A binary tree of height h has at most 2^h leaves, and one leaf is needed for each possibility. ✓ <br> 2^6 = 64 is too small and 2^7 = 128 is enough. ✓ <br> Answer: $7$ ✓ | 3 | M1 M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | The pivot is always the largest item, so one side is empty and the other has k - 1 items. ✓ <br> The total is 77 + 76 + ... + 1. ✓ <br> Answer: $3{,}003$ ✓ | 3 | M1 M1 A1 | Final answer $3{,}003$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | There are 48 / 12 = 4 passes. ✓ <br> b = 2^12 = 4096. ✓ <br> Answer: $36{,}384$ ✓ | 3 | M1 M1 A1 | Final answer $36{,}384$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | The pivot is always the largest item, so one side is empty and the other has k - 1 items. ✓ <br> The total is 254 + 253 + ... + 1. ✓ <br> Answer: $32{,}385$ ✓ | 3 | M1 M1 A1 | Final answer $32{,}385$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | The counts are 5, 0, 2, 1, 1, 4. ✓ <br> Each start is the sum of the counts of all smaller keys. ✓ <br> Answer: $\texttt{0,\ 5,\ 5,\ 7,\ 8,\ 9}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 5,\ 5,\ 7,\ 8,\ 9}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Compare 36 and 20: output 20. ✓ <br> Compare 48 and 44: output 44. ✓ <br> Answer: $8$ ✓ | 3 | M1 M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Quicksort works nearly in place and is fast on average because it uses the cache well ✓ <br> Quicksort needs random or careful pivots to avoid its quadratic worst case ✓ <br> Merge sort guarantees O(n log n) and is stable but needs O(n) extra memory ✓ <br> Radix sort takes d(n + b) steps, for example three passes in base 1000, so it is linear here ✓ <br> Radix sort needs extra memory and works only because the keys are fixed-length integers ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
