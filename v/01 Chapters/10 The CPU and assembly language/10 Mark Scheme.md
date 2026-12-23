---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 10
page: "markscheme"
paper: "CH10"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 10"]]})
```

> [!tabs]
> [[10 Source Notes|Source]] [[10 Simple Notes|Simple]] [[10 Derivations|Proofs]] [[10 Flashcards|Flashcards]] [[10 Practice Questions|Questions]] [[10 Exam Paper|Paper]] **Mark scheme** [[10 Definitions|Defs]] [[10 Equations|Eqns]] [[09 Exam Paper|◀ 9]] [[11 Exam Paper|11 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/10 The CPU and assembly language/10 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH10", "where": "ms", "marks": 58})
```

> [!ms] CH10 Mark Scheme · Chapter 10: The CPU and assembly language
> Maximum mark **58**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The operand is the value itself. ✓ <br> Answer: $37$ ✓ | 2 | M1 A1 | Final answer $37$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | The other 196 each finish one cycle later. ✓ <br> Answer: $200$ ✓ | 2 | M1 A1 | Final answer $200$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | Answer: $16{,}384$ ✓ | 1 | B1 | Final answer $16{,}384$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | Each pass takes 6 from the accumulator. ✓ <br> The values are 22, 16, 10, 4 and then -2, which is negative, so the program halts. ✓ <br> Answer: $\texttt{22,\ 16,\ 10,\ 4}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{22,\ 16,\ 10,\ 4}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (e) | The clock gives 4 billion cycles each second. ✓ <br> Answer: $10$ ✓ | 2 | M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | STA z changes z to 10. ✓ <br> ADD y gives 4. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | The clock gives 1 billion cycles each second. ✓ <br> Answer: $40$ ✓ | 2 | M1 A1 | Final answer $40$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | Without a pipeline: $81 \times 4 = 324$ cycles. ✓ <br> With a pipeline: $4 + 80 = 84$ cycles. ✓ <br> Answer: $240$ ✓ | 3 | M1 M1 A1 | Final answer $240$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | Each transfer moves $16 \div 8 = 2$ bytes. ✓ <br> Answer: $148$ ✓ | 2 | M1 A1 | Final answer $148$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | The clock gives 4 billion cycles each second. ✓ <br> Answer: $18.75$ ✓ | 2 | M1 A1 | Final answer $18.75$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Each pass takes 6 from the accumulator. ✓ <br> The values are 18, 12, 6, 0 and then -6, which is negative, so the program halts. ✓ <br> Answer: $\texttt{18,\ 12,\ 6,\ 0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{18,\ 12,\ 6,\ 0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Each transfer moves $32 \div 8 = 4$ bytes. ✓ <br> Answer: $84$ ✓ | 2 | M1 A1 | Final answer $84$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | Without stalls: $4 + 80 = 84$ cycles. ✓ <br> Flushing adds $2 \times 3 = 6$ cycles. ✓ <br> Answer: $90$ ✓ | 3 | M1 M1 A1 | Final answer $90$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | STA z changes z to 14. ✓ <br> ADD x gives 45. ✓ <br> Answer: $45$ ✓ | 3 | M1 M1 A1 | Final answer $45$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | The clock gives 2.5 billion cycles each second. ✓ <br> Answer: $24$ ✓ | 2 | M1 A1 | Final answer $24$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Each pass takes 6 from the accumulator. ✓ <br> The values are 24, 18, 12, 6, 0 and then -6, which is negative, so the program halts. ✓ <br> Answer: $\texttt{24,\ 18,\ 12,\ 6,\ 0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{24,\ 18,\ 12,\ 6,\ 0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | The loop runs 2 times, until R2 is 0. ✓ <br> Each pass adds R1 = 8 to R0. ✓ <br> Answer: $18$ ✓ | 3 | M1 M1 A1 | Final answer $18$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | The clock gives 1 billion cycles each second. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Without stalls: $4 + 90 = 94$ cycles. ✓ <br> Flushing adds $9 \times 3 = 27$ cycles. ✓ <br> Answer: $121$ ✓ | 3 | M1 M1 A1 | Final answer $121$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Each pass takes 3 from the accumulator. ✓ <br> The values are 6, 3, 0 and then -3, which is negative, so the program halts. ✓ <br> Answer: $\texttt{6,\ 3,\ 0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{6,\ 3,\ 0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Answer: $32{,}768$ ✓ | 1 | B1 | Final answer $32{,}768$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (e) | The operand 48 is the address of the data. ✓ <br> Answer: $40$ ✓ | 2 | M1 A1 | Final answer $40$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | A RISC design uses simple instructions and less power, so the battery lasts longer ✓ <br> Pipelining raises the number of instructions finished per second ✓ <br> A higher clock speed is faster but uses more power and makes more heat ✓ <br> Several cores help only if the image processing can be split into parallel parts ✓ <br> More cache cuts the number of slow accesses to main memory ✓ <br> A GPU or a Harvard design suits repeated operations on image data ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
