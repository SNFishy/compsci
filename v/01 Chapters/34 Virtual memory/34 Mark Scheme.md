---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 34
page: "markscheme"
paper: "CH34"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 34"]]})
```

> [!tabs]
> [[34 Source Notes|Source]] [[34 Simple Notes|Simple]] [[34 Derivations|Proofs]] [[34 Flashcards|Flashcards]] [[34 Practice Questions|Questions]] [[34 Exam Paper|Paper]] **Mark scheme** [[34 Definitions|Defs]] [[34 Equations|Eqns]] [[33 Exam Paper|◀ 33]] [[35 Exam Paper|35 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/34 Virtual memory/34 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH34", "where": "ms", "marks": 60})
```

> [!ms] CH34 Mark Scheme · Chapter 34: Virtual memory
> Maximum mark **60**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | A hit costs 5 + 50 = 55 ns. ✓ <br> A miss costs 5 + 2 x 50 + 50 = 155 ns. ✓ <br> Answer: $60\text{ ns}$ ✓ | 3 | M1 M1 A1 | Final answer $60\text{ ns}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | 3: fault. 4: fault. 1: fault. 6: fault, evict 3. ✓ <br> 3: fault, evict 4. 5: fault, evict 1. 2: fault, evict 6. 3: hit. ✓ <br> 4: fault, evict 5. 6: fault, evict 2. ✓ <br> Answer: $9$ ✓ | 4 | M1 M1 M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | The reach is the number of entries times the page size. ✓ <br> Answer: $8{,}192$ ✓ | 2 | M1 A1 | Final answer $8{,}192$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | The offset has 11 bits, so there are 2^21 pages. ✓ <br> The table takes 2^21 x 4 = 8388608 bytes. ✓ <br> Answer: $8$ ✓ | 3 | M1 M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | The offset has 10 bits, so there are 2^26 pages. ✓ <br> The table takes 2^26 x 8 = 536870912 bytes. ✓ <br> Answer: $512$ ✓ | 3 | M1 M1 A1 | Final answer $512$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | 6252 divided by 1024 is 6 remainder 108, so it is page 6 with offset 108. ✓ <br> The frame starts at 14 x 1024 = 14336. ✓ <br> Answer: $14{,}444$ ✓ | 3 | M1 M1 A1 | Final answer $14{,}444$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | The page number is 4 and the offset is 0x73B. ✓ <br> Page 4 is in frame 0xB. ✓ <br> Answer: $\texttt{B73B}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{B73B}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | The reach is the number of entries times the page size. ✓ <br> Answer: $2{,}097{,}152$ ✓ | 2 | M1 A1 | Final answer $2{,}097{,}152$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | A hit costs 1 + 120 = 121 ns. ✓ <br> A miss costs 1 + 3 x 120 + 120 = 481 ns. ✓ <br> Answer: $124.6\text{ ns}$ ✓ | 3 | M1 M1 A1 | Final answer $124.6\text{ ns}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The offset has 13 bits, so there are 2^19 pages. ✓ <br> The table takes 2^19 x 4 = 2097152 bytes. ✓ <br> Answer: $2$ ✓ | 3 | M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | 4: fault. 5: fault. 1: fault. 2: fault, evict 4. ✓ <br> 4: fault, evict 5. 3: fault, evict 1. 5: fault, evict 2. 2: fault, evict 4. ✓ <br> 4: fault, evict 3. 3: fault, evict 5. ✓ <br> Answer: $10$ ✓ | 4 | M1 M1 M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | The page size is 2^14 bytes, so the offset has 14 bits. ✓ <br> Answer: $24$ ✓ | 2 | M1 A1 | Final answer $24$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | A hit costs 3 + 80 = 83 ns. ✓ <br> A miss costs 3 + 1 x 80 + 80 = 163 ns. ✓ <br> Answer: $87\text{ ns}$ ✓ | 3 | M1 M1 A1 | Final answer $87\text{ ns}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | In binary: 000001111 010001111 100001101 100100001001. ✓ <br> The level 3 index is 100001101. ✓ <br> Answer: $269$ ✓ | 3 | M1 M1 A1 | Final answer $269$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | The page number is 4 and the offset is 0xBB0. ✓ <br> Page 4 is in frame 0x8. ✓ <br> Answer: $\texttt{8BB0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{8BB0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | 4: fault. 6: fault. 1: fault. 6: hit. ✓ <br> 3: fault. 6: hit. 5: fault, evict 4. 1: hit. ✓ <br> 4: fault, evict 3. 3: fault, evict 6. ✓ <br> Answer: $7$ ✓ | 4 | M1 M1 M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | A hit costs 3 + 50 = 53 ns. ✓ <br> A miss costs 3 + 1 x 50 + 50 = 103 ns. ✓ <br> Answer: $63\text{ ns}$ ✓ | 3 | M1 M1 A1 | Final answer $63\text{ ns}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | The offset has 12 bits, so there are 2^26 pages. ✓ <br> The table takes 2^26 x 4 = 268435456 bytes. ✓ <br> Answer: $256$ ✓ | 3 | M1 M1 A1 | Final answer $256$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Each process has its own address space, so processes are protected from each other ✓ <br> Programs can be larger than physical memory because pages are loaded on demand ✓ <br> Pages can go in any frame, so there is no external fragmentation ✓ <br> Frames can be shared, which makes shared libraries and fork cheap ✓ <br> Every access needs a translation, so a TLB is required and misses cost time ✓ <br> Page tables use memory, and too little physical memory leads to thrashing ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
