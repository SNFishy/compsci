---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 36
page: "markscheme"
paper: "CH36"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 36"]]})
```

> [!tabs]
> [[36 Source Notes|Source]] [[36 Simple Notes|Simple]] [[36 Derivations|Proofs]] [[36 Flashcards|Flashcards]] [[36 Practice Questions|Questions]] [[36 Exam Paper|Paper]] **Mark scheme** [[36 Definitions|Defs]] [[36 Equations|Eqns]] [[35 Exam Paper|◀ 35]] [[37 Exam Paper|37 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/36 File systems and storage/36 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH36", "where": "ms", "marks": 60})
```

> [!ms] CH36 Mark Scheme · Chapter 36: File systems and storage
> Maximum mark **60**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Apply the rule at each step to choose the next request. ✓ <br> Answer: $\texttt{38,\ 16,\ 106,\ 108,\ 133,\ 151}$ ✓ | 2 | M1 A1 | Final answer $\texttt{38,\ 16,\ 106,\ 108,\ 133,\ 151}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | The entry for 2 is 6. ✓ <br> Answer: $\texttt{17,\ 16,\ 10,\ 2,\ 6}$ ✓ | 2 | M1 A1 | Final answer $\texttt{17,\ 16,\ 10,\ 2,\ 6}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | `11101110` XOR `10101111` = `01000001`. ✓ <br> Answer: $\texttt{01000010}$ ✓ | 2 | M1 A1 | Final answer $\texttt{01000010}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | One revolution takes 60000 / 12000 = 5 ms, so the average rotational delay is 2.5 ms. ✓ <br> Transfer: 1000000 / 200000000 s = 5 ms. ✓ <br> Answer: $10.5\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $10.5\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (e) | $u = 0.5$. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Block number within the file: 2224736024 // 4096 = 543148. ✓ <br> Blocks 0 to 9 are direct, 10 to 1033 are single indirect, and later ones are double indirect. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Written to flash: 500 + 50 = 550 GB. ✓ <br> Answer: $1.1$ ✓ | 2 | M1 A1 | Final answer $1.1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | Pointers per block: 1024 / 4 = 256. ✓ <br> Single indirect: 256 blocks. ✓ <br> Answer: $268$ ✓ | 3 | M1 M1 A1 | Final answer $268$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | One revolution takes 60000 / 10000 = 6 ms, so the average rotational delay is 3 ms. ✓ <br> Transfer: 8000 / 250000000 s = 0.032 ms. ✓ <br> Answer: $8.032\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $8.032\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Order of service: 106, 95, 76, 52, 14, 172. ✓ <br> Moves: 5 + 11 + 19 + 24 + 38 + 158. ✓ <br> Answer: $255$ ✓ | 3 | M1 M1 A1 | Final answer $255$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | One revolution takes 60000 / 15000 = 4 ms, so the average rotational delay is 2 ms. ✓ <br> Transfer: 500000 / 100000000 s = 5 ms. ✓ <br> Answer: $16\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $16\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | The entry for 2 is 23. ✓ <br> Answer: $\texttt{13,\ 5,\ 2,\ 23}$ ✓ | 2 | M1 A1 | Final answer $\texttt{13,\ 5,\ 2,\ 23}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | Written to flash: 500 + 600 = 1100 GB. ✓ <br> Answer: $2.2$ ✓ | 2 | M1 A1 | Final answer $2.2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | One revolution takes 60000 / 15000 = 4 ms, so the average rotational delay is 2 ms. ✓ <br> Transfer: 1000000 / 100000000 s = 10 ms. ✓ <br> Answer: $21\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $21\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Block number within the file: 29090505 // 1024 = 28408. ✓ <br> Blocks 0 to 9 are direct, 10 to 265 are single indirect, and later ones are double indirect. ✓ <br> Answer: $3$ ✓ | 3 | M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Data disks: 5. ✓ <br> Answer: $60$ ✓ | 2 | M1 A1 | Final answer $60$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Pointers per block: 1024 / 4 = 256. ✓ <br> Single indirect: 256 blocks. ✓ <br> Answer: $264$ ✓ | 3 | M1 M1 A1 | Final answer $264$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Data disks: 11. ✓ <br> Answer: $22$ ✓ | 2 | M1 A1 | Final answer $22$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | `101000` XOR `011111` = `110111`. ✓ <br> Answer: $\texttt{000110}$ ✓ | 2 | M1 A1 | Final answer $\texttt{000110}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | The entry for 8 is 19. ✓ <br> Answer: $\texttt{11,\ 2,\ 3,\ 12,\ 8,\ 19}$ ✓ | 2 | M1 A1 | Final answer $\texttt{11,\ 2,\ 3,\ 12,\ 8,\ 19}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Pointers per block: 1024 / 8 = 128. ✓ <br> Single indirect: 128 blocks. ✓ <br> Answer: $134$ ✓ | 3 | M1 M1 A1 | Final answer $134$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (e) | Written to flash: 400 + 600 = 1000 GB. ✓ <br> Answer: $2.5$ ✓ | 2 | M1 A1 | Final answer $2.5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | RAID 0 is fastest and uses all the capacity but loses everything if one disk fails ✓ <br> so RAID 0 is unsuitable for data that matters ✓ <br> RAID 5 survives one failure and gives N minus 1 disks of capacity ✓ <br> but each small write costs four disk operations in RAID 5 ✓ <br> RAID 1 survives a failure and needs only two writes per small write, at the cost of half the capacity ✓ <br> RAID 1 is therefore the best fit, and backups are still needed whichever level is chosen ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
