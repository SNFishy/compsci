---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y1-14"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y1-14"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y1-14 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y1-14", "where": "ms", "marks": 80})
```

> [!ms] Y1-14 Mark Scheme · University Year 1 examination · Paper 14
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | M = 0, so the adder receives B unchanged: 01010101, with a first carry in of 0. ✓ <br> 11001010 + 01010101 + 0 = 100011111. ✓ <br> Answer: $\texttt{00011111}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{00011111}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | (1, 0) sets Q to 1, (0, 1) resets it to 0, and (0, 0) holds the old value. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{0,\ 0,\ 0,\ 0,\ 0,\ 0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 0,\ 0,\ 0,\ 0,\ 0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | f(1) = 2 × 5 + 2 = 12. ✓ <br> f(3) = 2 × 26 + 2 = 54. ✓ <br> Answer: $110$ ✓ | 3 | M1 M1 A1 | Final answer $110$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | (35, 34): 35 mod 34 = 1. ✓ <br> (34, 1): 34 mod 1 = 0. ✓ <br> Answer: $1$ ✓ | 3 | M1 M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Compare 40 and 38: output 38. ✓ <br> Compare 49 and 48: output 48. ✓ <br> Answer: $9$ ✓ | 3 | M1 M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | There are 32 / 8 = 4 passes. ✓ <br> b = 2^8 = 256. ✓ <br> Answer: $1{,}201{,}024$ ✓ | 3 | M1 M1 A1 | Final answer $1{,}201{,}024$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Use the rules for minimum degree t. ✓ <br> Answer: $395$ ✓ | 2 | M1 A1 | Final answer $395$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | The values are 1, 2, 4, 7, 12, 20. ✓ <br> N(4) = 12 is at most 14, but N(5) = 20 is more than 14. ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Level 1: 32. ✓ <br> Level 3: 28, 40, 52. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | CPI = 0.4 x 1 + 0.4 x 3 + 0.2 x 2 = 2. ✓ <br> Cycles = 7 x 10^9 x 2 = 14 x 10^9. ✓ <br> Answer: $7\text{ s}$ ✓ | 3 | M1 M1 A1 | Final answer $7\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | In binary: 010001011001 01011 110 11101 0010011. ✓ <br> Correct method shown ✓ <br> Answer: $29$ ✓ | 3 | M1 M1 A1 | Final answer $29$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | `lw` needs 170 + 110 + 170 + 340 + 110 = 900 ps. ✓ <br> `add` needs 170 + 110 + 170 + 110 = 560 ps. ✓ <br> Answer: $340$ ✓ | 3 | M1 M1 A1 | Final answer $340$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | There are 6 letters, so $6! = 720$ orders if all were different. ✓ <br> Repeated letters: O appears 2 times. Divide by 2! = 2. ✓ <br> Answer: $360$ ✓ | 3 | M1 M1 A1 | Final answer $360$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | Answer: $3.333$ ✓ | 1 | B1 | Final answer $3.333$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | Find the probability of no collision: $100/100 \times 99/100 \times \dots$ with 17 factors, the last being 84/100. ✓ <br> No collision: 0.23654. ✓ <br> Answer: $0.7635$ ✓ | 3 | M1 M1 A1 | Final answer $0.7635$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | This is a combination: $\binom{14}{4}$. ✓ <br> Answer: $1{,}001$ ✓ | 2 | M1 A1 | Final answer $1{,}001$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | Address 44 holds 36. ✓ <br> Answer: $36$ ✓ | 2 | M1 A1 | Final answer $36$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | The bytes in order are BB 3E 74 93. ✓ <br> Answer: $\texttt{BB}$ ✓ | 2 | M1 A1 | Final answer $\texttt{BB}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | Work out which names refer to the same object: plain assignment copies only the reference. ✓ <br> A method call or an item assignment changes the object, and every reference to it sees the change. ✓ <br> Answer: $\texttt{[{}[2],\ [17]]}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{[{}[2],\ [17]]}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | The item is 4 x 8 = 32 bytes after the start. ✓ <br> Answer: $5{,}704$ ✓ | 2 | M1 A1 | Final answer $5{,}704$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | It is full when it holds 1, 2, 4, 8, 16, 32, 64, 128, 256 items and another is appended. ✓ <br> Copies: 1 + 2 + 4 + 8 + 16 + 32 + 64 + 128 + 256. ✓ <br> Answer: $511$ ✓ | 3 | M1 M1 A1 | Final answer $511$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | Slot 10: 76. ✓ <br> Answer: $3$ ✓ | 2 | M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | The trailing 1s become 0 and the next 0 becomes 1. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | Answer: $0.678$ ✓ | 1 | B1 | Final answer $0.678$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (e) | b: (4 × 5 + 2) mod 101 = 22. ✓ <br> d: (22 × 5 + 4) mod 101 = 13. ✓ <br> Answer: $68$ ✓ | 3 | M1 M1 A1 | Final answer $68$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | $\neg (P \land Q)$ is true in 3 of the 4 rows for P and Q. ✓ <br> Take R = true and R = false in turn: true rows when R is true: 3 and true rows when R is false: 0. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | Elements in both sets are counted twice, so subtract them once. ✓ <br> Answer: $78$ ✓ | 2 | M1 A1 | Final answer $78$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | $A \cup B = \{1, 2, 4, 5, 6, 7, 10, 11\}$. ✓ <br> Answer: $\texttt{1,\ 7,\ 10}$ ✓ | 2 | M1 A1 | Final answer $\texttt{1,\ 7,\ 10}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (d) | From 1 you can reach 2, 3. ✓ <br> From 3 you can reach nothing. ✓ <br> From 4 you can reach 1, 2, 3. ✓ <br> Answer: $6$ ✓ | 4 | M1 M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | A hash table gives O(1) expected lookup by exact key but keeps no order ✓ <br> A red-black tree gives O(log n) worst-case search, insert and delete, and keeps keys sorted ✓ <br> Sorted order allows range queries, minimum and successor, which a hash table cannot do efficiently ✓ <br> A B-tree is best when the records are on disk, because its high branching factor means few block reads ✓ <br> A binary heap is best when only the smallest item is repeatedly removed, because it is simple, compact and O(log n), but it cannot search ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
