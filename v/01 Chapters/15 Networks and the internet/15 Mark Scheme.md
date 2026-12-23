---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 15
page: "markscheme"
paper: "CH15"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 15"]]})
```

> [!tabs]
> [[15 Source Notes|Source]] [[15 Simple Notes|Simple]] [[15 Derivations|Proofs]] [[15 Flashcards|Flashcards]] [[15 Practice Questions|Questions]] [[15 Exam Paper|Paper]] **Mark scheme** [[15 Definitions|Defs]] [[15 Equations|Eqns]] [[14 Exam Paper|◀ 14]] [[16 Exam Paper|16 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/15 Networks and the internet/15 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH15", "where": "ms", "marks": 58})
```

> [!ms] CH15 Mark Scheme · Chapter 15: Networks and the internet
> Maximum mark **58**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | $\log_2 64 = 6$, so each signal change carries 6 bits. ✓ <br> Answer: $7{,}200$ ✓ | 2 | M1 A1 | Final answer $7{,}200$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Sum of the shares: 1 ÷ 3 + 1.2 ÷ 1 = 1.5333. ✓ <br> PR(A) = 0.15 + 0.85 × 1.5333. ✓ <br> Answer: $1.453$ ✓ | 3 | M1 M1 A1 | Final answer $1.453$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | Number of packets: 45111 ÷ 500, rounded up, is 91. ✓ <br> Headers: 91 × 40 = 3640 bytes. ✓ <br> Answer: $48{,}751$ ✓ | 3 | M1 M1 A1 | Final answer $48{,}751$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | Time = 328 ÷ 100. ✓ <br> Answer: $3.28\text{ s}$ ✓ | 2 | M1 A1 | Final answer $3.28\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Do a bitwise AND of the address and the mask. A mask byte of 255 keeps the byte and 0 clears it. ✓ <br> Byte 4: 201 is 11001001 and 192 is 11000000. AND gives 11000000 = 192. ✓ <br> Answer: $\texttt{172.16.250.192}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{172.16.250.192}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Answer: $443$ ✓ | 1 | B1 | Final answer $443$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | Time = 168 ÷ 50. ✓ <br> Answer: $3.36\text{ s}$ ✓ | 2 | M1 A1 | Final answer $3.36\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | The network address is 10.159.45.64. ✓ <br> There are 6 host bits. Set them all to 1. ✓ <br> Answer: $\texttt{10.159.45.127}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{10.159.45.127}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (e) | Bits per signal change: 10000 ÷ 5000 = 2. ✓ <br> Answer: $4$ ✓ | 2 | M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Answer: $80$ ✓ | 1 | B1 | Final answer $80$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | There are 29 network bits, so 32 - 29 = 3 host bits. ✓ <br> $2^{3} = 8$ addresses in all. ✓ <br> Answer: $6$ ✓ | 3 | M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Time = 488 ÷ 25. ✓ <br> Answer: $19.52\text{ s}$ ✓ | 2 | M1 A1 | Final answer $19.52\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | Number of packets: 75456 ÷ 1460, rounded up, is 52. ✓ <br> Headers: 52 × 20 = 1040 bytes. ✓ <br> Answer: $76{,}496$ ✓ | 3 | M1 M1 A1 | Final answer $76{,}496$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (e) | $\log_2 32 = 5$, so each signal change carries 5 bits. ✓ <br> Answer: $25{,}000$ ✓ | 2 | M1 A1 | Final answer $25{,}000$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Answer: $110$ ✓ | 1 | B1 | Final answer $110$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Time = 240 ÷ 20. ✓ <br> Answer: $12\text{ s}$ ✓ | 2 | M1 A1 | Final answer $12\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | The network address is 10.44.124.56. ✓ <br> There are 3 host bits. Set them all to 1. ✓ <br> Answer: $\texttt{10.44.124.63}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{10.44.124.63}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | 25758 ÷ 1460 = 17.642. ✓ <br> Answer: $18$ ✓ | 2 | M1 A1 | Final answer $18$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (e) | $\log_2 64 = 6$, so each signal change carries 6 bits. ✓ <br> Answer: $15{,}000$ ✓ | 2 | M1 A1 | Final answer $15{,}000$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | 23076 ÷ 1400 = 16.483. ✓ <br> Answer: $17$ ✓ | 2 | M1 A1 | Final answer $17$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Do a bitwise AND of the address and the mask. A mask byte of 255 keeps the byte and 0 clears it. ✓ <br> Byte 4: 241 is 11110001 and 192 is 11000000. AND gives 11000000 = 192. ✓ <br> Answer: $\texttt{192.168.9.192}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{192.168.9.192}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | $\log_2 32 = 5$, so each signal change carries 5 bits. ✓ <br> Answer: $48{,}000$ ✓ | 2 | M1 A1 | Final answer $48{,}000$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Sum of the shares: 2 ÷ 5 + 1 ÷ 5 = 0.6000. ✓ <br> PR(A) = 0.15 + 0.85 × 0.6000. ✓ <br> Answer: $0.66$ ✓ | 3 | M1 M1 A1 | Final answer $0.66$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | client-server lets user accounts and access rights be managed centrally ✓ <br> files can be stored and backed up on the server ✓ <br> students can log on at any computer and reach their own files ✓ <br> a server and skilled staff cost more ✓ <br> if the server fails many users are affected, so a backup server may be needed ✓ <br> peer-to-peer is cheap and has no central point of failure but is hard to secure with this many users, so client-server is more suitable ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
