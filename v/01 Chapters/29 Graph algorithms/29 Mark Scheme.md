---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 29
page: "markscheme"
paper: "CH29"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 29"]]})
```

> [!tabs]
> [[29 Source Notes|Source]] [[29 Simple Notes|Simple]] [[29 Derivations|Proofs]] [[29 Flashcards|Flashcards]] [[29 Practice Questions|Questions]] [[29 Exam Paper|Paper]] **Mark scheme** [[29 Definitions|Defs]] [[29 Equations|Eqns]] [[28 Exam Paper|◀ 28]] [[30 Exam Paper|30 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/29 Graph algorithms/29 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH29", "where": "ms", "marks": 61})
```

> [!ms] CH29 Mark Scheme · Chapter 29: Graph algorithms
> Maximum mark **61**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The route through 4 costs 11 + 13 = 24. ✓ <br> Answer: $12$ ✓ | 2 | M1 A1 | Final answer $12$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Start with 0 at S and infinity elsewhere, and relax the edges in the given order in each round. ✓ <br> After round 1: S 0, A 1, B 10, C 1, D 4. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{1,\ 10,\ 1,\ 4}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{1,\ 10,\ 1,\ 4}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | The search visits B, A, C, D, F, E, backtracking when all neighbours have been visited. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{B,\ A,\ C,\ D,\ F,\ E}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{B,\ A,\ C,\ D,\ F,\ E}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | Distance 1: B, E. ✓ <br> Distance 3: F. ✓ <br> Answer: $\texttt{C,\ B,\ E,\ A,\ D,\ F}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{C,\ B,\ E,\ A,\ D,\ F}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Remove C. Now available: D. ✓ <br> Remove B. Now available: A. ✓ <br> Remove E. Now available: none. ✓ <br> Answer: $\texttt{C,\ D,\ B,\ A,\ E}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{C,\ D,\ B,\ A,\ E}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Two vertices are in the same component if each can reach the other. ✓ <br> The components are {A, B, C, E}, {D}. ✓ <br> Answer: $2$ ✓ | 3 | M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | The search visits F, A, B, D, C, G, E, backtracking when all neighbours have been visited. ✓ <br> A vertex finishes after all the vertices visited from it. ✓ <br> Answer: $\texttt{D,\ B,\ G,\ C,\ E,\ A,\ F}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{D,\ B,\ G,\ C,\ E,\ A,\ F}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Start with 0 at S and infinity elsewhere, and relax the edges in the given order in each round. ✓ <br> After round 1: S 0, A 2, B 4, C infinity, D 1. ✓ <br> After round 2: S 0, A 2, B 4, C 6, D 1. ✓ <br> Answer: $\texttt{2,\ 4,\ 6,\ 1}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{2,\ 4,\ 6,\ 1}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The search visits C, B, A, D, E, F, G, H, backtracking when all neighbours have been visited. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{C,\ B,\ A,\ D,\ E,\ F,\ G,\ H}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{C,\ B,\ A,\ D,\ E,\ F,\ G,\ H}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Remove A. Now available: C. ✓ <br> Remove B. Now available: E. ✓ <br> Remove D. Now available: none. ✓ <br> Answer: $\texttt{A,\ C,\ B,\ E,\ D}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{A,\ C,\ B,\ E,\ D}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Distance 1: B, C. ✓ <br> Distance 3: D. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | The route through 4 costs 1 + 5 = 6. ✓ <br> Answer: $6$ ✓ | 2 | M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Start with 0 at S and infinity elsewhere, and relax the edges in the given order in each round. ✓ <br> After round 1: S 0, A 6, B 5, C 2, D 3. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{6,\ 5,\ 2,\ 3}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{6,\ 5,\ 2,\ 3}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | The search visits A, B, C, D, F, E, backtracking when all neighbours have been visited. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{A,\ B,\ C,\ D,\ F,\ E}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{A,\ B,\ C,\ D,\ F,\ E}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | The search visits D, B, A, F, G, C, E, backtracking when all neighbours have been visited. ✓ <br> A vertex finishes after all the vertices visited from it. ✓ <br> Answer: $\texttt{G,\ F,\ A,\ C,\ E,\ B,\ D}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{G,\ F,\ A,\ C,\ E,\ B,\ D}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Add AD (7). ✓ <br> Add DG (16). ✓ <br> Add BF (20). ✓ <br> Answer: $69$ ✓ | 4 | M1 M1 M1 A1 | Final answer $69$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Remove B. Now available: D. ✓ <br> Remove C. Now available: A. ✓ <br> Remove E. Now available: none. ✓ <br> Answer: $\texttt{B,\ D,\ C,\ A,\ E}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{B,\ D,\ C,\ A,\ E}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Dijkstra is fast at O((V + E) log V) with a heap ✓ <br> It may be wrong when weights are negative because it treats vertices as final too early ✓ <br> Bellman-Ford allows negative weights but takes O(VE) time ✓ <br> It also detects a negative cycle, in which case no cheapest route exists ✓ <br> If routes between all pairs are needed and the graph is small, Floyd-Warshall is simple and takes O(V^3) time ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
