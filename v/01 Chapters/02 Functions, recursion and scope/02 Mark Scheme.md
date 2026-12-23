---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 2
page: "markscheme"
paper: "CH02"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 2"]]})
```

> [!tabs]
> [[02 Source Notes|Source]] [[02 Simple Notes|Simple]] [[02 Derivations|Proofs]] [[02 Flashcards|Flashcards]] [[02 Practice Questions|Questions]] [[02 Exam Paper|Paper]] **Mark scheme** [[02 Definitions|Defs]] [[02 Equations|Eqns]] [[01 Exam Paper|◀ 1]] [[03 Exam Paper|3 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/02 Functions, recursion and scope/02 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH02", "where": "ms", "marks": 59})
```

> [!ms] CH02 Mark Scheme · Chapter 2: Functions, recursion and scope
> Maximum mark **59**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | t(3) = 2 + 2 + 3 = 7. ✓ <br> t(5) = 12 + 2 + 3 = 17. ✓ <br> Correct method shown ✓ <br> Answer: $27$ ✓ | 4 | M1 M1 M1 A1 | Final answer $27$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | x is passed by value, so a stays at 2. ✓ <br> y is passed by reference, so b changes to 57. ✓ <br> Answer: $\texttt{2,\ 57}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{2,\ 57}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | The calls are g(8, 5), g(16, 2), g(32, 1), g(64, 0). ✓ <br> The last call is the base case, and the results are then passed back up. ✓ <br> Answer: $40$ ✓ | 3 | M1 M1 A1 | Final answer $40$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | The running value starts at 0, and each step adds 4 times the next item. ✓ <br> That is $4 \times 24$. ✓ <br> Answer: $96$ ✓ | 3 | M1 M1 A1 | Final answer $96$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | The calls stop when the argument is 0 or less. ✓ <br> Answer: $40$ ✓ | 2 | M1 A1 | Final answer $40$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | x is passed by reference, so a changes to 16. ✓ <br> y is passed by reference, so b changes to 32. ✓ <br> Answer: $\texttt{16,\ 32}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{16,\ 32}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | f(1) = 2. ✓ <br> f(3) = 14. ✓ <br> Answer: $41$ ✓ | 3 | M1 M1 A1 | Final answer $41$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Inside f, x becomes $2 \times 2 = 4$ and the function returns $4 + 1 = 5$. ✓ <br> That x is local, so the main program's x is still 19. ✓ <br> Answer: $\texttt{19,\ 5}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{19,\ 5}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | x is passed by value, so a stays at 3. ✓ <br> y is passed by reference, so b changes to 39. ✓ <br> Answer: $\texttt{3,\ 39}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{3,\ 39}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | $g(7) = 52$. ✓ <br> Answer: $112$ ✓ | 2 | M1 A1 | Final answer $112$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | The calls are g(28, 23), g(23, 5), g(5, 3), g(3, 2), g(2, 1), g(1, 0). ✓ <br> The last call is the base case, and the results are then passed back up. ✓ <br> Answer: $1$ ✓ | 3 | M1 M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Inside f, x becomes $5 \times 3 = 15$ and the function returns $15 + 2 = 17$. ✓ <br> `global x` means the main program's x is changed. ✓ <br> Answer: $\texttt{15,\ 17}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{15,\ 17}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | The calls are g(48, 37), g(37, 11), g(11, 4), g(4, 3), g(3, 1), g(1, 0). ✓ <br> The last call is the base case, and the results are then passed back up. ✓ <br> Answer: $1$ ✓ | 3 | M1 M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | The calls stop when the argument is 0 or less. ✓ <br> Answer: $3$ ✓ | 2 | M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | filter keeps []. ✓ <br> map gives []. ✓ <br> Answer: $0$ ✓ | 3 | M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | f(1) = -2. ✓ <br> f(3) = -42. ✓ <br> Answer: $-170$ ✓ | 3 | M1 M1 A1 | Final answer $-170$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | x is passed by value, so a stays at 2. ✓ <br> y is passed by reference, so b changes to 28. ✓ <br> Answer: $\texttt{2,\ 28}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{2,\ 28}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Inside f, x becomes $2 \times 3 = 6$ and the function returns $6 + 1 = 7$. ✓ <br> `global x` means the main program's x is changed. ✓ <br> Answer: $\texttt{6,\ 7}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{6,\ 7}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | $g(1) = -8$. ✓ <br> Answer: $-45$ ✓ | 2 | M1 A1 | Final answer $-45$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | The structure is recursive, as each folder contains smaller folders, so recursion matches it naturally ✓ <br> The recursive code is shorter and easier to read ✓ <br> An iterative version would need its own stack to remember folders still to visit ✓ <br> Each recursive call uses a stack frame, so very deep nesting could cause a stack overflow ✓ <br> Overall recursion is suitable because folders are rarely nested deeply enough for this to matter ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
