---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 39
page: "markscheme"
paper: "CH39"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 39"]]})
```

> [!tabs]
> [[39 Source Notes|Source]] [[39 Simple Notes|Simple]] [[39 Derivations|Proofs]] [[39 Flashcards|Flashcards]] [[39 Practice Questions|Questions]] [[39 Exam Paper|Paper]] **Mark scheme** [[39 Definitions|Defs]] [[39 Equations|Eqns]] [[38 Exam Paper|◀ 38]] [[40 Exam Paper|40 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/39 Network flow and matching/39 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH39", "where": "ms", "marks": 58})
```

> [!ms] CH39 Mark Scheme · Chapter 39: Network flow and matching
> Maximum mark **58**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The maximum flow is 6. ✓ <br> In the final residual graph, find every vertex that can be reached from s. ✓ <br> Answer: $\texttt{a,\ b,\ s}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{a,\ b,\ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | For forward edges the residual capacity is capacity minus flow. ✓ <br> Residuals along the path: 15, 4, 13. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | Path s, a, c, t: bottleneck 2. ✓ <br> Path s, a, d, t: bottleneck 3. ✓ <br> Path s, b, c, t: bottleneck 6. ✓ <br> Answer: $\texttt{2,\ 3,\ 6}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{2,\ 3,\ 6}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Path s, c, t: bottleneck 3. ✓ <br> Path s, a, c, t: bottleneck 1. ✓ <br> Path s, b, c, t: bottleneck 6. ✓ <br> Answer: $\texttt{7,\ 3,\ 5,\ 1,\ 6}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{7,\ 3,\ 5,\ 1,\ 6}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | For forward edges the residual capacity is capacity minus flow. ✓ <br> Residuals along the path: 12, 13, 4, 15. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | Augment along s, b, t by 9. ✓ <br> Augment along s, b, c, t by 2. ✓ <br> No more augmenting paths. The set reachable from s is b, c, s, a cut of capacity 5 + 9 + 10 = 24. ✓ <br> Answer: $24$ ✓ | 4 | M1 M1 M1 A1 | Final answer $24$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | The maximum flow is 12. ✓ <br> In the final residual graph, find every vertex that can be reached from s. ✓ <br> Answer: $\texttt{a,\ b,\ c,\ s}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{a,\ b,\ c,\ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Path s, d, t: bottleneck 5. ✓ <br> Path s, b, d, t: bottleneck 2. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{3,\ 5,\ 3,\ 2}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{3,\ 5,\ 3,\ 2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | For forward edges the residual capacity is capacity minus flow. ✓ <br> Residuals along the path: 1, 3, 3. ✓ <br> Answer: $1$ ✓ | 3 | M1 M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | For forward edges the residual capacity is capacity minus flow. ✓ <br> Residuals along the path: 11, 4, 9. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Path s, b, t: bottleneck 4. ✓ <br> Path s, a, c, t: bottleneck 1. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{10,\ 4,\ 3,\ 1}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{10,\ 4,\ 3,\ 1}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Augment along s, a, c, t by 3. ✓ <br> No more augmenting paths. The set reachable from s is b, d, s, a cut of capacity 3 + 5 + 3 = 11. ✓ <br> Correct method shown ✓ <br> Answer: $11$ ✓ | 4 | M1 M1 M1 A1 | Final answer $11$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Augment along s, b, t by 6. ✓ <br> Augment along s, a, b, t by 1. ✓ <br> No more augmenting paths. The set reachable from s is c, s, a cut of capacity 11 + 6 + 4 = 21. ✓ <br> Answer: $21$ ✓ | 4 | M1 M1 M1 A1 | Final answer $21$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | One largest matching: Ben with 1, Dee with 2, Cy with 3, Ana with 4. ✓ <br> Every worker is matched, so it cannot be larger. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | The maximum flow is 8. ✓ <br> In the final residual graph, find every vertex that can be reached from s. ✓ <br> Answer: $\texttt{s}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | create a source with an edge of capacity 1 to each student ✓ <br> add an edge of capacity 1 from each student to every project they accept ✓ <br> add an edge from each project to the sink with capacity equal to its limit ✓ <br> run a maximum flow algorithm such as Edmonds-Karp ✓ <br> integer capacities guarantee an integer maximum flow, so each student gets at most one project ✓ <br> every valid assignment is a flow and every integer flow is a valid assignment, so the maximum flow gives the most students placed ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
