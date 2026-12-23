---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y1-11"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y1-11"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y1-11 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y1-11", "where": "ms", "marks": 80})
```

> [!ms] Y1-11 Mark Scheme · University Year 1 examination · Paper 11
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | From 1 you can reach 1, 2, 3, 4. ✓ <br> From 3 you can reach 1, 2, 3, 4. ✓ <br> From 4 you can reach nothing. ✓ <br> Answer: $8$ ✓ | 4 | M1 M1 M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Each of the 4 elements of A can go to any of 3 elements of B. ✓ <br> Answer: $81$ ✓ | 2 | M1 A1 | Final answer $81$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | T(2) = 1 × 4 + 4 = 8. ✓ <br> T(4) = 1 × 8 + 16 = 24. ✓ <br> Answer: $88$ ✓ | 3 | M1 M1 A1 | Final answer $88$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | 45 ÷ 2 = 22.5, so round up if needed. ✓ <br> Answer: $23$ ✓ | 2 | M1 A1 | Final answer $23$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | Answer: $2.404$ ✓ | 1 | B1 | Final answer $2.404$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | A binary tree of height h has at most 2^h leaves, and one leaf is needed for each possibility. ✓ <br> 2^28 = 268435456 is too small and 2^29 = 536870912 is enough. ✓ <br> Answer: $29$ ✓ | 3 | M1 M1 A1 | Final answer $29$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | There are 32 / 16 = 2 passes. ✓ <br> b = 2^16 = 65536. ✓ <br> Answer: $331{,}072$ ✓ | 3 | M1 M1 A1 | Final answer $331{,}072$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | At n = 8: $2^{8} = 256$ and 39 × 8 = 312, so the claim holds. ✓ <br> At n = 9: $2^{9} = 512$ and 39 × 9 = 351, so it fails. ✓ <br> Answer: $9$ ✓ | 3 | M1 M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | If 4 amounts in a row can be made, every later amount can be made by adding 4p stamps. ✓ <br> 11p cannot be made. ✓ <br> 12p to 15p can all be made, which is 4 amounts in a row. ✓ <br> Answer: $12$ ✓ | 4 | M1 M1 M1 A1 | Final answer $12$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Without a limit it would hold 0 + 24 x 1 = 24. ✓ <br> A 5-bit register works modulo 32. ✓ <br> Answer: $24$ ✓ | 3 | M1 M1 A1 | Final answer $24$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | n address bits select 2^n lines. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | One 128-to-1 multiplexer for a single bit needs 64 + ... + 2 + 1 = 127 of them. ✓ <br> Answer: $127$ ✓ | 2 | M1 A1 | Final answer $127$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | The lowest bit changes every time, the next every 2nd time, the next every 4th time, and so on. ✓ <br> 162 + 81 + 40 + 20 + 10 + 5 + 2 + 1. ✓ <br> Answer: $321$ ✓ | 3 | M1 M1 A1 | Final answer $321$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | Slot 5: 71, 115. ✓ <br> A chain of length L contains L(L - 1)/2 colliding pairs. ✓ <br> Answer: $8$ ✓ | 3 | M1 M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | The capacity takes the values 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024. ✓ <br> Answer: $1{,}024$ ✓ | 2 | M1 A1 | Final answer $1{,}024$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | One slot is missed by all 56 keys with probability $(1 - 1/18)^{56} = 0.04073$. ✓ <br> Correct method shown ✓ <br> Answer: $0.7331$ ✓ | 3 | M1 M1 A1 | Final answer $0.7331$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | Flagged and spam: 0.04 × 0.9 = 0.036. ✓ <br> Flagged and not spam: 0.96 × 0.03 = 0.0288. ✓ <br> Flagged in total: 0.0648. ✓ <br> Answer: $0.5556$ ✓ | 4 | M1 M1 M1 A1 | Final answer $0.5556$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | Find the probability of no collision: $200/200 \times 199/200 \times \dots$ with 7 factors, the last being 194/200. ✓ <br> No collision: 0.89928. ✓ <br> Answer: $0.1007$ ✓ | 3 | M1 M1 A1 | Final answer $0.1007$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | Use the rules for minimum degree t. ✓ <br> Answer: $345$ ✓ | 2 | M1 A1 | Final answer $345$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | Swap 82 with its smaller child 36. ✓ <br> Swap 82 with its smaller child 66. ✓ <br> Answer: $\texttt{36,\ 51,\ 40,\ 66,\ 67,\ 46,\ 41,\ 82,\ 72}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{36,\ 51,\ 40,\ 66,\ 67,\ 46,\ 41,\ 82,\ 72}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | Inserting 63 makes node 23 unbalanced (RL case): rotate right at 66, then left at 23. ✓ <br> The final tree has root 63. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{63,\ 23,\ 66,\ 15,\ 38}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{63,\ 23,\ 66,\ 15,\ 38}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | With the root at index 0, the left child is found from the index i by a fixed rule. ✓ <br> Answer: $381$ ✓ | 2 | M1 A1 | Final answer $381$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | `lw` needs 280 + 120 + 210 + 250 + 120 = 980 ps. ✓ <br> `add` needs 280 + 120 + 210 + 120 = 730 ps. ✓ <br> Answer: $250$ ✓ | 3 | M1 M1 A1 | Final answer $250$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | rs2 = 11 = 01011, rs1 = 18 = 10010, rd = 12 = 01100. ✓ <br> Together: 0000000 01011 10010 110 01100 0110011. ✓ <br> In groups of four: 0000 0000 1011 1001 0110 0110 0011 0011. ✓ <br> Answer: $\texttt{00B96633}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{00B96633}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | `beq` branches when the registers are equal, so the branch is not taken. ✓ <br> The next PC is PC + 4 = 1536 + (4) = 1540 in decimal. ✓ <br> Answer: $\texttt{604}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{604}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (d) | The part that does not change takes 0.1 of the old time. ✓ <br> The improved part now takes 0.9 / 4 = 0.225. ✓ <br> Answer: $3.077$ ✓ | 3 | M1 M1 A1 | Final answer $3.077$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | count the recursive calls, their sizes and the work outside them, and write a recurrence ✓ <br> solve it with the master theorem if the subproblems are equal in size ✓ <br> otherwise use a recursion tree and confirm the result by substitution ✓ <br> the result describes growth for large inputs ✓ <br> it hides constant factors and lower order terms, so another algorithm may be faster on small inputs ✓ <br> it ignores effects such as caching and memory use, so the program should also be measured ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
