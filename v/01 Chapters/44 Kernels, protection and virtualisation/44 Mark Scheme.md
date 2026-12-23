---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 44
page: "markscheme"
paper: "CH44"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 44"]]})
```

> [!tabs]
> [[44 Source Notes|Source]] [[44 Simple Notes|Simple]] [[44 Derivations|Proofs]] [[44 Flashcards|Flashcards]] [[44 Practice Questions|Questions]] [[44 Exam Paper|Paper]] **Mark scheme** [[44 Definitions|Defs]] [[44 Equations|Eqns]] [[43 Exam Paper|◀ 43]] [[45 Exam Paper|45 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/44 Kernels, protection and virtualisation/44 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH44", "where": "ms", "marks": 61})
```

> [!ms] CH44 Mark Scheme · Chapter 44: Kernels, protection and virtualisation
> Maximum mark **61**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The digit is 7, which is rwx. ✓ <br> Answer: yes ✓ | 2 | M1 A1 | Final answer $\text{yes}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | 0 is 000. ✓ <br> Answer: $\texttt{111111000}$ ✓ | 2 | M1 A1 | Final answer $\texttt{111111000}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | Umask: 000011011. Clear these bits. ✓ <br> Answer: $\texttt{644}$ ✓ | 2 | M1 A1 | Final answer $\texttt{644}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | Time per second: 80000 × 0.1 = 8000 microseconds. ✓ <br> Answer: $0.8$ ✓ | 2 | M1 A1 | Final answer $0.8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (e) | Each guest level needs a host walk (5) and then a read of the entry (1): 5 × 6 = 30. ✓ <br> The final guest physical address needs another host walk: 5. ✓ <br> Answer: $35$ ✓ | 3 | M1 M1 A1 | Final answer $35$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | The digit is 7, which is rwx. ✓ <br> Answer: yes ✓ | 2 | M1 A1 | Final answer $\text{yes}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Each guest level needs a host walk (2) and then a read of the entry (1): 4 × 3 = 12. ✓ <br> The final guest physical address needs another host walk: 2. ✓ <br> Answer: $14$ ✓ | 3 | M1 M1 A1 | Final answer $14$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | Others: --- = 0. ✓ <br> Answer: $\texttt{650}$ ✓ | 2 | M1 A1 | Final answer $\texttt{650}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | Umask: 000010010. Clear these bits. ✓ <br> Answer: $\texttt{755}$ ✓ | 2 | M1 A1 | Final answer $\texttt{755}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (e) | Time per second: 20000 × 0.2 = 4000 microseconds. ✓ <br> Answer: $0.4$ ✓ | 2 | M1 A1 | Final answer $0.4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Umask: 000011011. Clear these bits. ✓ <br> Answer: $\texttt{644}$ ✓ | 2 | M1 A1 | Final answer $\texttt{644}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Time per second: 50000 × 2 = 100000 microseconds. ✓ <br> Answer: $10$ ✓ | 2 | M1 A1 | Final answer $10$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | The digit is 7, which is rwx. ✓ <br> Answer: yes ✓ | 2 | M1 A1 | Final answer $\text{yes}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | Others: --- = 0. ✓ <br> Answer: $\texttt{750}$ ✓ | 2 | M1 A1 | Final answer $\texttt{750}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (e) | References in one walk: (3 + 1)(2 + 1) - 1 = 11. ✓ <br> One walk takes 11 × 80 = 880 ns. ✓ <br> Answer: $44\text{ ns}$ ✓ | 3 | M1 M1 A1 | Final answer $44\text{ ns}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Others: --- = 0. ✓ <br> Answer: $\texttt{560}$ ✓ | 2 | M1 A1 | Final answer $\texttt{560}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Time per second: 80000 × 0.5 = 40000 microseconds. ✓ <br> Answer: $4$ ✓ | 2 | M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | The digit is 4, which is r--. ✓ <br> Answer: no ✓ | 2 | M1 A1 | Final answer $\text{no}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Umask: 000110110. Clear these bits. ✓ <br> Answer: $\texttt{711}$ ✓ | 2 | M1 A1 | Final answer $\texttt{711}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (e) | References in one walk: (2 + 1)(3 + 1) - 1 = 11. ✓ <br> One walk takes 11 × 50 = 550 ns. ✓ <br> Answer: $27.5\text{ ns}$ ✓ | 3 | M1 M1 A1 | Final answer $27.5\text{ ns}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | The digit is 5, which is r-x. ✓ <br> Answer: no ✓ | 2 | M1 A1 | Final answer $\text{no}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Before: 10000 × 1 = 10000 microseconds per second, or 1%. ✓ <br> Answer: $0.25$ ✓ | 2 | M1 A1 | Final answer $0.25$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Umask: 000011011. Clear these bits. ✓ <br> Answer: $\texttt{644}$ ✓ | 2 | M1 A1 | Final answer $\texttt{644}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | References in one walk: (2 + 1)(5 + 1) - 1 = 17. ✓ <br> One walk takes 17 × 100 = 1700 ns. ✓ <br> Answer: $34\text{ ns}$ ✓ | 3 | M1 M1 A1 | Final answer $34\text{ ns}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (e) | Others: r-x = 5. ✓ <br> Answer: $\texttt{445}$ ✓ | 2 | M1 A1 | Final answer $\texttt{445}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | ordinary processes share the file system and kernel, so isolation is weak without extra limits ✓ <br> containers add namespaces and control groups, which restrict what the code can see and use ✓ <br> containers start quickly and use little memory, so many fit on one server ✓ <br> however, all containers share one kernel, so a kernel bug could let hostile code escape ✓ <br> virtual machines give each customer a separate kernel behind a narrow interface, so isolation is stronger at a higher cost ✓ <br> for untrusted code, small virtual machines, or containers inside virtual machines, are the best balance, with least privilege applied as well ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
