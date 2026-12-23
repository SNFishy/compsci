---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 35
page: "markscheme"
paper: "CH35"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 35"]]})
```

> [!tabs]
> [[35 Source Notes|Source]] [[35 Simple Notes|Simple]] [[35 Derivations|Proofs]] [[35 Flashcards|Flashcards]] [[35 Practice Questions|Questions]] [[35 Exam Paper|Paper]] **Mark scheme** [[35 Definitions|Defs]] [[35 Equations|Eqns]] [[34 Exam Paper|◀ 34]] [[36 Exam Paper|36 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/35 Concurrency and synchronisation/35 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH35", "where": "ms", "marks": 61})
```

> [!ms] CH35 Mark Scheme · Chapter 35: Concurrency and synchronisation
> Maximum mark **61**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | If both read 8 and A writes last, x is 8 + 17 = 25. ✓ <br> If both read 8 and B writes last, x is 8 + 4 = 12. ✓ <br> Answer: $29$ ✓ | 3 | M1 M1 A1 | Final answer $29$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | T2 releases. The counter is 1. ✓ <br> The counter is 0, so T5 waits. ✓ <br> Answer: $0$ ✓ | 3 | M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | Follow the waits from each thread and look for a cycle. ✓ <br> The cycle contains T2, T3. ✓ <br> Answer: $2$ ✓ | 3 | M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | There are 8 positions, and we choose 6 of them for thread 1. ✓ <br> Answer: $28$ ✓ | 2 | M1 A1 | Final answer $28$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | The worst case is that every thread holds 4 and waits for one more. ✓ <br> That uses 9 x 4 = 36 resources. ✓ <br> Answer: $37$ ✓ | 3 | M1 M1 A1 | Final answer $37$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | If both read 20 and A writes last, x is 20 + 17 = 37. ✓ <br> If both read 20 and B writes last, x is 20 + 24 = 44. ✓ <br> Answer: $61$ ✓ | 3 | M1 M1 A1 | Final answer $61$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | There are 7 positions, and we choose 5 of them for thread 1. ✓ <br> Answer: $21$ ✓ | 2 | M1 A1 | Final answer $21$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | A reads 22. ✓ <br> A writes 22 - 4 = 18. ✓ <br> Answer: $18$ ✓ | 3 | M1 M1 A1 | Final answer $18$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | put: the buffer holds 1. ✓ <br> put: the buffer holds 2. ✓ <br> Answer: $2$ ✓ | 3 | M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The counter is 0, so T5 waits. ✓ <br> The counter is 0, so T6 waits. ✓ <br> Answer: $2$ ✓ | 3 | M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | A writes 7 + 13 = 20. ✓ <br> B writes 20 + 16 = 36. ✓ <br> Answer: $36$ ✓ | 3 | M1 M1 A1 | Final answer $36$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | There are 9 positions, and we choose 3 of them for thread 1. ✓ <br> Answer: $84$ ✓ | 2 | M1 A1 | Final answer $84$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | There are 5 positions, and we choose 2 of them for thread 1. ✓ <br> Answer: $10$ ✓ | 2 | M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | If both read 20 and A writes last, x is 20 + 15 = 35. ✓ <br> If both read 20 and B writes last, x is 20 + 22 = 42. ✓ <br> Answer: $57$ ✓ | 3 | M1 M1 A1 | Final answer $57$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Follow the waits from each thread and look for a cycle. ✓ <br> The cycle contains T1, T3. ✓ <br> Answer: $2$ ✓ | 3 | M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | B writes 7 + 1 = 8. ✓ <br> A writes 8 + 2 = 10. ✓ <br> Answer: $10$ ✓ | 3 | M1 M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | The counter is 0, so T3 waits. ✓ <br> The counter is 0, so T5 waits. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | The worst case is that every thread holds 1 and waits for one more. ✓ <br> That uses 5 x 1 = 5 resources. ✓ <br> Answer: $6$ ✓ | 3 | M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | There are 12 positions, and we choose 6 of them for thread 1. ✓ <br> Answer: $924$ ✓ | 2 | M1 A1 | Final answer $924$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | A writes 29 - 18 = 11. ✓ <br> B writes 11 - 5 = 6. ✓ <br> Answer: $6$ ✓ | 3 | M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Share as little mutable data as possible, for example by passing messages through queues ✓ <br> Protect each piece of shared data with one particular lock and use it for every access ✓ <br> Keep a check and the update that depends on it in the same critical section ✓ <br> Acquire several locks in one fixed order so that circular wait cannot happen ✓ <br> Keep critical sections short and avoid slow operations while holding a lock ✓ <br> Do not rely on testing alone, because bad timings may be very rare ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
