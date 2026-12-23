---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 46
page: "markscheme"
paper: "CH46"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 46"]]})
```

> [!tabs]
> [[46 Source Notes|Source]] [[46 Simple Notes|Simple]] [[46 Derivations|Proofs]] [[46 Flashcards|Flashcards]] [[46 Practice Questions|Questions]] [[46 Exam Paper|Paper]] **Mark scheme** [[46 Definitions|Defs]] [[46 Equations|Eqns]] [[45 Exam Paper|◀ 45]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/46 Distributed systems/46 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH46", "where": "ms", "marks": 60})
```

> [!ms] CH46 Mark Scheme · Chapter 46: Distributed systems
> Maximum mark **60**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | All the services must work, so multiply the probabilities. ✓ <br> Answer: $90.39$ ✓ | 2 | M1 A1 | Final answer $90.39$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | b (P1 sends m2 to P2): [2, 0, 0]. ✓ <br> d (P3 receives m1): [1, 0, 1]. ✓ <br> Answer: $\texttt{1,\ 0,\ 1}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{1,\ 0,\ 1}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | Include the leader and sort: 24, 24, 23, 22, 22, 20, 18. ✓ <br> A majority is 4 servers, so take value number 4 in this list. ✓ <br> Answer: $22$ ✓ | 3 | M1 M1 A1 | Final answer $22$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | The rule is 2f + 1. ✓ <br> Answer: $17$ ✓ | 2 | M1 A1 | Final answer $17$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Include the leader and sort: 14, 12, 12, 10, 9, 8, 8. ✓ <br> A majority is 4 servers, so take value number 4 in this list. ✓ <br> Answer: $10$ ✓ | 3 | M1 M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | The condition is R + 3 > 4. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | We need 15 ≥ 2f + 1. ✓ <br> Answer: $7$ ✓ | 2 | M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | Time inside the server: 607 - 606 = 1 ms. ✓ <br> Answer: $66$ ✓ | 2 | M1 A1 | Final answer $66$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (e) | All 2 fail with probability $(1 - 0.9)^2$ = 0.01. ✓ <br> Answer: $99$ ✓ | 2 | M1 A1 | Final answer $99$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | We need 5 ≥ 2f + 1. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | All the services must work, so multiply the probabilities. ✓ <br> Answer: $96.04$ ✓ | 2 | M1 A1 | Final answer $96.04$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | The condition is R + 6 > 11. ✓ <br> Answer: $6$ ✓ | 2 | M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | Include the leader and sort: 29, 28, 28, 26, 25. ✓ <br> A majority is 3 servers, so take value number 3 in this list. ✓ <br> Answer: $28$ ✓ | 3 | M1 M1 A1 | Final answer $28$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (e) | Time inside the server: 374 - 373 = 1 ms. ✓ <br> Answer: $40$ ✓ | 2 | M1 A1 | Final answer $40$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Include the leader and sort: 17, 17, 16, 15, 11. ✓ <br> A majority is 3 servers, so take value number 3 in this list. ✓ <br> Answer: $16$ ✓ | 3 | M1 M1 A1 | Final answer $16$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | The two sets have 11 + 3 = 14 members in total. ✓ <br> Answer: $3$ ✓ | 2 | M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | The rule is 2f + 1. ✓ <br> Answer: $17$ ✓ | 2 | M1 A1 | Final answer $17$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | b (P1 sends m2 to P2): 1. ✓ <br> d (P1 sends m3 to P3): 2. ✓ <br> f (P2 receives m2): 3. ✓ <br> Answer: $\texttt{1,\ 1,\ 2,\ 2,\ 3,\ 3}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{1,\ 1,\ 2,\ 2,\ 3,\ 3}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | d (P3 does a local step): [0, 0, 3]. ✓ <br> g (P3 receives m2): [0, 2, 4]. ✓ <br> Answer: $\texttt{0,\ 2,\ 4}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 2,\ 4}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Include the leader and sort: 25, 25, 25, 23, 22. ✓ <br> A majority is 3 servers, so take value number 3 in this list. ✓ <br> Answer: $25$ ✓ | 3 | M1 M1 A1 | Final answer $25$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | All three work: 0.729. ✓ <br> Exactly two work: 3 × 0.9² × 0.1 = 0.243. ✓ <br> Answer: $97.2$ ✓ | 3 | M1 M1 A1 | Final answer $97.2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | The two sets have 7 + 5 = 12 members in total. ✓ <br> Answer: $1$ ✓ | 2 | M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | keep copies in several data centres, so that one failure does not lose the data ✓ <br> asynchronous copying is fast, but recent writes can be lost if the leader's site fails ✓ <br> synchronous or majority copying protects confirmed writes, but adds a network round trip to each ✓ <br> consensus such as Raft over three sites survives the loss of one ✓ <br> during a partition the minority side must stop or give stale answers, as CAP says ✓ <br> the choice depends on the data: payments need strong consistency, while page views can be eventually consistent ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
