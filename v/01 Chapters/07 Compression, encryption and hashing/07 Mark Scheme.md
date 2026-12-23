---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 7
page: "markscheme"
paper: "CH07"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 7"]]})
```

> [!tabs]
> [[07 Source Notes|Source]] [[07 Simple Notes|Simple]] [[07 Derivations|Proofs]] [[07 Flashcards|Flashcards]] [[07 Practice Questions|Questions]] [[07 Exam Paper|Paper]] **Mark scheme** [[07 Definitions|Defs]] [[07 Equations|Eqns]] [[06 Exam Paper|◀ 6]] [[08 Exam Paper|8 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/07 Compression, encryption and hashing/07 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH07", "where": "ms", "marks": 54})
```

> [!ms] CH07 Mark Scheme · Chapter 7: Compression, encryption and hashing
> Maximum mark **54**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Each run needs $6 + 2 = 8$ bits. ✓ <br> Answer: $48$ ✓ | 2 | M1 A1 | Final answer $48$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Since plaintext XOR key gives the ciphertext, plaintext XOR ciphertext gives the key. ✓ <br> Answer: $\texttt{1001110}$ ✓ | 2 | M1 A1 | Final answer $\texttt{1001110}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | They add up to 59. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | Y to C, K to O, Z to D, A to E. ✓ <br> Answer: $\texttt{CODE}$ ✓ | 2 | M1 A1 | Final answer $\texttt{CODE}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (e) | The runs are 2 A, 6 C, 2 B, 5 A, 7 C. ✓ <br> Answer: $\texttt{2A6C2B5A7C}$ ✓ | 2 | M1 A1 | Final answer $\texttt{2A6C2B5A7C}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Each of the 18 people pairs with 17 others, and each pair is counted twice. ✓ <br> Answer: $153$ ✓ | 2 | M1 A1 | Final answer $153$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Write out each letter the number of times given. ✓ <br> Answer: $\texttt{RRRRRBBBBBBRRRRRBBBBB}$ ✓ | 2 | M1 A1 | Final answer $\texttt{RRRRRBBBBBBRRRRRBBBBB}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | $0 \times 5 + 2 = 2$, and MOD 13 gives 2. ✓ <br> $2 \times 5 + 25 = 35$, and MOD 13 gives 9. ✓ <br> Answer: $0$ ✓ | 3 | M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | Answer: $20$ ✓ | 1 | B1 | Final answer $20$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (e) | S to A, T to B, A to I, C to K, K to S. ✓ <br> Answer: $\texttt{ABIKS}$ ✓ | 2 | M1 A1 | Final answer $\texttt{ABIKS}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Original: $120 \times 4 = 480$ bits. ✓ <br> Encoded: $6 \times (4 + 4) = 48$ bits. ✓ <br> Answer: $432$ ✓ | 3 | M1 M1 A1 | Final answer $432$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | $0 \times 5 + 26 = 26$, and MOD 11 gives 4. ✓ <br> $4 \times 5 + 5 = 25$, and MOD 11 gives 3. ✓ <br> Answer: $6$ ✓ | 3 | M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Write out each letter the number of times given. ✓ <br> Answer: $\texttt{RRRRRRGGGGGGGRRRRRRBBBBBBBRRRRRRBBB}$ ✓ | 2 | M1 A1 | Final answer $\texttt{RRRRRRGGGGGGGRRRRRRBBBBBBBRRRRRRBBB}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | Saved: $130 - 26 = 104$ MB. ✓ <br> Answer: $80$ ✓ | 2 | M1 A1 | Final answer $80$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Original: $64 \times 3 = 192$ bits. ✓ <br> Encoded: $7 \times (5 + 3) = 56$ bits. ✓ <br> Answer: $136$ ✓ | 3 | M1 M1 A1 | Final answer $136$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Answer: $38$ ✓ | 1 | B1 | Final answer $38$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Write out each letter the number of times given. ✓ <br> Answer: $\texttt{BBBBWWBBBBBWWW}$ ✓ | 2 | M1 A1 | Final answer $\texttt{BBBBWWBBBBBWWW}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | They add up to 73. ✓ <br> Answer: $4$ ✓ | 2 | M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (e) | Answer: $4$ ✓ | 1 | B1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Saved: $200 - 20 = 180$ MB. ✓ <br> Answer: $90$ ✓ | 2 | M1 A1 | Final answer $90$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Write out each letter the number of times given. ✓ <br> Answer: $\texttt{WWWWWWWBBBBWWWWWBBBB}$ ✓ | 2 | M1 A1 | Final answer $\texttt{WWWWWWWBBBBWWWWWBBBB}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Answer: $64$ ✓ | 1 | B1 | Final answer $64$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Each run needs $5 + 3 = 8$ bits. ✓ <br> Answer: $80$ ✓ | 2 | M1 A1 | Final answer $80$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (e) | G to C, S to O, H to D, I to E. ✓ <br> Answer: $\texttt{CODE}$ ✓ | 2 | M1 A1 | Final answer $\texttt{CODE}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Passwords should be stored as hashes, because hashing is one-way ✓ <br> A salt makes equal passwords give different hashes ✓ <br> Asymmetric encryption lets the customer and shop agree a key without sharing a secret first ✓ <br> Symmetric encryption is then used for the payment data because it is faster ✓ <br> A digital certificate shows the customer that the public key belongs to the shop ✓ <br> Digital signatures show that a message is genuine and has not been altered ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
