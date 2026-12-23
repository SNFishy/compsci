---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 23
page: "markscheme"
paper: "CH23"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 23"]]})
```

> [!tabs]
> [[23 Source Notes|Source]] [[23 Simple Notes|Simple]] [[23 Derivations|Proofs]] [[23 Flashcards|Flashcards]] [[23 Practice Questions|Questions]] [[23 Exam Paper|Paper]] **Mark scheme** [[23 Definitions|Defs]] [[23 Equations|Eqns]] [[22 Exam Paper|◀ 22]] [[24 Exam Paper|24 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/23 Lists, amortisation and hash tables/23 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH23", "where": "ms", "marks": 61})
```

> [!ms] CH23 Mark Scheme · Chapter 23: Lists, amortisation and hash tables
> Maximum mark **61**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | c: (1 × 31 + 3) mod 11 = 1. ✓ <br> c: (1 × 31 + 3) mod 11 = 1. ✓ <br> Answer: $0$ ✓ | 3 | M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Slot 5: 75, 33, 82. ✓ <br> Answer: $4$ ✓ | 2 | M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | Copies happen at sizes 20, 40, ..., 140, which is 7 times. ✓ <br> The total is 20 × (1 + 2 + ... + 7) = 20 × 28. ✓ <br> Answer: $560$ ✓ | 3 | M1 M1 A1 | Final answer $560$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | It is full when it holds 1, 3, 9, 27, 81 items and another is appended. ✓ <br> Copies: 1 + 3 + 9 + 27 + 81. ✓ <br> Answer: $121$ ✓ | 3 | M1 M1 A1 | Final answer $121$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | $\alpha = 800/1000 = 0.8$. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | It is full when it holds 2, 4, 8, 16, 32, 64, 128 items and another is appended. ✓ <br> Copies: 2 + 4 + 8 + 16 + 32 + 64 + 128. ✓ <br> Answer: $254$ ✓ | 3 | M1 M1 A1 | Final answer $254$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | e: (3 × 31 + 5) mod 13 = 7. ✓ <br> f: (7 × 31 + 6) mod 13 = 2. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | Copies happen at sizes 50, 100, ..., 200, which is 4 times. ✓ <br> The total is 50 × (1 + 2 + ... + 4) = 50 × 10. ✓ <br> Answer: $500$ ✓ | 3 | M1 M1 A1 | Final answer $500$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | It is full when it holds 4, 12, 36, 108 items and another is appended. ✓ <br> Copies: 4 + 12 + 36 + 108. ✓ <br> Answer: $160$ ✓ | 3 | M1 M1 A1 | Final answer $160$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Copies happen at sizes 5, 10, ..., 70, which is 14 times. ✓ <br> The total is 5 × (1 + 2 + ... + 14) = 5 × 105. ✓ <br> Answer: $525$ ✓ | 3 | M1 M1 A1 | Final answer $525$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | a: (5 × 7 + 1) mod 101 = 36. ✓ <br> h: (36 × 7 + 8) mod 101 = 58. ✓ <br> Answer: $7$ ✓ | 3 | M1 M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | The trailing 1s become 0 and the next 0 becomes 1. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | The lowest bit changes every time, the next every 2nd time, the next every 4th time, and so on. ✓ <br> 26 + 13 + 6 + 3 + 1. ✓ <br> Answer: $49$ ✓ | 3 | M1 M1 A1 | Final answer $49$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | $1/(1-\alpha)^2 = 6.2378$. ✓ <br> Answer: $3.619$ ✓ | 2 | M1 A1 | Final answer $3.619$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | It is full when it holds 4, 8, 16, 32, 64, 128 items and another is appended. ✓ <br> Copies: 4 + 8 + 16 + 32 + 64 + 128. ✓ <br> Answer: $252$ ✓ | 3 | M1 M1 A1 | Final answer $252$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | h: (1 × 10 + 8) mod 13 = 5. ✓ <br> d: (5 × 10 + 4) mod 13 = 2. ✓ <br> Answer: $9$ ✓ | 3 | M1 M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Copies happen at sizes 20, 40, ..., 140, which is 7 times. ✓ <br> The total is 20 × (1 + 2 + ... + 7) = 20 × 28. ✓ <br> Answer: $560$ ✓ | 3 | M1 M1 A1 | Final answer $560$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Slot 3: 27, 115. ✓ <br> A chain of length L contains L(L - 1)/2 colliding pairs. ✓ <br> Answer: $5$ ✓ | 3 | M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | 33 mod 7 = 5: slot 5 is free. ✓ <br> 85 mod 7 = 1, placed in slot 2 after 2 probes. ✓ <br> Answer: $2$ ✓ | 3 | M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | $1/(1-\alpha)^2 = 96.947$. ✓ <br> Answer: $48.97$ ✓ | 2 | M1 A1 | Final answer $48.97$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | a lookup takes expected constant time however many sessions there are ✓ <br> the load factor must be kept low by resizing as sessions are added ✓ <br> resizing rehashes every key, so a few requests may be slow although the amortised cost is constant ✓ <br> collisions must be handled by chaining or probing ✓ <br> a random or secret hash function should be used, so that attackers cannot force many collisions ✓ <br> a hash table cannot list sessions in order, for example by expiry time, so another structure may be needed as well ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
