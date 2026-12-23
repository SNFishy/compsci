---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 4
page: "markscheme"
paper: "CH04"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 4"]]})
```

> [!tabs]
> [[04 Source Notes|Source]] [[04 Simple Notes|Simple]] [[04 Derivations|Proofs]] [[04 Flashcards|Flashcards]] [[04 Practice Questions|Questions]] [[04 Exam Paper|Paper]] **Mark scheme** [[04 Definitions|Defs]] [[04 Equations|Eqns]] [[03 Exam Paper|◀ 3]] [[05 Exam Paper|5 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/04 Testing and software development/04 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH04", "where": "ms", "marks": 62})
```

> [!ms] CH04 Mark Scheme · Chapter 4: Testing and software development
> Maximum mark **62**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Each decision doubles the number of paths. ✓ <br> Answer: $16$ ✓ | 2 | M1 A1 | Final answer $16$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Pass 2: a = 25, b = 9, c = 2. ✓ <br> Pass 4: a = 6, b = 11, c = 4. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{6,\ 11,\ 4}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{6,\ 11,\ 4}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | The output is 90, but the right total is 104. ✓ <br> Answer: $14$ ✓ | 2 | M1 A1 | Final answer $14$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | m adds up the rises between neighbouring items and c counts the rises. ✓ <br> Work along the list, updating m and c only when the condition is true. ✓ <br> Answer: $\texttt{35,\ 3}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{35,\ 3}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Pass 2: a = 25, b = 8, c = 2. ✓ <br> Pass 4: a = 8, b = 10, c = 4. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{8,\ 10,\ 4}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{8,\ 10,\ 4}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | There are $2^{11} = 2048$ paths. ✓ <br> Answer: $10{,}240$ ✓ | 2 | M1 A1 | Final answer $10{,}240$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | The output is 22, but the right total is 30. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | m adds up the rises between neighbouring items and c counts the rises. ✓ <br> Work along the list, updating m and c only when the condition is true. ✓ <br> Answer: $\texttt{21,\ 2}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{21,\ 2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | There are $2^{4} = 16$ paths. ✓ <br> Answer: $128$ ✓ | 2 | M1 A1 | Final answer $128$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | m is the total and c the number of items below 12. ✓ <br> Work along the list, updating m and c only when the condition is true. ✓ <br> Answer: $\texttt{19,\ 2}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{19,\ 2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Pass 1: a = 9, b = 5, c = 1. ✓ <br> Pass 2: a = 4, b = 6, c = 2. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{4,\ 6,\ 2}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{4,\ 6,\ 2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | The values just outside, 19 and 98, should be rejected. ✓ <br> Answer: $\texttt{19,\ 20,\ 97,\ 98}$ ✓ | 2 | M1 A1 | Final answer $\texttt{19,\ 20,\ 97,\ 98}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | There are $2^{9} = 512$ paths. ✓ <br> Answer: $3{,}072$ ✓ | 2 | M1 A1 | Final answer $3{,}072$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | The values just outside, 22 and 71, should be rejected. ✓ <br> Answer: $\texttt{22,\ 23,\ 70,\ 71}$ ✓ | 2 | M1 A1 | Final answer $\texttt{22,\ 23,\ 70,\ 71}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | The output is 42, but the right total is 52. ✓ <br> Answer: $10$ ✓ | 2 | M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | m is the total and c the number of items below 20. ✓ <br> Work along the list, updating m and c only when the condition is true. ✓ <br> Answer: $\texttt{37,\ 5}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{37,\ 5}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (e) | The values just outside, 12 and 71, should be rejected. ✓ <br> Answer: $\texttt{12,\ 13,\ 70,\ 71}$ ✓ | 2 | M1 A1 | Final answer $\texttt{12,\ 13,\ 70,\ 71}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | The output is 35, but the right total is 45. ✓ <br> Answer: $10$ ✓ | 2 | M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Each decision doubles the number of paths. ✓ <br> Answer: $128$ ✓ | 2 | M1 A1 | Final answer $128$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | The values just outside, 14 and 31, should be rejected. ✓ <br> Answer: $\texttt{14,\ 15,\ 30,\ 31}$ ✓ | 2 | M1 A1 | Final answer $\texttt{14,\ 15,\ 30,\ 31}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | m is the total and c the number of items below 18. ✓ <br> Work along the list, updating m and c only when the condition is true. ✓ <br> Answer: $\texttt{25,\ 3}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{25,\ 3}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (e) | m is the total and c the number of items below 23. ✓ <br> Work along the list, updating m and c only when the condition is true. ✓ <br> Answer: $\texttt{22,\ 3}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{22,\ 3}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | The project is safety-critical, so risks must be identified and reduced ✓ <br> The spiral model suits it because each cycle includes risk analysis ✓ <br> Waterfall could also suit, as requirements are stable and full documentation is needed ✓ <br> Black-box testing should check every requirement, with boundary and erroneous data such as doses just over the limit ✓ <br> White-box testing should make sure that every branch of the code has been run ✓ <br> Acceptance testing by hospital staff is needed before use, while an ordinary public beta test would be unsafe ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
