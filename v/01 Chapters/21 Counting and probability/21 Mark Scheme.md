---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 21
page: "markscheme"
paper: "CH21"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 21"]]})
```

> [!tabs]
> [[21 Source Notes|Source]] [[21 Simple Notes|Simple]] [[21 Derivations|Proofs]] [[21 Flashcards|Flashcards]] [[21 Practice Questions|Questions]] [[21 Exam Paper|Paper]] **Mark scheme** [[21 Definitions|Defs]] [[21 Equations|Eqns]] [[20 Exam Paper|◀ 20]] [[22 Exam Paper|22 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/21 Counting and probability/21 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH21", "where": "ms", "marks": 59})
```

> [!ms] CH21 Mark Scheme · Chapter 21: Counting and probability
> Maximum mark **59**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | With 3 items in every box there are 17 × 3 = 51 items and no box holds 4. ✓ <br> Answer: $52$ ✓ | 2 | M1 A1 | Final answer $52$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Choose which are busy: $\binom{6}{3} = 20$. ✓ <br> Each choice has probability $0.2^3 \times 0.8^{3}$. ✓ <br> Answer: $0.08192$ ✓ | 3 | M1 M1 A1 | Final answer $0.08192$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | Flagged and malicious: 0.04 × 0.8 = 0.032. ✓ <br> Flagged and not malicious: 0.96 × 0.02 = 0.0192. ✓ <br> Flagged in total: 0.0512. ✓ <br> Answer: $0.625$ ✓ | 4 | M1 M1 M1 A1 | Final answer $0.625$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | This is a combination: $\binom{6}{5}$. ✓ <br> Answer: $6$ ✓ | 2 | M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Multiples of 6: 30. ✓ <br> Multiples of both are multiples of 12: 15. ✓ <br> Answer: $61$ ✓ | 3 | M1 M1 A1 | Final answer $61$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Choose which are busy: $\binom{6}{1} = 6$. ✓ <br> Each choice has probability $0.5^1 \times 0.5^{5}$. ✓ <br> Answer: $0.09375$ ✓ | 3 | M1 M1 A1 | Final answer $0.09375$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | There are 5 letters, so $5! = 120$ orders if all were different. ✓ <br> No letter is repeated. ✓ <br> Answer: $120$ ✓ | 3 | M1 M1 A1 | Final answer $120$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | Each is in the wrong order with probability 1/2. ✓ <br> Answer: $27.5$ ✓ | 2 | M1 A1 | Final answer $27.5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Multiples of 5: 149. ✓ <br> Multiples of both are multiples of 15: 49. ✓ <br> Answer: $348$ ✓ | 3 | M1 M1 A1 | Final answer $348$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Order matters and there are no repeats, so multiply the choices for each position. ✓ <br> Answer: $120$ ✓ | 2 | M1 A1 | Final answer $120$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | There are 6 letters, so $6! = 720$ orders if all were different. ✓ <br> Repeated letters: E appears 2 times, F appears 2 times. Divide by 2! × 2! = 4. ✓ <br> Answer: $180$ ✓ | 3 | M1 M1 A1 | Final answer $180$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | Answer: $12.85$ ✓ | 1 | B1 | Final answer $12.85$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (e) | With 5 items in every box there are 4 × 5 = 20 items and no box holds 6. ✓ <br> Answer: $21$ ✓ | 2 | M1 A1 | Final answer $21$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | With 4 items in every box there are 10 × 4 = 40 items and no box holds 5. ✓ <br> Answer: $41$ ✓ | 2 | M1 A1 | Final answer $41$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Flagged and malicious: 0.04 × 0.95 = 0.038. ✓ <br> Flagged and not malicious: 0.96 × 0.03 = 0.0288. ✓ <br> Flagged in total: 0.0668. ✓ <br> Answer: $0.5689$ ✓ | 4 | M1 M1 M1 A1 | Final answer $0.5689$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Choose which are busy: $\binom{4}{2} = 6$. ✓ <br> Each choice has probability $0.25^2 \times 0.75^{2}$. ✓ <br> Answer: $0.2109$ ✓ | 3 | M1 M1 A1 | Final answer $0.2109$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Order matters and there are no repeats, so multiply the choices for each position. ✓ <br> Answer: $2{,}520$ ✓ | 2 | M1 A1 | Final answer $2{,}520$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | All passwords: $16^5 = 1048576$. ✓ <br> Passwords with none of digits: $6^5 = 7776$. ✓ <br> Answer: $1{,}040{,}800$ ✓ | 3 | M1 M1 A1 | Final answer $1{,}040{,}800$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Flagged and malicious: 0.02 × 0.85 = 0.017. ✓ <br> Flagged and not malicious: 0.98 × 0.03 = 0.0294. ✓ <br> Flagged in total: 0.0464. ✓ <br> Answer: $0.3664$ ✓ | 4 | M1 M1 M1 A1 | Final answer $0.3664$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Find the probability of no collision: $365/365 \times 364/365 \times \dots$ with 23 factors, the last being 343/365. ✓ <br> No collision: 0.49270. ✓ <br> Answer: $0.5073$ ✓ | 3 | M1 M1 A1 | Final answer $0.5073$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | a clash is possible because the values are chosen at random and are not checked ✓ <br> the number of pairs grows with the square of the number of files ✓ <br> by the birthday approximation the chance reaches one half at about $1.18\sqrt{2^{32}}$, or roughly 77,000 files ✓ <br> this is far less than 4 billion, so clashes are likely in a real system ✓ <br> use longer identifiers, such as 128 bits, or check for an existing value before storing ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
