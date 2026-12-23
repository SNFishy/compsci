---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 45
page: "markscheme"
paper: "CH45"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 45"]]})
```

> [!tabs]
> [[45 Source Notes|Source]] [[45 Simple Notes|Simple]] [[45 Derivations|Proofs]] [[45 Flashcards|Flashcards]] [[45 Practice Questions|Questions]] [[45 Exam Paper|Paper]] **Mark scheme** [[45 Definitions|Defs]] [[45 Equations|Eqns]] [[44 Exam Paper|◀ 44]] [[46 Exam Paper|46 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/45 Cryptography and network security/45 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH45", "where": "ms", "marks": 57})
```

> [!ms] CH45 Mark Scheme · Chapter 45: Cryptography and network security
> Maximum mark **57**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | For collisions the birthday bound gives half the digest length. For a preimage, every try matches with probability $1/2^n$. ✓ <br> Answer: $48$ ✓ | 2 | M1 A1 | Final answer $48$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | $m = c^d \bmod n = 4^{59} \bmod 133$. ✓ <br> Square and multiply, reducing each time: 4, 64, 25, 93, 16, 93. ✓ <br> Answer: $93$ ✓ | 3 | M1 M1 A1 | Final answer $93$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | $\varphi(n)$ = 4 × 22 = 88. ✓ <br> Find d so that 13d leaves remainder 1 on division by 88. ✓ <br> Answer: $61$ ✓ | 3 | M1 M1 A1 | Final answer $61$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | XOR with the key again to undo the encryption. ✓ <br> Answer: $\texttt{00100000}$ ✓ | 2 | M1 A1 | Final answer $\texttt{00100000}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Square and multiply: 3, 8. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Average number of tries: $2^{39}$ = 549755813888. ✓ <br> Answer: $5498\text{ s}$ ✓ | 2 | M1 A1 | Final answer $5498\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | XOR with the key again to undo the encryption. ✓ <br> Answer: $\texttt{10110000}$ ✓ | 2 | M1 A1 | Final answer $\texttt{10110000}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | Each pair of people needs one key. ✓ <br> Answer: $1{,}431$ ✓ | 2 | M1 A1 | Final answer $1{,}431$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (e) | $c = m^e \bmod n = 204^{7} \bmod 299$. ✓ <br> Square and multiply, reducing each time: 204, 157, 113. ✓ <br> Answer: $113$ ✓ | 3 | M1 M1 A1 | Final answer $113$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | $K = B^a \bmod p = 6^{9} \bmod 17$. ✓ <br> Square and multiply: 6, 2, 4, 11. ✓ <br> Answer: $11$ ✓ | 3 | M1 M1 A1 | Final answer $11$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | XOR with the key again to undo the encryption. ✓ <br> Answer: $\texttt{00000001}$ ✓ | 2 | M1 A1 | Final answer $\texttt{00000001}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | $m = c^d \bmod n = 108^{275} \bmod 551$. ✓ <br> Square and multiply, reducing each time: 108, 93, 384, 339, 193, 332, 24, 496, 508. ✓ <br> Answer: $508$ ✓ | 3 | M1 M1 A1 | Final answer $508$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | Average number of tries: $2^{43}$ = 8796093022208. ✓ <br> Answer: $87960.9\text{ s}$ ✓ | 2 | M1 A1 | Final answer $87960.9\text{ s}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Each new person needs a key with each of the 8 others: 2 × 8 = 16. ✓ <br> The new people also need keys between themselves: 2 × 1 / 2 = 1. ✓ <br> Answer: $17$ ✓ | 3 | M1 M1 A1 | Final answer $17$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | $m = c^d \bmod n = 61^{13} \bmod 253$. ✓ <br> Square and multiply, reducing each time: 61, 40, 82, 51. ✓ <br> Answer: $51$ ✓ | 3 | M1 M1 A1 | Final answer $51$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | XOR with the key again to undo the encryption. ✓ <br> Answer: $\texttt{11010111}$ ✓ | 2 | M1 A1 | Final answer $\texttt{11010111}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | For collisions the birthday bound gives half the digest length. For a preimage, every try matches with probability $1/2^n$. ✓ <br> Answer: $224$ ✓ | 2 | M1 A1 | Final answer $224$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Each pair of people needs one key. ✓ <br> Answer: $66$ ✓ | 2 | M1 A1 | Final answer $66$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | $K = B^a \bmod p = 10^{6} \bmod 11$. ✓ <br> Square and multiply: 10, 10, 1. ✓ <br> Answer: $1$ ✓ | 3 | M1 M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | For collisions the birthday bound gives half the digest length. For a preimage, every try matches with probability $1/2^n$. ✓ <br> Answer: $256$ ✓ | 2 | M1 A1 | Final answer $256$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | $m = c^d \bmod n = 89^{55} \bmod 221$. ✓ <br> Square and multiply, reducing each time: 89, 200, 220, 89, 200, 132. ✓ <br> Answer: $132$ ✓ | 3 | M1 M1 A1 | Final answer $132$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | a Diffie-Hellman exchange gives both sides a fresh shared secret that an eavesdropper cannot find ✓ <br> the certificate and signature prove that the server is the named bank, which stops a man in the middle ✓ <br> symmetric authenticated encryption keeps the data private and detects changes ✓ <br> the network can still see the addresses, the timing and the amount of traffic ✓ <br> TLS does not help if the customer is tricked into visiting a fake site with a similar name ✓ <br> it does not protect against malware on the device or a weak or reused password, so other defences are needed ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
