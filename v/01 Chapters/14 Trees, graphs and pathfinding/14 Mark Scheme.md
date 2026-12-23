---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 14
page: "markscheme"
paper: "CH14"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 14"]]})
```

> [!tabs]
> [[14 Source Notes|Source]] [[14 Simple Notes|Simple]] [[14 Derivations|Proofs]] [[14 Flashcards|Flashcards]] [[14 Practice Questions|Questions]] [[14 Exam Paper|Paper]] **Mark scheme** [[14 Definitions|Defs]] [[14 Equations|Eqns]] [[13 Exam Paper|◀ 13]] [[15 Exam Paper|15 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/14 Trees, graphs and pathfinding/14 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH14", "where": "ms", "marks": 59})
```

> [!ms] CH14 Mark Scheme · Chapter 14: Trees, graphs and pathfinding
> Maximum mark **59**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The root is 45. ✓ <br> 45 has left child 42 and right child 46; 46 has right child 86; 86 has left child 77; 77 has left child 72; 72 has left child 57; 42 has left child 35. ✓ <br> Pre-order visits node, left, right. ✓ <br> Answer: $\texttt{45,\ 42,\ 35,\ 46,\ 86,\ 77,\ 72,\ 57}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{45,\ 42,\ 35,\ 46,\ 86,\ 77,\ 72,\ 57}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Take F from the queue: nothing new. ✓ <br> Take A from the queue: nothing new. ✓ <br> Answer: $\texttt{E,\ D,\ F,\ B,\ C,\ A}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{E,\ D,\ F,\ B,\ C,\ A}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | Left subtree: N, K, A. ✓ <br> Right subtree: B, F. ✓ <br> Answer: $\texttt{N,\ K,\ A,\ B,\ F,\ M}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{N,\ K,\ A,\ B,\ F,\ M}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | 34 is more than 26: go right. ✓ <br> 34 is less than 45: go left. ✓ <br> Answer: $\texttt{26,\ 84,\ 45,\ 34}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{26,\ 84,\ 45,\ 34}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Visit B. ✓ <br> Visit D. ✓ <br> Answer: $\texttt{F,\ A,\ B,\ C,\ E,\ D}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{F,\ A,\ B,\ C,\ E,\ D}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | Visit B (2): C = 14, D = 3. ✓ <br> Visit C (4): no change. ✓ <br> Visit E (6): no change. ✓ <br> Answer: $4$ ✓ | 4 | M1 M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Left subtree: H, M, F. ✓ <br> Right subtree: P. ✓ <br> Answer: $\texttt{A,\ H,\ M,\ F,\ P}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{A,\ H,\ M,\ F,\ P}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Visit B (9): no change. ✓ <br> Visit D (14): no change. ✓ <br> Answer: $\texttt{A,\ E,\ B,\ C,\ D}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{A,\ E,\ B,\ C,\ D}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Take C from the queue: nothing new. ✓ <br> Take F from the queue: nothing new. ✓ <br> Answer: $\texttt{A,\ B,\ C,\ D,\ E,\ F}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{A,\ B,\ C,\ D,\ E,\ F}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | f(R) = 9, f(P) = 12, f(S) = 14, f(Q) = 6. ✓ <br> Answer: Q ✓ | 2 | M1 A1 | Final answer $\text{Q}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | The matrix has 8 × 8 = 64 entries. ✓ <br> Each edge gives two 1s, so there are 18 ones. ✓ <br> Answer: $46$ ✓ | 3 | M1 M1 A1 | Final answer $46$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | f(W) = 21, f(Q) = 17, f(P) = 20, f(V) = 27. ✓ <br> Answer: Q ✓ | 2 | M1 A1 | Final answer $\text{Q}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | 47 is less than 81: go left. ✓ <br> 47 is more than 44: go right. ✓ <br> Answer: $\texttt{81,\ 53,\ 44,\ 47}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{81,\ 53,\ 44,\ 47}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Visit A. ✓ <br> Visit E. ✓ <br> Answer: $\texttt{D,\ B,\ A,\ C,\ F,\ E}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{D,\ B,\ A,\ C,\ F,\ E}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Visit A. ✓ <br> Visit F. ✓ <br> Answer: $\texttt{C,\ B,\ A,\ D,\ E,\ F}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{C,\ B,\ A,\ D,\ E,\ F}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Visit B (9): C = 16. ✓ <br> Visit C (11): no change. ✓ <br> Visit E (19): no change. ✓ <br> Answer: $19$ ✓ | 4 | M1 M1 M1 A1 | Final answer $19$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | f(U) = 17, f(V) = 14, f(Q) = 10, f(S) = 9. ✓ <br> Answer: S ✓ | 2 | M1 A1 | Final answer $\text{S}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | f(U) = 11, f(W) = 19, f(R) = 21, f(T) = 15. ✓ <br> Answer: U ✓ | 2 | M1 A1 | Final answer $\text{U}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | the map can be modelled as a weighted graph with squares as vertices ✓ <br> Dijkstra's algorithm finds the shortest path but explores vertices in every direction ✓ <br> A* adds a heuristic, such as the straight-line distance to the goal ✓ <br> A* usually explores fewer vertices, so it is faster, which matters in real time ✓ <br> the heuristic must not overestimate if the shortest path is needed ✓ <br> A* is more suitable for one goal, while Dijkstra would suit finding distances to many places at once ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
