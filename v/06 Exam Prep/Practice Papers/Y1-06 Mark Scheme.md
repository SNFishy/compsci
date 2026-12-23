---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y1-06"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y1-06"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y1-06 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y1-06", "where": "ms", "marks": 80})
```

> [!ms] Y1-06 Mark Scheme · University Year 1 examination · Paper 6
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | 28 ÷ 3 = 9.333, so round up if needed. ✓ <br> Answer: $10$ ✓ | 2 | M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | T(2) = 4 × 5 + 1 = 21. ✓ <br> T(8) = 4 × 85 + 1 = 341. ✓ <br> Answer: $1{,}365$ ✓ | 3 | M1 M1 A1 | Final answer $1{,}365$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | The 8-byte field starts at offset 8 after 6 bytes of padding. ✓ <br> The 8-byte field starts at offset 24 after 4 bytes of padding. ✓ <br> The fields end at 32. Rounding up to a multiple of 8 gives 32 bytes. ✓ <br> Answer: $10$ ✓ | 4 | M1 M1 M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | The item is 60 x 8 = 480 bytes after the start. ✓ <br> Answer: $9{,}192$ ✓ | 2 | M1 A1 | Final answer $9{,}192$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | The slowest instruction is `lw`, which uses every unit and writes a register. ✓ <br> Answer: $850$ ✓ | 2 | M1 A1 | Final answer $850$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | rs2 = 28 = 11100, rs1 = 5 = 00101, rd = 2 = 00010. ✓ <br> Together: 0000000 11100 00101 100 00010 0110011. ✓ <br> In groups of four: 0000 0001 1100 0010 1100 0001 0011 0011. ✓ <br> Answer: $\texttt{01C2C133}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{01C2C133}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | The part that does not change takes 0.55 of the old time. ✓ <br> The improved part now takes 0.45 / 5 = 0.09. ✓ <br> Answer: $1.562$ ✓ | 3 | M1 M1 A1 | Final answer $1.562$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | It is full when it holds 8, 16, 32, 64, 128 items and another is appended. ✓ <br> Copies: 8 + 16 + 32 + 64 + 128. ✓ <br> Answer: $248$ ✓ | 3 | M1 M1 A1 | Final answer $248$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Slot 8: 26. ✓ <br> Answer: $3$ ✓ | 2 | M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | 77 mod 13 = 12: slot 12 is free. ✓ <br> 71 mod 13 = 6: slot 6 is free. ✓ <br> 96 mod 13 = 5, placed in slot 9 after 5 probes. ✓ <br> Answer: $\texttt{10,\ 11}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{10,\ 11}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | $\neg (P \land Q)$ is true in 3 of the 4 rows for P and Q. ✓ <br> Take R = true and R = false in turn: true rows when R is true: 3 and true rows when R is false: 1. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Start at 3 and add 6 each time. ✓ <br> Answer: $\texttt{3,\ 9,\ 15,\ 21,\ 27}$ ✓ | 2 | M1 A1 | Final answer $\texttt{3,\ 9,\ 15,\ 21,\ 27}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | From 1 you can reach 1, 2, 3. ✓ <br> From 3 you can reach 1, 2, 3. ✓ <br> From 5 you can reach 4. ✓ <br> Answer: $10$ ✓ | 4 | M1 M1 M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | $A \cup B = \{1, 2, 3, 4, 6, 7, 9, 10, 11\}$. ✓ <br> Answer: $\texttt{1,\ 2,\ 4,\ 7,\ 10,\ 11}$ ✓ | 2 | M1 A1 | Final answer $\texttt{1,\ 2,\ 4,\ 7,\ 10,\ 11}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Without a limit it would hold 1 + 21 x 7 = 148. ✓ <br> A 4-bit register works modulo 16. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | n address bits select 2^n lines. ✓ <br> Answer: $7$ ✓ | 2 | M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | The path delays are 850 ps and 520 ps, so the critical path is 850 ps. ✓ <br> The shortest period is 45 + 850 + 70 = 965 ps. ✓ <br> Answer: $1.036\text{ GHz}$ ✓ | 3 | M1 M1 A1 | Final answer $1.036\text{ GHz}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | M = 0, so the adder receives B unchanged: 000100, with a first carry in of 0. ✓ <br> 111000 + 000100 + 0 = 111100. ✓ <br> Answer: $\texttt{111100}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{111100}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | A binary tree of height h has at most 2^h leaves, and one leaf is needed for each possibility. ✓ <br> 2^6 = 64 is too small and 2^7 = 128 is enough. ✓ <br> Answer: $7$ ✓ | 3 | M1 M1 A1 | Final answer $7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | Each pass is stable, so items with the same digit keep their order. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{210,\ 710,\ 331,\ 784,\ 506,\ 817}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{210,\ 710,\ 331,\ 784,\ 506,\ 817}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | The pivot is always the largest item, so one side is empty and the other has k - 1 items. ✓ <br> The total is 140 + 139 + ... + 1. ✓ <br> Answer: $9{,}870$ ✓ | 3 | M1 M1 A1 | Final answer $9{,}870$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | There are 24 / 8 = 3 passes. ✓ <br> b = 2^8 = 256. ✓ <br> Answer: $3{,}000{,}768$ ✓ | 3 | M1 M1 A1 | Final answer $3{,}000{,}768$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | The invariant is that result × x to the power e never changes. ✓ <br> It starts as $2^{9}$ and the loop ends with e = 0. ✓ <br> Answer: $512$ ✓ | 3 | M1 M1 A1 | Final answer $512$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | If 7 amounts in a row can be made, every later amount can be made by adding 7p stamps. ✓ <br> 47p cannot be made. ✓ <br> 48p to 54p can all be made, which is 7 amounts in a row. ✓ <br> Answer: $48$ ✓ | 4 | M1 M1 M1 A1 | Final answer $48$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | (24, 15): 24 mod 15 = 9. ✓ <br> (6, 3): 6 mod 3 = 0. ✓ <br> Answer: $6$ ✓ | 3 | M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | 140 ÷ 8, rounded up, is 18. ✓ <br> Answer: $18$ ✓ | 2 | M1 A1 | Final answer $18$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | A hash table gives O(1) expected lookup by exact key but keeps no order ✓ <br> A red-black tree gives O(log n) worst-case search, insert and delete, and keeps keys sorted ✓ <br> Sorted order allows range queries, minimum and successor, which a hash table cannot do efficiently ✓ <br> A B-tree is best when the records are on disk, because its high branching factor means few block reads ✓ <br> A binary heap is best when only the smallest item is repeatedly removed, because it is simple, compact and O(log n), but it cannot search ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
