---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 43
page: "markscheme"
paper: "CH43"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 43"]]})
```

> [!tabs]
> [[43 Source Notes|Source]] [[43 Simple Notes|Simple]] [[43 Derivations|Proofs]] [[43 Flashcards|Flashcards]] [[43 Practice Questions|Questions]] [[43 Exam Paper|Paper]] **Mark scheme** [[43 Definitions|Defs]] [[43 Equations|Eqns]] [[42 Exam Paper|◀ 42]] [[44 Exam Paper|44 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/43 Multicore and parallel performance/43 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH43", "where": "ms", "marks": 60})
```

> [!ms] CH43 Mark Scheme · Chapter 43: Multicore and parallel performance
> Maximum mark **60**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | New time: 0.8 + 0.2 / 5 = 0.84 of the old time. ✓ <br> Answer: $1.19$ ✓ | 2 | M1 A1 | Final answer $1.19$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Total size: 12 × 4 = 48 bytes. ✓ <br> Answer: $1$ ✓ | 2 | M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | After core 1 reads: I, S, S. ✓ <br> After core 1 writes: I, M, I. ✓ <br> Answer: $\texttt{I,\ M,\ I}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{I,\ M,\ I}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | S = 1 / (0.08 + 0.92 / 32). ✓ <br> Answer: $9.195$ ✓ | 2 | M1 A1 | Final answer $9.195$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (e) | Speedup: 60 / 15 = 4. ✓ <br> Answer: $100$ ✓ | 2 | M1 A1 | Final answer $100$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | After core 0 writes: M, I. ✓ <br> After core 1 reads: S, S. ✓ <br> Answer: $\texttt{S,\ S}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{S,\ S}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | S = p - s(p - 1) with s = 0.25 and p = 32. ✓ <br> Answer: $24.25$ ✓ | 2 | M1 A1 | Final answer $24.25$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | With many cores the parallel part tends to 0. ✓ <br> Answer: $12.5$ ✓ | 2 | M1 A1 | Final answer $12.5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | Total size: 20 × 8 = 160 bytes. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (e) | New time: 0.25 + 0.75 / 10 = 0.325 of the old time. ✓ <br> Answer: $3.077$ ✓ | 2 | M1 A1 | Final answer $3.077$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Speedup: 240 / 10 = 24. ✓ <br> Answer: $37.5$ ✓ | 2 | M1 A1 | Final answer $37.5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | New time: 0.4 + 0.6 / 5 = 0.52 of the old time. ✓ <br> Answer: $1.923$ ✓ | 2 | M1 A1 | Final answer $1.923$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Total size: 20 × 16 = 320 bytes. ✓ <br> Answer: $3$ ✓ | 2 | M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | Each level of the tree halves the number of values. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (e) | With many cores the parallel part tends to 0. ✓ <br> Answer: $4$ ✓ | 2 | M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Element 26 starts at byte 416, in block 6. ✓ <br> Answer: no ✓ | 2 | M1 A1 | Final answer $\text{no}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Each level of the tree halves the number of values. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | After core 2 reads: I, S, S. ✓ <br> After core 1 writes: I, M, I. ✓ <br> Answer: $\texttt{I,\ M,\ I}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{I,\ M,\ I}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Speedup: 120 / 25 = 4.8. ✓ <br> Answer: $7.5$ ✓ | 2 | M1 A1 | Final answer $7.5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (e) | S = 1 / (0.08 + 0.92 / 32). ✓ <br> Answer: $9.195$ ✓ | 2 | M1 A1 | Final answer $9.195$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Speedup: 240 / 30 = 8. ✓ <br> Answer: $40$ ✓ | 2 | M1 A1 | Final answer $40$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | S = 1 / (0.01 + 0.99 / 8). ✓ <br> Answer: $7.477$ ✓ | 2 | M1 A1 | Final answer $7.477$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Total size: 16 × 4 = 64 bytes. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | s = (1/S - 1/p) / (1 - 1/p) with S = 10.26 and p = 20. ✓ <br> 1/S = 0.09747 and 1/p = 0.05. ✓ <br> Answer: $4.996$ ✓ | 3 | M1 M1 A1 | Final answer $4.996$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (e) | Each level of the tree halves the number of values. ✓ <br> Answer: $6$ ✓ | 2 | M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | a serial fraction of about 17% would be enough by Amdahl's law to explain a speedup of 5 ✓ <br> threads may spend much of their time waiting for a shared lock ✓ <br> the work may be divided unevenly, so that some cores are idle ✓ <br> false or true sharing may make cache blocks bounce between cores ✓ <br> memory bandwidth may be used up before all the cores are busy ✓ <br> they should profile the program, measure the speedup at several core counts and see whether the estimated serial fraction stays constant ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
