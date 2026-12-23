---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 40
page: "markscheme"
paper: "CH40"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 40"]]})
```

> [!tabs]
> [[40 Source Notes|Source]] [[40 Simple Notes|Simple]] [[40 Derivations|Proofs]] [[40 Flashcards|Flashcards]] [[40 Practice Questions|Questions]] [[40 Exam Paper|Paper]] **Mark scheme** [[40 Definitions|Defs]] [[40 Equations|Eqns]] [[39 Exam Paper|◀ 39]] [[41 Exam Paper|41 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/40 P, NP and NP-completeness/40 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH40", "where": "ms", "marks": 57})
```

> [!ms] CH40 Mark Scheme · Chapter 40: P, NP and NP-completeness
> Maximum mark **57**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Clause 6 is true. ✓ <br> Answer: $4$ ✓ | 2 | M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Candidates: $2^{50}$ = 1125899906842624. ✓ <br> Answer: $112589990.7\text{ s}$ ✓ | 2 | M1 A1 | Final answer $112589990.7\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | Triangles: 3 × 4 = 12 edges. ✓ <br> Pairs of opposite literals in different clauses: 5. ✓ <br> Answer: $17$ ✓ | 3 | M1 M1 A1 | Final answer $17$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | Edges that add both ends: (4,6), (5,8), (1,7). ✓ <br> All the other edges are already covered when they are reached. ✓ <br> Answer: $\texttt{1,\ 4,\ 5,\ 6,\ 7,\ 8}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{1,\ 4,\ 5,\ 6,\ 7,\ 8}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Triangles: 3 × 4 = 12 edges. ✓ <br> Pairs of opposite literals in different clauses: 6. ✓ <br> Answer: $18$ ✓ | 3 | M1 M1 A1 | Final answer $18$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Go through the 8 rows of the truth table and keep those that make every clause true. ✓ <br> Satisfying rows ($x_1x_2x_3$): 000, 001, 100, 101, 110. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | The complement of an independent set is a vertex cover. ✓ <br> Answer: $7$ ✓ | 2 | M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | Clause 6 is true. ✓ <br> Answer: $4$ ✓ | 2 | M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Edges that add both ends: (2,7), (5,8), (4,6). ✓ <br> All the other edges are already covered when they are reached. ✓ <br> Answer: $\texttt{2,\ 4,\ 5,\ 6,\ 7,\ 8}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{2,\ 4,\ 5,\ 6,\ 7,\ 8}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The complement of an independent set is a vertex cover. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Clause 5 is true. ✓ <br> Answer: $4$ ✓ | 2 | M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | Go through the 8 rows of the truth table and keep those that make every clause true. ✓ <br> Satisfying rows ($x_1x_2x_3$): 001, 010, 011, 101. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Triangles: 3 × 4 = 12 edges. ✓ <br> Pairs of opposite literals in different clauses: 7. ✓ <br> Answer: $19$ ✓ | 3 | M1 M1 A1 | Final answer $19$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Clause 4 is false. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | A smallest cover is (2, 3, 6). ✓ <br> Checking every set of 2 vertices shows that none covers all the edges. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Go through the 8 rows of the truth table and keep those that make every clause true. ✓ <br> Satisfying rows ($x_1x_2x_3$): 010, 011. ✓ <br> Answer: $2$ ✓ | 3 | M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Go through the 8 rows of the truth table and keep those that make every clause true. ✓ <br> Satisfying rows ($x_1x_2x_3$): 001, 111. ✓ <br> Answer: $2$ ✓ | 3 | M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Edges that add both ends: (2,4), (3,5), (6,7). ✓ <br> All the other edges are already covered when they are reached. ✓ <br> Answer: $\texttt{2,\ 3,\ 4,\ 5,\ 6,\ 7}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{2,\ 3,\ 4,\ 5,\ 6,\ 7}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | The complement of a vertex cover is an independent set. ✓ <br> Answer: $7$ ✓ | 2 | M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Candidates: $2^{32}$ = 4294967296. ✓ <br> Answer: $42.95\text{ s}$ ✓ | 2 | M1 A1 | Final answer $42.95\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | this is the travelling salesman problem, whose decision version is NP-complete ✓ <br> no polynomial-time exact algorithm is known, and one would imply P = NP ✓ <br> checking every order is impossible, since the number of tours grows factorially ✓ <br> exact methods such as branch and bound may still solve this size, but with no guarantee on the time ✓ <br> road distances that obey the triangle inequality allow an approximation with a proven ratio ✓ <br> heuristics such as local search usually give tours close to the best in seconds, which is probably good enough ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
