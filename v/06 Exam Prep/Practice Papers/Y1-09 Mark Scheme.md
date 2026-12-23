---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y1-09"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y1-09"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y1-09 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y1-09", "where": "ms", "marks": 80})
```

> [!ms] Y1-09 Mark Scheme · University Year 1 examination · Paper 9
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | $A \setminus B = \{2, 3, 6, 11\}$. ✓ <br> Answer: $\texttt{2,\ 3,\ 4,\ 5,\ 6,\ 11,\ 12}$ ✓ | 2 | M1 A1 | Final answer $\texttt{2,\ 3,\ 4,\ 5,\ 6,\ 11,\ 12}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | $\neg (P \land Q)$ is true in 3 of the 4 rows for P and Q. ✓ <br> Take R = true and R = false in turn: true rows when R is true: 3 and true rows when R is false: 0. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | b: (3 × 7 + 2) mod 101 = 23. ✓ <br> g: (23 × 7 + 7) mod 101 = 67. ✓ <br> Answer: $71$ ✓ | 3 | M1 M1 A1 | Final answer $71$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | It is full when it holds 1, 2, 4, 8, 16, 32, 64, 128, 256 items and another is appended. ✓ <br> Copies: 1 + 2 + 4 + 8 + 16 + 32 + 64 + 128 + 256. ✓ <br> Answer: $511$ ✓ | 3 | M1 M1 A1 | Final answer $511$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | The left subtree holds the smaller keys and has height 2. ✓ <br> The right subtree has height 2. ✓ <br> Answer: $0$ ✓ | 3 | M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | 55 is smaller than its parent 68 at index 2, so swap them. ✓ <br> Now it is not smaller than its parent. ✓ <br> Answer: $\texttt{25,\ 46,\ 55,\ 64,\ 59,\ 86,\ 68}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{25,\ 46,\ 55,\ 64,\ 59,\ 86,\ 68}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | At the start of the call p refers to the same list as x. ✓ <br> append changes the caller's list, and p = [14] only rebinds the local name. ✓ <br> Answer: $\texttt{[3,\ 18,\ 12]}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{[3,\ 18,\ 12]}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | On this machine the first byte is the least significant. ✓ <br> Answer: $\texttt{80DEF341}$ ✓ | 2 | M1 A1 | Final answer $\texttt{80DEF341}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Address 32 holds 16. ✓ <br> Answer: $16$ ✓ | 2 | M1 A1 | Final answer $16$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | 2^8 = 256 is less than 270, and 2^9 = 512 is enough. ✓ <br> Answer: $9$ ✓ | 2 | M1 A1 | Final answer $9$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | The other 47 stages add 47 x 30 = 1410 ps. ✓ <br> Answer: $1{,}457$ ✓ | 2 | M1 A1 | Final answer $1{,}457$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | One 64-to-1 multiplexer for a single bit needs 32 + ... + 2 + 1 = 63 of them. ✓ <br> Answer: $63$ ✓ | 2 | M1 A1 | Final answer $63$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | n address bits select 2^n lines. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | One slot is missed by all 53 keys with probability $(1 - 1/16)^{53} = 0.03269$. ✓ <br> Correct method shown ✓ <br> Answer: $0.5231$ ✓ | 3 | M1 M1 A1 | Final answer $0.5231$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | Choose which are busy: $\binom{5}{1} = 5$. ✓ <br> Each choice has probability $0.5^1 \times 0.5^{4}$. ✓ <br> Answer: $0.1562$ ✓ | 3 | M1 M1 A1 | Final answer $0.1562$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | There are 6 letters, so $6! = 720$ orders if all were different. ✓ <br> Repeated letters: M appears 2 times. Divide by 2! = 2. ✓ <br> Answer: $360$ ✓ | 3 | M1 M1 A1 | Final answer $360$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | 10 is at most 31: the list is 10, 40, 42, 36, 19, 28, 51, 31 and i = 1. ✓ <br> 28 is at most 31: the list is 10, 19, 28, 36, 40, 42, 51, 31 and i = 3. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{10,\ 19,\ 28,\ 31,\ 40,\ 42,\ 51,\ 36}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{10,\ 19,\ 28,\ 31,\ 40,\ 42,\ 51,\ 36}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | The pivot is always the largest item, so one side is empty and the other has k - 1 items. ✓ <br> The total is 194 + 193 + ... + 1. ✓ <br> Answer: $18{,}915$ ✓ | 3 | M1 M1 A1 | Final answer $18{,}915$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | Each pass is stable, so items with the same digit keep their order. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{702,\ 682,\ 634,\ 795,\ 196,\ 338}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{702,\ 682,\ 634,\ 795,\ 196,\ 338}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | The sum is $2^{n+1} - 1$. ✓ <br> Answer: $2{,}047$ ✓ | 2 | M1 A1 | Final answer $2{,}047$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | f(1) = 3 × 3 + 5 = 14. ✓ <br> f(3) = 3 × 47 + 5 = 146. ✓ <br> Answer: $443$ ✓ | 3 | M1 M1 A1 | Final answer $443$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | 180 ÷ 3, rounded up, is 60. ✓ <br> Answer: $60$ ✓ | 2 | M1 A1 | Final answer $60$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | If 4 amounts in a row can be made, every later amount can be made by adding 4p stamps. ✓ <br> 11p cannot be made. ✓ <br> 12p to 15p can all be made, which is 4 amounts in a row. ✓ <br> Answer: $12$ ✓ | 4 | M1 M1 M1 A1 | Final answer $12$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | `lw` needs 280 + 100 + 100 + 300 + 100 = 880 ps. ✓ <br> `sw` needs 280 + 100 + 100 + 300 = 780 ps. ✓ <br> Answer: $100$ ✓ | 3 | M1 M1 A1 | Final answer $100$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (b) | The part that does not change takes 0.75 of the old time. ✓ <br> The improved part now takes 0.25 / 20 = 0.0125. ✓ <br> Answer: $1.311$ ✓ | 3 | M1 M1 A1 | Final answer $1.311$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (c) | rs2 = 29 = 11101, rs1 = 6 = 00110, rd = 24 = 11000. ✓ <br> Together: 0000000 11101 00110 110 11000 0110011. ✓ <br> In groups of four: 0000 0001 1101 0011 0110 1100 0011 0011. ✓ <br> Answer: $\texttt{01D36C33}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{01D36C33}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 9 (d) | After `add x6, x5, x7`, x6 = 8. ✓ <br> After `lw x7, 36(x0)`, x7 = 8. ✓ <br> Answer: $8$ ✓ | 3 | M1 M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 10
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 10 (a) | Quicksort works nearly in place and is fast on average because it uses the cache well ✓ <br> Quicksort needs random or careful pivots to avoid its quadratic worst case ✓ <br> Merge sort guarantees O(n log n) and is stable but needs O(n) extra memory ✓ <br> Radix sort takes d(n + b) steps, for example three passes in base 1000, so it is linear here ✓ <br> Radix sort needs extra memory and works only because the keys are fixed-length integers ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
