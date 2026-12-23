---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 42
page: "markscheme"
paper: "CH42"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 42"]]})
```

> [!tabs]
> [[42 Source Notes|Source]] [[42 Simple Notes|Simple]] [[42 Derivations|Proofs]] [[42 Flashcards|Flashcards]] [[42 Practice Questions|Questions]] [[42 Exam Paper|Paper]] **Mark scheme** [[42 Definitions|Defs]] [[42 Equations|Eqns]] [[41 Exam Paper|◀ 41]] [[43 Exam Paper|43 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/42 Caches and pipelining/42 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH42", "where": "ms", "marks": 59})
```

> [!ms] CH42 Mark Scheme · Chapter 42: Caches and pipelining
> Maximum mark **59**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Cost of misses: 0.08 × 250 = 20. ✓ <br> Answer: $21$ ✓ | 2 | M1 A1 | Final answer $21$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Instruction 2 waits 2 cycles for a register. ✓ <br> Correct method shown ✓ <br> Answer: $2$ ✓ | 3 | M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | Tag: 104 // 4 = 26. ✓ <br> Answer: $6$ ✓ | 2 | M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | Without a pipeline: 920 ps per instruction. ✓ <br> Clock period: 250 + 20 = 270 ps. ✓ <br> Answer: $3.407$ ✓ | 3 | M1 M1 A1 | Final answer $3.407$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Sets: 32768 / (64 × 2) = 256 = $2^{8}$, so the index has 8 bits. ✓ <br> Tag: 32 - 8 - 6 = 18 bits. ✓ <br> Answer: $6$ ✓ | 3 | M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Tag: 134 // 4 = 33. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | Divide by 4 billion cycles per second. ✓ <br> Answer: $0.75\text{ s}$ ✓ | 2 | M1 A1 | Final answer $0.75\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | Instruction 3 waits 1 cycle for a register. ✓ <br> Correct method shown ✓ <br> Answer: $1$ ✓ | 3 | M1 M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | L2: 16 + 0.4 × 300 = 136 cycles. ✓ <br> L1: 2 + 0.05 × 136. ✓ <br> Answer: $8.8$ ✓ | 3 | M1 M1 A1 | Final answer $8.8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Tag: 15 // 4 = 3. ✓ <br> Answer: $3$ ✓ | 2 | M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Instruction 2 waits 1 cycle for a register. ✓ <br> Correct method shown ✓ <br> Answer: $1$ ✓ | 3 | M1 M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | Sets: 65536 / (16 × 8) = 512 = $2^{9}$, so the index has 9 bits. ✓ <br> Tag: 48 - 9 - 4 = 35 bits. ✓ <br> Answer: $9$ ✓ | 3 | M1 M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Sets: 4096 / (32 × 2) = 64 = $2^{6}$, so the index has 6 bits. ✓ <br> Tag: 32 - 6 - 5 = 21 bits. ✓ <br> Answer: $6$ ✓ | 3 | M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Instruction 3 waits 1 cycle for a register. ✓ <br> Correct method shown ✓ <br> Answer: $1$ ✓ | 3 | M1 M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | L2: 12 + 0.4 × 100 = 52 cycles. ✓ <br> L1: 1 + 0.02 × 52. ✓ <br> Answer: $2.04$ ✓ | 3 | M1 M1 A1 | Final answer $2.04$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Divide by 2.5 billion cycles per second. ✓ <br> Answer: $7.2\text{ s}$ ✓ | 2 | M1 A1 | Final answer $7.2\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Without a pipeline: 1020 ps per instruction. ✓ <br> Clock period: 260 + 5 = 265 ps. ✓ <br> Answer: $3.849$ ✓ | 3 | M1 M1 A1 | Final answer $3.849$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Sets: 65536 / (128 × 1) = 512 = $2^{9}$, so the index has 9 bits. ✓ <br> Tag: 32 - 9 - 7 = 16 bits. ✓ <br> Answer: $16$ ✓ | 3 | M1 M1 A1 | Final answer $16$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Instruction 3 waits 2 cycles for a register. ✓ <br> Correct method shown ✓ <br> Answer: $2$ ✓ | 3 | M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Cost of misses: 0.03 × 100 = 3. ✓ <br> Answer: $6$ ✓ | 2 | M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | the inner loop reads one matrix down its columns although it is stored by rows ✓ <br> each access touches a different cache block, so spatial locality is wasted ✓ <br> the working set is larger than the cache, so blocks are evicted before they are reused ✓ <br> swapping the loop order makes the inner loop run along rows ✓ <br> working on small sub-blocks keeps the data in the cache while it is reused ✓ <br> the number of operations stays the same, but the miss rate and so the AMAT fall ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
