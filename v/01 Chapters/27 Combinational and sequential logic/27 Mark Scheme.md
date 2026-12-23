---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 27
page: "markscheme"
paper: "CH27"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 27"]]})
```

> [!tabs]
> [[27 Source Notes|Source]] [[27 Simple Notes|Simple]] [[27 Derivations|Proofs]] [[27 Flashcards|Flashcards]] [[27 Practice Questions|Questions]] [[27 Exam Paper|Paper]] **Mark scheme** [[27 Definitions|Defs]] [[27 Equations|Eqns]] [[26 Exam Paper|◀ 26]] [[28 Exam Paper|28 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/27 Combinational and sequential logic/27 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH27", "where": "ms", "marks": 58})
```

> [!ms] CH27 Mark Scheme · Chapter 27: Combinational and sequential logic
> Maximum mark **58**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | One 8-to-1 multiplexer for a single bit needs 4 + ... + 2 + 1 = 7 of them. ✓ <br> Answer: $7$ ✓ | 2 | M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | The other 15 stages add 15 x 13 = 195 ps. ✓ <br> Answer: $247$ ✓ | 2 | M1 A1 | Final answer $247$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | The path delays are 710 ps and 410 ps, so the critical path is 710 ps. ✓ <br> The shortest period is 55 + 710 + 70 = 835 ps. ✓ <br> Answer: $1.198\text{ GHz}$ ✓ | 3 | M1 M1 A1 | Final answer $1.198\text{ GHz}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | (1, 0) sets Q to 1, (0, 1) resets it to 0, and (0, 0) holds the old value. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{0,\ 0,\ 0,\ 0,\ 0,\ 0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 0,\ 0,\ 0,\ 0,\ 0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Without a limit it would hold 5 + 15 x 7 = 110. ✓ <br> A 3-bit register works modulo 8. ✓ <br> Answer: $6$ ✓ | 3 | M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | One 8-to-1 multiplexer for a single bit needs 4 + ... + 2 + 1 = 7 of them. ✓ <br> Answer: $28$ ✓ | 2 | M1 A1 | Final answer $28$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | The other 63 stages add 63 x 41 = 2583 ps. ✓ <br> Answer: $2{,}619$ ✓ | 2 | M1 A1 | Final answer $2{,}619$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | n address bits select 2^n lines. ✓ <br> Answer: $7$ ✓ | 2 | M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (e) | Without a limit it would hold 3 + 16 x 5 = 83. ✓ <br> A 5-bit register works modulo 32. ✓ <br> Answer: $19$ ✓ | 3 | M1 M1 A1 | Final answer $19$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | (1, 0) sets Q to 1, (0, 1) resets it to 0, and (0, 0) holds the old value. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{0,\ 0,\ 0,\ 1,\ 1,\ 1}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 0,\ 0,\ 1,\ 1,\ 1}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Without a limit it would hold 0 + 6 x 3 = 18. ✓ <br> A 5-bit register works modulo 32. ✓ <br> Answer: $18$ ✓ | 3 | M1 M1 A1 | Final answer $18$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | The other 7 stages add 7 x 38 = 266 ps. ✓ <br> Answer: $321$ ✓ | 2 | M1 A1 | Final answer $321$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | The select lines form the binary number 111. ✓ <br> Answer: $7$ ✓ | 2 | M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | M = 0, so the adder receives B unchanged: 10100, with a first carry in of 0. ✓ <br> 00111 + 10100 + 0 = 11011. ✓ <br> Answer: $\texttt{11011}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{11011}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | The select lines form the binary number 010. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Without a limit it would hold 0 + 15 x 3 = 45. ✓ <br> A 4-bit register works modulo 16. ✓ <br> Answer: $13$ ✓ | 3 | M1 M1 A1 | Final answer $13$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | The path delays are 370 ps and 310 ps, so the critical path is 370 ps. ✓ <br> The shortest period is 55 + 370 + 75 = 500 ps. ✓ <br> Answer: $2\text{ GHz}$ ✓ | 3 | M1 M1 A1 | Final answer $2\text{ GHz}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Without a limit it would hold 1 + 23 x 1 = 24. ✓ <br> A 3-bit register works modulo 8. ✓ <br> Answer: $0$ ✓ | 3 | M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | (1, 0) sets Q to 1, (0, 1) resets it to 0, and (0, 0) holds the old value. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{0,\ 1,\ 1,\ 0,\ 1,\ 0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 1,\ 1,\ 0,\ 1,\ 0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | n address bits select 2^n lines. ✓ <br> Answer: $6$ ✓ | 2 | M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | The other 31 stages add 31 x 26 = 806 ps. ✓ <br> Answer: $855$ ✓ | 2 | M1 A1 | Final answer $855$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | All registers change at the same clock edge, so the state of the system is well defined ✓ <br> Between edges the combinational logic can settle, so glitches are never stored ✓ <br> The period must cover clock-to-Q, the critical path and the setup time ✓ <br> One slow path therefore limits the clock of the whole circuit ✓ <br> The limit can be raised by faster logic such as carry-lookahead or by adding registers to split long paths ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
