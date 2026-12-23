---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y1-15"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y1-15"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y1-15 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y1-15", "where": "ms", "marks": 80})
```

> [!ms] Y1-15 Mark Scheme · University Year 1 examination · Paper 15
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | i takes the values 1, 2, 4, 8, 16, 32. ✓ <br> Add them: this is one less than the next power of 2. ✓ <br> Answer: $63$ ✓ | 3 | M1 M1 A1 | Final answer $63$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | 10 ÷ 2 = 5, so round up if needed. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | Answer: $3$ ✓ | 1 | B1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | All passwords: $36^3 = 46656$. ✓ <br> Passwords with none of digits: $26^3 = 17576$. ✓ <br> Answer: $29{,}080$ ✓ | 3 | M1 M1 A1 | Final answer $29{,}080$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Order matters and there are no repeats, so multiply the choices for each position. ✓ <br> Answer: $132$ ✓ | 2 | M1 A1 | Final answer $132$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | With 3 items in every box there are 20 × 3 = 60 items and no box holds 4. ✓ <br> Answer: $61$ ✓ | 2 | M1 A1 | Final answer $61$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | n address bits select 2^n lines. ✓ <br> Answer: $10$ ✓ | 2 | M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The path delays are 830 ps and 470 ps, so the critical path is 830 ps. ✓ <br> The shortest period is 35 + 830 + 70 = 935 ps. ✓ <br> Answer: $1.07\text{ GHz}$ ✓ | 3 | M1 M1 A1 | Final answer $1.07\text{ GHz}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | When WE is 1 the bit takes the value of D. When WE is 0 it keeps its old value. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{1,\ 1,\ 1,\ 0,\ 1,\ 1,\ 1,\ 1}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{1,\ 1,\ 1,\ 0,\ 1,\ 1,\ 1,\ 1}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | CPI = 0.45 x 1 + 0.45 x 5 + 0.1 x 3 = 3. ✓ <br> Cycles = 2 x 10^9 x 3 = 6 x 10^9. ✓ <br> Answer: $1.5\text{ s}$ ✓ | 3 | M1 M1 A1 | Final answer $1.5\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | After `addi x5, x5, -9`, x5 = 5. ✓ <br> After `addi x6, x5, -8`, x6 = -3. ✓ <br> Answer: $-3$ ✓ | 3 | M1 M1 A1 | Final answer $-3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | `bne` branches when the registers are not equal, so the branch is taken. ✓ <br> The next PC is PC + offset = 580 + (-84) = 496 in decimal. ✓ <br> Answer: $\texttt{1F0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{1F0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Level 2: 35, 49. ✓ <br> Level 4: 17. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | N(3) = 4 + 2 + 1 = 7. ✓ <br> N(6) = 20 + 12 + 1 = 33. ✓ <br> Answer: $54$ ✓ | 3 | M1 M1 A1 | Final answer $54$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Inserting 25 makes node 12 unbalanced (RR case): rotate left at 12. ✓ <br> The final tree has root 31. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{31,\ 21,\ 51,\ 12,\ 25,\ 50,\ 77}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{31,\ 21,\ 51,\ 12,\ 25,\ 50,\ 77}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | The invariant is 31 = q × 9 + rem. ✓ <br> The loop ends with rem less than 9, so q = 3 and rem = 4. ✓ <br> Answer: $304$ ✓ | 3 | M1 M1 A1 | Final answer $304$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | The last term is 2n - 1 = 49, so n = 25. ✓ <br> Answer: $625$ ✓ | 2 | M1 A1 | Final answer $625$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | At n = 13: 169 and 182, so the claim holds. ✓ <br> At n = 14: 196 and 195, so it fails. ✓ <br> Answer: $14$ ✓ | 3 | M1 M1 A1 | Final answer $14$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | (26, 6): 26 mod 6 = 2. ✓ <br> (6, 2): 6 mod 2 = 0. ✓ <br> Answer: $2$ ✓ | 3 | M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | Each pass is stable, so items with the same digit keep their order. ✓ <br> After sorting by the units digit: 912, 664, 184, 667, 337, 947, 408, 788. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{408,\ 912,\ 337,\ 947,\ 664,\ 667,\ 184,\ 788}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{408,\ 912,\ 337,\ 947,\ 664,\ 667,\ 184,\ 788}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | There are 32 / 8 = 4 passes. ✓ <br> b = 2^8 = 256. ✓ <br> Answer: $81{,}024$ ✓ | 3 | M1 M1 A1 | Final answer $81{,}024$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | The pivot is 1. ✓ <br> Correct method shown ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{1,\ 59,\ 20,\ 8,\ 6,\ 43,\ 3,\ 25}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{1,\ 59,\ 20,\ 8,\ 6,\ 43,\ 3,\ 25}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | The bytes in order are A7 54 AD 03. ✓ <br> Answer: $\texttt{A7}$ ✓ | 2 | M1 A1 | Final answer $\texttt{A7}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | The item is 49 x 8 = 392 bytes after the start. ✓ <br> Answer: $3{,}112$ ✓ | 2 | M1 A1 | Final answer $3{,}112$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | Items before it: 2 x 8 + 1 = 17. ✓ <br> That is 17 x 8 = 136 bytes. ✓ <br> Answer: $4{,}592$ ✓ | 3 | M1 M1 A1 | Final answer $4{,}592$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | Work out which names refer to the same object: plain assignment copies only the reference. ✓ <br> A method call or an item assignment changes the object, and every reference to it sees the change. ✓ <br> Answer: $\texttt{[{}[15,\ 10],\ [7]]}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{[{}[15,\ 10],\ [7]]}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (e) | At the start of the call p refers to the same list as x. ✓ <br> The item assignment changes the caller's list, but p + [...] is a new list. ✓ <br> Answer: $\texttt{[4,\ 16]}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{[4,\ 16]}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | The instruction count may fall because one instruction replaces two ✓ <br> The new instruction must use the ALU for the address, then memory, then an adder, so the critical path gets longer ✓ <br> The clock period of every instruction then rises ✓ <br> More hardware and control signals are needed, such as a second ALU after the memory ✓ <br> It is worthwhile only if the fall in instruction count is larger than the rise in clock period ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
