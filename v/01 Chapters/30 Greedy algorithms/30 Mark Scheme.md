---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 30
page: "markscheme"
paper: "CH30"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 30"]]})
```

> [!tabs]
> [[30 Source Notes|Source]] [[30 Simple Notes|Simple]] [[30 Derivations|Proofs]] [[30 Flashcards|Flashcards]] [[30 Practice Questions|Questions]] [[30 Exam Paper|Paper]] **Mark scheme** [[30 Definitions|Defs]] [[30 Equations|Eqns]] [[29 Exam Paper|◀ 29]] [[31 Exam Paper|31 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/30 Greedy algorithms/30 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH30", "where": "ms", "marks": 62})
```

> [!ms] CH30 Mark Scheme · Chapter 30: Greedy algorithms
> Maximum mark **62**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The job with deadline 4 finishes at 2, so its lateness is 0. ✓ <br> The job with deadline 11 finishes at 10, so its lateness is 0. ✓ <br> Correct method shown ✓ <br> Answer: $0$ ✓ | 4 | M1 M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Accept (10, 14). ✓ <br> Reject (16, 22), which starts before 20. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | Join 16 and 17 to get 33. ✓ <br> Join 33 and 43 to get 76. ✓ <br> Correct method shown ✓ <br> Answer: $168$ ✓ | 4 | M1 M1 M1 A1 | Final answer $168$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Join 6 and 8 to get 14. ✓ <br> Join 24 and 24 to get 48. ✓ <br> The Huffman code needs 172 bits. ✓ <br> The fixed code needs 78 x 3 = 234 bits. ✓ <br> Answer: $62$ ✓ | 5 | M1 M1 M1 M1 A1 | Final answer $62$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Largest first gives 8, 1, 1, 1, 1, 1, which is 6 coins. ✓ <br> The best possible payment uses 6 coins. ✓ <br> Correct method shown ✓ <br> Answer: $0$ ✓ | 4 | M1 M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | The coins are 10, 10, 1, 1, 1. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Largest first gives 13, 1, 1, 1, 1, 1, 1, 1, which is 8 coins. ✓ <br> The best possible payment uses 4 coins. ✓ <br> Correct method shown ✓ <br> Answer: $4$ ✓ | 4 | M1 M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The job with deadline 3 finishes at 6, so its lateness is 3. ✓ <br> The job with deadline 17 finishes at 12, so its lateness is 0. ✓ <br> The job with deadline 19 finishes at 16, so its lateness is 0. ✓ <br> Answer: $3$ ✓ | 4 | M1 M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Reject (9, 15), which starts before 14. ✓ <br> Reject (16, 22), which starts before 19. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Join 8 and 12 to get 20. ✓ <br> Join 20 and 26 to get 46. ✓ <br> The Huffman code needs 182 bits. ✓ <br> The fixed code needs 77 x 3 = 231 bits. ✓ <br> Answer: $49$ ✓ | 5 | M1 M1 M1 M1 A1 | Final answer $49$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Take items in decreasing order of value per kilogram: A 13, B 12, D 11, C 9. ✓ <br> Take 9 kg of A, worth 117. ✓ <br> Take 7 kg of B, worth 84. ✓ <br> Answer: $201$ ✓ | 4 | M1 M1 M1 A1 | Final answer $201$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Take 4 kg of B, worth 48. ✓ <br> Take 4 kg of A, worth 16. ✓ <br> Correct method shown ✓ <br> Answer: $127$ ✓ | 4 | M1 M1 M1 A1 | Final answer $127$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Accept (15, 17). ✓ <br> Reject (16, 23), which starts before 17. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Largest first gives 9, 4, which is 2 coins. ✓ <br> The best possible payment uses 2 coins. ✓ <br> Correct method shown ✓ <br> Answer: $0$ ✓ | 4 | M1 M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | The job with deadline 4 finishes at 2, so its lateness is 0. ✓ <br> The job with deadline 11 finishes at 7, so its lateness is 0. ✓ <br> The job with deadline 14 finishes at 9, so its lateness is 0. ✓ <br> Answer: $0$ ✓ | 4 | M1 M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | State the greedy rule and the exact aim ✓ <br> Look for a counterexample with small inputs, because one is enough to reject the rule ✓ <br> If none is found, try to prove the greedy-choice property with an exchange argument ✓ <br> Check for optimal substructure, so that the remaining problem has the same form ✓ <br> If the rule fails, use dynamic programming or accept an approximate answer with a proved bound ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
