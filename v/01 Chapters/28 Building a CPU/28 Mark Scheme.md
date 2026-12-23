---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 28
page: "markscheme"
paper: "CH28"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 28"]]})
```

> [!tabs]
> [[28 Source Notes|Source]] [[28 Simple Notes|Simple]] [[28 Derivations|Proofs]] [[28 Flashcards|Flashcards]] [[28 Practice Questions|Questions]] [[28 Exam Paper|Paper]] **Mark scheme** [[28 Definitions|Defs]] [[28 Equations|Eqns]] [[27 Exam Paper|◀ 27]] [[29 Exam Paper|29 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/28 Building a CPU/28 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH28", "where": "ms", "marks": 58})
```

> [!ms] CH28 Mark Scheme · Chapter 28: Building a CPU
> Maximum mark **58**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | In binary: 101000010001 10110 110 01110 0010011. ✓ <br> Correct method shown ✓ <br> Answer: $22$ ✓ | 3 | M1 M1 A1 | Final answer $22$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | `lw` needs 260 + 50 + 150 + 340 + 50 = 850 ps. ✓ <br> `sw` needs 260 + 50 + 150 + 340 = 800 ps. ✓ <br> Answer: $50$ ✓ | 3 | M1 M1 A1 | Final answer $50$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | CPI = 0.4 x 1 + 0.15 x 3 + 0.45 x 2 = 1.75. ✓ <br> Cycles = 8 x 10^9 x 1.75 = 14 x 10^9. ✓ <br> Answer: $3.5\text{ s}$ ✓ | 3 | M1 M1 A1 | Final answer $3.5\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | In binary: 100010000000 11010 000 11101 0010011. ✓ <br> Correct method shown ✓ <br> Answer: $26$ ✓ | 3 | M1 M1 A1 | Final answer $26$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | After `lw x6, 32(x0)`, x6 = 7. ✓ <br> After `addi x7, x6, 4`, x7 = 9. ✓ <br> Answer: $9$ ✓ | 3 | M1 M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | `bne` branches when the registers are not equal, so the branch is taken. ✓ <br> The next PC is PC + offset = 484 + (-36) = 448 in decimal. ✓ <br> Answer: $\texttt{1C0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{1C0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | In binary: 001010100001 11001 100 01110 0010011. ✓ <br> The immediate field is 001010100001, which is 673 as an unsigned number. ✓ <br> Answer: $673$ ✓ | 3 | M1 M1 A1 | Final answer $673$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | The slowest instruction is `lw`, which uses every unit and writes a register. ✓ <br> Answer: $850$ ✓ | 2 | M1 A1 | Final answer $850$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | `lw` needs 200 + 60 + 200 + 230 + 60 = 750 ps. ✓ <br> `beq` needs 200 + 60 + 200 = 460 ps. ✓ <br> Answer: $290$ ✓ | 3 | M1 M1 A1 | Final answer $290$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The part that does not change takes 0.05 of the old time. ✓ <br> The improved part now takes 0.95 / 5 = 0.19. ✓ <br> Answer: $4.167$ ✓ | 3 | M1 M1 A1 | Final answer $4.167$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | rs2 = 6 = 00110, rs1 = 16 = 10000, rd = 13 = 01101. ✓ <br> Together: 0000000 00110 10000 100 01101 0110011. ✓ <br> In groups of four: 0000 0000 0110 1000 0100 0110 1011 0011. ✓ <br> Answer: $\texttt{006846B3}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{006846B3}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | rs2 = 30 = 11110, rs1 = 7 = 00111, rd = 20 = 10100. ✓ <br> Together: 0100000 11110 00111 000 10100 0110011. ✓ <br> In groups of four: 0100 0001 1110 0011 1000 1010 0011 0011. ✓ <br> Answer: $\texttt{41E38A33}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{41E38A33}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | After `sub x7, x5, x7`, x7 = 3. ✓ <br> After `sub x6, x6, x6`, x6 = 0. ✓ <br> Answer: $0$ ✓ | 3 | M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | In binary: 010110001101 00001 111 10001 0010011. ✓ <br> The immediate field is 010110001101, which is 1421 as an unsigned number. ✓ <br> Answer: $1{,}421$ ✓ | 3 | M1 M1 A1 | Final answer $1{,}421$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | `beq` branches when the registers are equal, so the branch is not taken. ✓ <br> The next PC is PC + 4 = 884 + (4) = 888 in decimal. ✓ <br> Answer: $\texttt{378}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{378}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | In binary: 111001110110 00111 110 01100 0010011. ✓ <br> Correct method shown ✓ <br> Answer: $12$ ✓ | 3 | M1 M1 A1 | Final answer $12$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Weight each number of cycles by its fraction. ✓ <br> Answer: $1.65$ ✓ | 2 | M1 A1 | Final answer $1.65$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | The slowest instruction is `lw`, which uses every unit and writes a register. ✓ <br> Answer: $790$ ✓ | 2 | M1 A1 | Final answer $790$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | The instruction count may fall because one instruction replaces two ✓ <br> The new instruction must use the ALU for the address, then memory, then an adder, so the critical path gets longer ✓ <br> The clock period of every instruction then rises ✓ <br> More hardware and control signals are needed, such as a second ALU after the memory ✓ <br> It is worthwhile only if the fall in instruction count is larger than the rise in clock period ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
