---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 33
page: "markscheme"
paper: "CH33"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 33"]]})
```

> [!tabs]
> [[33 Source Notes|Source]] [[33 Simple Notes|Simple]] [[33 Derivations|Proofs]] [[33 Flashcards|Flashcards]] [[33 Practice Questions|Questions]] [[33 Exam Paper|Paper]] **Mark scheme** [[33 Definitions|Defs]] [[33 Equations|Eqns]] [[32 Exam Paper|◀ 32]] [[34 Exam Paper|34 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/33 CPU scheduling/33 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH33", "where": "ms", "marks": 60})
```

> [!ms] CH33 Mark Scheme · Chapter 33: CPU scheduling
> Maximum mark **60**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Each period of 4 + 0.5 = 4.5 ms has 4 ms of useful work. ✓ <br> Answer: $88.89\text{ percent}$ ✓ | 2 | M1 A1 | Final answer $88.89\text{ percent}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Timeline: A 0-3, B 3-6, A 6-9, B 9-12, C 12-15, D 15-18, B 18-19, C 19-22, D 22-25, C 25-27, D 27-29. ✓ <br> The completion times are A 9, B 19, C 27, D 29. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{A,\ B,\ C,\ D}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{A,\ B,\ C,\ D}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | Next estimate = alpha x last burst + (1 - alpha) x last estimate. ✓ <br> 0.75 x 12 + 0.25 x 6 = 10.5. ✓ <br> Answer: $11.62\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $11.62\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | Use the definition of response time. ✓ <br> Answer: $6$ ✓ | 2 | M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | 0.2 x 2 + 0.8 x 10 = 8.4. ✓ <br> 0.2 x 21 + 0.8 x 8.4 = 10.92. ✓ <br> Answer: $10.74\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $10.74\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Timeline: A 0-2, B 2-8, C 8-11, D 11-16, E 16-23. ✓ <br> The waiting times are A 0, B 2, C 8, D 11, E 16. ✓ <br> Correct method shown ✓ <br> Answer: $7.4$ ✓ | 4 | M1 M1 M1 A1 | Final answer $7.4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | Use the definition of waiting time. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | Each period of 20 + 1 = 21 ms has 20 ms of useful work. ✓ <br> Answer: $95.24\text{ percent}$ ✓ | 2 | M1 A1 | Final answer $95.24\text{ percent}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Timeline: A 0-1, B 1-4, A 4-6, C 6-10, D 10-13, A 13-19. ✓ <br> The waiting times are A 10, B 0, C 0, D 2. ✓ <br> Correct method shown ✓ <br> Correct method shown ✓ <br> Answer: $3$ ✓ | 5 | M1 M1 M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The other 9 processes run for 9 x 50 = 450 ms. ✓ <br> There are 10 switches, which take 10 x 0.5 = 5 ms. ✓ <br> Answer: $455\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $455\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Use the definition of response time. ✓ <br> Answer: $0$ ✓ | 2 | M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | 0.2 x 7 + 0.8 x 9 = 8.6. ✓ <br> 0.2 x 2 + 0.8 x 8.6 = 7.28. ✓ <br> Answer: $10.22\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $10.22\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Timeline: A 0-3, B 3-12, C 12-16. ✓ <br> The waiting times are A 0, B 3, C 12. ✓ <br> Correct method shown ✓ <br> Answer: $5$ ✓ | 4 | M1 M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Each period of 10 + 0.2 = 10.2 ms has 10 ms of useful work. ✓ <br> Answer: $98.04\text{ percent}$ ✓ | 2 | M1 A1 | Final answer $98.04\text{ percent}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Use the definition of waiting time. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Timeline: E 0-1, A 1-4, C 4-7, B 7-11, D 11-20. ✓ <br> The turnaround times are A 4, B 11, C 7, D 20, E 1. ✓ <br> Correct method shown ✓ <br> Answer: $8.6$ ✓ | 4 | M1 M1 M1 A1 | Final answer $8.6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | 0.2 x 24 + 0.8 x 9 = 12. ✓ <br> 0.2 x 11 + 0.8 x 12 = 11.8. ✓ <br> Answer: $14.04\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $14.04\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Each period of 2 + 0.1 = 2.1 ms has 2 ms of useful work. ✓ <br> Answer: $95.24\text{ percent}$ ✓ | 2 | M1 A1 | Final answer $95.24\text{ percent}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Use the definition of waiting time. ✓ <br> Answer: $12$ ✓ | 2 | M1 A1 | Final answer $12$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | FCFS is simple with few context switches ✓ <br> Under FCFS a long report delays all the interactive requests behind it ✓ <br> Round robin gives every request a quick first turn and is fair ✓ <br> Round robin makes no difference between short requests and long reports, so requests slow down when there are many reports ✓ <br> A multi-level feedback queue keeps interactive requests at high priority and lets reports sink to low priority ✓ <br> It needs a priority boost and careful tuning so that the reports do not starve ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
