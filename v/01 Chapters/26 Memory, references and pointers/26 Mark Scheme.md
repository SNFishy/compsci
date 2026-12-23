---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 26
page: "markscheme"
paper: "CH26"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 26"]]})
```

> [!tabs]
> [[26 Source Notes|Source]] [[26 Simple Notes|Simple]] [[26 Derivations|Proofs]] [[26 Flashcards|Flashcards]] [[26 Practice Questions|Questions]] [[26 Exam Paper|Paper]] **Mark scheme** [[26 Definitions|Defs]] [[26 Equations|Eqns]] [[25 Exam Paper|◀ 25]] [[27 Exam Paper|27 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/26 Memory, references and pointers/26 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH26", "where": "ms", "marks": 61})
```

> [!ms] CH26 Mark Scheme · Chapter 26: Memory, references and pointers
> Maximum mark **61**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Items before it: 6 x 4 + 2 = 26. ✓ <br> That is 26 x 2 = 52 bytes. ✓ <br> Answer: $4{,}148$ ✓ | 3 | M1 M1 A1 | Final answer $4{,}148$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | The bytes in order are 86 DD 97 EB. ✓ <br> Answer: $\texttt{97}$ ✓ | 2 | M1 A1 | Final answer $\texttt{97}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | The offset is 6996 - 6864 = 132 bytes. ✓ <br> Answer: $33$ ✓ | 2 | M1 A1 | Final answer $33$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | Address 24 holds 48. ✓ <br> Answer: $48$ ✓ | 2 | M1 A1 | Final answer $48$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (e) | The 4-byte field starts at offset 0. ✓ <br> The 8-byte field starts at offset 8 after 4 bytes of padding. ✓ <br> The 4-byte field starts at offset 16. ✓ <br> Answer: $24$ ✓ | 4 | M1 M1 M1 A1 | Final answer $24$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Items before it: 2 x 6 + 4 = 16. ✓ <br> That is 16 x 4 = 64 bytes. ✓ <br> Answer: $5{,}352$ ✓ | 3 | M1 M1 A1 | Final answer $5{,}352$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Address 44 holds 32. ✓ <br> Answer: $32$ ✓ | 2 | M1 A1 | Final answer $32$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | Work out which names refer to the same object: plain assignment copies only the reference. ✓ <br> A method call or an item assignment changes the object, and every reference to it sees the change. ✓ <br> Answer: $\texttt{[{}[3,\ 12],\ [3,\ 12]]}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{[{}[3,\ 12],\ [3,\ 12]]}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | The item is 38 x 1 = 38 bytes after the start. ✓ <br> Answer: $3{,}678$ ✓ | 2 | M1 A1 | Final answer $3{,}678$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | On this machine the first byte is the most significant. ✓ <br> Answer: $\texttt{F2BDAC58}$ ✓ | 2 | M1 A1 | Final answer $\texttt{F2BDAC58}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Address 8 holds 20. ✓ <br> Answer: $20$ ✓ | 2 | M1 A1 | Final answer $20$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | The item is 35 x 4 = 140 bytes after the start. ✓ <br> Answer: $2{,}100$ ✓ | 2 | M1 A1 | Final answer $2{,}100$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | Work out which names refer to the same object: plain assignment copies only the reference. ✓ <br> A method call or an item assignment changes the object, and every reference to it sees the change. ✓ <br> Answer: $\texttt{[7]\ [15,\ 4,\ 11]}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{[7]\ [15,\ 4,\ 11]}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (e) | Address 20 holds 28. ✓ <br> Answer: $28$ ✓ | 2 | M1 A1 | Final answer $28$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Address 44 holds 24. ✓ <br> Answer: $24$ ✓ | 2 | M1 A1 | Final answer $24$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | The item is 48 x 4 = 192 bytes after the start. ✓ <br> Answer: $5{,}112$ ✓ | 2 | M1 A1 | Final answer $5{,}112$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Items before it: 6 x 11 + 1 = 67. ✓ <br> That is 67 x 2 = 134 bytes. ✓ <br> Answer: $8{,}838$ ✓ | 3 | M1 M1 A1 | Final answer $8{,}838$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | At the start of the call p refers to the same list as x. ✓ <br> += changes the caller's list in place, and p = [15] only rebinds the local name. ✓ <br> Answer: $\texttt{[2,\ 9,\ 17]}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{[2,\ 9,\ 17]}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Items before it: 1 x 11 + 3 = 14. ✓ <br> That is 14 x 2 = 28 bytes. ✓ <br> Answer: $1{,}900$ ✓ | 3 | M1 M1 A1 | Final answer $1{,}900$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | The offset is 2160 - 1984 = 176 bytes. ✓ <br> Answer: $22$ ✓ | 2 | M1 A1 | Final answer $22$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | The 4-byte field starts at offset 4 after 3 bytes of padding. ✓ <br> The fields end at 10. Rounding up to a multiple of 4 gives 12 bytes. ✓ <br> Correct method shown ✓ <br> Answer: $5$ ✓ | 4 | M1 M1 M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Address 60 holds 56. ✓ <br> Answer: $56$ ✓ | 2 | M1 A1 | Final answer $56$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Every object is on the heap and names hold references to it ✓ <br> Each object has a count of the references to it ✓ <br> The object is freed as soon as its count reaches zero ✓ <br> A garbage collector finds groups of objects in cycles that cannot be reached ✓ <br> This prevents most leaks and use-after-free bugs that occur when programmers free memory by hand ✓ <br> It costs time and memory for the counts and the collector, so manual management can be faster and more predictable ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
