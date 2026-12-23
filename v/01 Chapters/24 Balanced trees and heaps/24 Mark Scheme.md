---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 24
page: "markscheme"
paper: "CH24"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 24"]]})
```

> [!tabs]
> [[24 Source Notes|Source]] [[24 Simple Notes|Simple]] [[24 Derivations|Proofs]] [[24 Flashcards|Flashcards]] [[24 Practice Questions|Questions]] [[24 Exam Paper|Paper]] **Mark scheme** [[24 Definitions|Defs]] [[24 Equations|Eqns]] [[23 Exam Paper|◀ 23]] [[25 Exam Paper|25 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/24 Balanced trees and heaps/24 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH24", "where": "ms", "marks": 58})
```

> [!ms] CH24 Mark Scheme · Chapter 24: Balanced trees and heaps
> Maximum mark **58**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | After index 3: 29, 47, 36, 12, 55, 7, 4, 13. ✓ <br> After index 2: 29, 47, 4, 12, 55, 7, 36, 13. ✓ <br> After index 1: 29, 12, 4, 13, 55, 7, 36, 47. ✓ <br> Answer: $\texttt{4,\ 12,\ 7,\ 13,\ 55,\ 29,\ 36,\ 47}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{4,\ 12,\ 7,\ 13,\ 55,\ 29,\ 36,\ 47}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | 6 is smaller than its parent 25 at index 1, so swap them. ✓ <br> It is now at the root. ✓ <br> Answer: $\texttt{6,\ 10,\ 41,\ 25,\ 47,\ 89,\ 53,\ 39}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{6,\ 10,\ 41,\ 25,\ 47,\ 89,\ 53,\ 39}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | N(3) = 4 + 2 + 1 = 7. ✓ <br> N(5) = 12 + 7 + 1 = 20. ✓ <br> Answer: $33$ ✓ | 3 | M1 M1 A1 | Final answer $33$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | The values are 1, 2, 4, 7, 12, 20, 33, 54. ✓ <br> N(6) = 33 is at most 34, but N(7) = 54 is more than 34. ✓ <br> Answer: $6$ ✓ | 3 | M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | The left subtree holds the smaller keys and has height 3. ✓ <br> The right subtree has height 0. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | 20 is smaller than its parent 49 at index 4, so swap them. ✓ <br> Now it is not smaller than its parent. ✓ <br> Answer: $\texttt{6,\ 18,\ 11,\ 24,\ 20,\ 30,\ 29,\ 89,\ 73,\ 49}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{6,\ 18,\ 11,\ 24,\ 20,\ 30,\ 29,\ 89,\ 73,\ 49}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | With the root at index 0, the left child is found from the index i by a fixed rule. ✓ <br> Answer: $429$ ✓ | 2 | M1 A1 | Final answer $429$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | The left subtree holds the smaller keys and has height -1. ✓ <br> The right subtree has height 3. ✓ <br> Answer: $-4$ ✓ | 3 | M1 M1 A1 | Final answer $-4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Use the rules for minimum degree t. ✓ <br> Answer: $72$ ✓ | 2 | M1 A1 | Final answer $72$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | 10 is smaller than its parent 73 at index 3, so swap them. ✓ <br> Now it is not smaller than its parent. ✓ <br> Answer: $\texttt{7,\ 10,\ 38,\ 66,\ 89,\ 61,\ 75,\ 78,\ 73}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{7,\ 10,\ 38,\ 66,\ 89,\ 61,\ 75,\ 78,\ 73}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | With the root at index 1, the right child is found from the index i by a fixed rule. ✓ <br> Answer: $91$ ✓ | 2 | M1 A1 | Final answer $91$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | N(3) = 4 + 2 + 1 = 7. ✓ <br> N(6) = 20 + 12 + 1 = 33. ✓ <br> Answer: $54$ ✓ | 3 | M1 M1 A1 | Final answer $54$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | 12 is smaller than its parent 48 at index 2, so swap them. ✓ <br> It is now at the root. ✓ <br> Answer: $\texttt{12,\ 29,\ 24,\ 80,\ 86,\ 59,\ 48}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{12,\ 29,\ 24,\ 80,\ 86,\ 59,\ 48}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Use the rules for minimum degree t. ✓ <br> Answer: $263$ ✓ | 2 | M1 A1 | Final answer $263$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Swap 87 with its smaller child 36. ✓ <br> Swap 87 with its smaller child 47. ✓ <br> Answer: $\texttt{36,\ 47,\ 43,\ 53,\ 87}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{36,\ 47,\ 43,\ 53,\ 87}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Inserting 21 makes node 9 unbalanced (RL case): rotate right at 34, then left at 9. ✓ <br> The final tree has root 61. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{61,\ 21,\ 79,\ 9,\ 34}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{61,\ 21,\ 79,\ 9,\ 34}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Use the rules for minimum degree t. ✓ <br> Answer: $829$ ✓ | 2 | M1 A1 | Final answer $829$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | With the root at index 0, the left child is found from the index i by a fixed rule. ✓ <br> Answer: $523$ ✓ | 2 | M1 A1 | Final answer $523$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | 20 is smaller than its parent 58 at index 3, so swap them. ✓ <br> Now it is not smaller than its parent. ✓ <br> Answer: $\texttt{12,\ 20,\ 13,\ 24,\ 39,\ 51,\ 16,\ 74,\ 58}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{12,\ 20,\ 13,\ 24,\ 39,\ 51,\ 16,\ 74,\ 58}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | A hash table gives O(1) expected lookup by exact key but keeps no order ✓ <br> A red-black tree gives O(log n) worst-case search, insert and delete, and keeps keys sorted ✓ <br> Sorted order allows range queries, minimum and successor, which a hash table cannot do efficiently ✓ <br> A B-tree is best when the records are on disk, because its high branching factor means few block reads ✓ <br> A binary heap is best when only the smallest item is repeatedly removed, because it is simple, compact and O(log n), but it cannot search ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
