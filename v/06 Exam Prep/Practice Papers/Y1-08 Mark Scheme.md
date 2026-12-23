---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
page: "markscheme"
paper: "Y1-08"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] **[[Exam Prep|Exams]]** [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Exam Prep", "Exams"], ["Practice Papers", "Practice Papers"], [null, "Y1-08"]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["06 Exam Prep/Practice Papers/Y1-08 Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "Y1-08", "where": "ms", "marks": 80})
```

> [!ms] Y1-08 Mark Scheme · University Year 1 examination · Paper 8
> Maximum mark **80**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | 34 ÷ 2 = 17, so round up if needed. ✓ <br> Answer: $17$ ✓ | 2 | M1 A1 | Final answer $17$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | T(2) = 2 × 2 + 1 = 5. ✓ <br> T(4) = 2 × 5 + 1 = 11. ✓ <br> Answer: $23$ ✓ | 3 | M1 M1 A1 | Final answer $23$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Only output 3 is 1. ✓ <br> Answer: $\texttt{00001000}$ ✓ | 2 | M1 A1 | Final answer $\texttt{00001000}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | The path delays are 680 ps and 620 ps, so the critical path is 680 ps. ✓ <br> The shortest period is 40 + 680 + 55 = 775 ps. ✓ <br> Answer: $1.29\text{ GHz}$ ✓ | 3 | M1 M1 A1 | Final answer $1.29\text{ GHz}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | The other 23 stages add 23 x 15 = 345 ps. ✓ <br> Answer: $405$ ✓ | 2 | M1 A1 | Final answer $405$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | $1/(1-\alpha)^2 = 24.237$. ✓ <br> Answer: $12.62$ ✓ | 2 | M1 A1 | Final answer $12.62$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | The lowest bit changes every time, the next every 2nd time, the next every 4th time, and so on. ✓ <br> 133 + 66 + 33 + 16 + 8 + 4 + 2 + 1. ✓ <br> Answer: $263$ ✓ | 3 | M1 M1 A1 | Final answer $263$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | The capacity takes the values 4, 12, 36, 108, 324, 972. ✓ <br> Answer: $972$ ✓ | 2 | M1 A1 | Final answer $972$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Address 0 holds 56. ✓ <br> Answer: $56$ ✓ | 2 | M1 A1 | Final answer $56$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Work out which names refer to the same object: plain assignment copies only the reference. ✓ <br> A method call or an item assignment changes the object, and every reference to it sees the change. ✓ <br> Answer: $\texttt{[{}[16],\ [17]]}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{[{}[16],\ [17]]}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | The item is 9 x 4 = 36 bytes after the start. ✓ <br> Answer: $3{,}812$ ✓ | 2 | M1 A1 | Final answer $3{,}812$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | The pivot is 31. ✓ <br> 3 is at most 31: the list is 3, 41, 40, 44, 15, 31 and i = 1. ✓ <br> 15 is at most 31: the list is 3, 15, 40, 44, 41, 31 and i = 2. ✓ <br> Answer: $\texttt{3,\ 15,\ 31,\ 44,\ 41,\ 40}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{3,\ 15,\ 31,\ 44,\ 41,\ 40}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | A binary tree of height h has at most 2^h leaves, and one leaf is needed for each possibility. ✓ <br> 2^36 = 68719476736 is too small and 2^37 = 137438953472 is enough. ✓ <br> Answer: $37$ ✓ | 3 | M1 M1 A1 | Final answer $37$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | The counts are 5, 1, 1, 1. ✓ <br> Each start is the sum of the counts of all smaller keys. ✓ <br> Answer: $\texttt{0,\ 5,\ 6,\ 7}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 5,\ 6,\ 7}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | rs2 = 31 = 11111, rs1 = 28 = 11100, rd = 18 = 10010. ✓ <br> Together: 0000000 11111 11100 111 10010 0110011. ✓ <br> In groups of four: 0000 0001 1111 1110 0111 1001 0011 0011. ✓ <br> Answer: $\texttt{01FE7933}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{01FE7933}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (b) | `bne` branches when the registers are not equal, so the branch is taken. ✓ <br> The next PC is PC + offset = 1024 + (-112) = 912 in decimal. ✓ <br> Answer: $\texttt{390}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{390}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (c) | The part that does not change takes 0.1 of the old time. ✓ <br> The improved part now takes 0.9 / 10 = 0.09. ✓ <br> Answer: $5.263$ ✓ | 3 | M1 M1 A1 | Final answer $5.263$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 6 (d) | The slowest instruction is `lw`, which uses every unit and writes a register. ✓ <br> Answer: $740$ ✓ | 2 | M1 A1 | Final answer $740$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 7
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 7 (a) | Multiples of 4: 85. ✓ <br> Multiples of both are multiples of 20: 17. ✓ <br> Answer: $102$ ✓ | 3 | M1 M1 A1 | Final answer $102$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (b) | All passwords: $16^4 = 65536$. ✓ <br> Passwords with none of digits: $6^4 = 1296$. ✓ <br> Answer: $64{,}240$ ✓ | 3 | M1 M1 A1 | Final answer $64{,}240$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (c) | There are 6 letters, so $6! = 720$ orders if all were different. ✓ <br> Repeated letters: E appears 2 times, P appears 3 times. Divide by 2! × 3! = 12. ✓ <br> Answer: $60$ ✓ | 3 | M1 M1 A1 | Final answer $60$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (d) | 448 ÷ 7 = 64.000. ✓ <br> Answer: $64$ ✓ | 2 | M1 A1 | Final answer $64$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 7 (e) | This is a combination: $\binom{12}{5}$. ✓ <br> Answer: $792$ ✓ | 2 | M1 A1 | Final answer $792$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 8
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 8 (a) | f(1) = 3 × 2 + 1 = 7. ✓ <br> f(3) = 3 × 22 + 1 = 67. ✓ <br> Answer: $202$ ✓ | 3 | M1 M1 A1 | Final answer $202$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (b) | 23 × 24 × 47 = 25944. ✓ <br> Answer: $4{,}324$ ✓ | 2 | M1 A1 | Final answer $4{,}324$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (c) | The invariant is that result × x to the power e never changes. ✓ <br> It starts as $4^{11}$ and the loop ends with e = 0. ✓ <br> Answer: $4{,}194{,}304$ ✓ | 3 | M1 M1 A1 | Final answer $4{,}194{,}304$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (d) | 159 ÷ 3, rounded up, is 53. ✓ <br> Answer: $53$ ✓ | 2 | M1 A1 | Final answer $53$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 8 (e) | (58, 14): 58 mod 14 = 2. ✓ <br> (14, 2): 14 mod 2 = 0. ✓ <br> Answer: $2$ ✓ | 3 | M1 M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 9
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 9 (a) | a lookup takes expected constant time however many sessions there are ✓ <br> the load factor must be kept low by resizing as sessions are added ✓ <br> resizing rehashes every key, so a few requests may be slow although the amortised cost is constant ✓ <br> collisions must be handled by chaining or probing ✓ <br> a random or secret hash function should be used, so that attackers cannot force many collisions ✓ <br> a hash table cannot list sessions in order, for example by expiry time, so another structure may be needed as well ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
