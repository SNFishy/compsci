---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 32
page: "markscheme"
paper: "CH32"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 32"]]})
```

> [!tabs]
> [[32 Source Notes|Source]] [[32 Simple Notes|Simple]] [[32 Derivations|Proofs]] [[32 Flashcards|Flashcards]] [[32 Practice Questions|Questions]] [[32 Exam Paper|Paper]] **Mark scheme** [[32 Definitions|Defs]] [[32 Equations|Eqns]] [[31 Exam Paper|◀ 31]] [[33 Exam Paper|33 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/32 Processes and system calls/32 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH32", "where": "ms", "marks": 59})
```

> [!ms] CH32 Mark Scheme · Chapter 32: Processes and system calls
> Maximum mark **59**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Without buffering: 24000 x 250 ns = 6 ms. ✓ <br> With buffering there are 2400 calls (counted as an average), which cost 0.6 ms. ✓ <br> Answer: $5.4\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $5.4\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Count the processes that reach the print. ✓ <br> Correct method shown ✓ <br> Answer: $8$ ✓ | 3 | M1 M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | Divide: 852741 / 4096 = 208.1887. ✓ <br> Answer: $209$ ✓ | 2 | M1 A1 | Final answer $209$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | One period is 200 + 10 = 210 microseconds. ✓ <br> Answer: $4.762\text{ percent}$ ✓ | 2 | M1 A1 | Final answer $4.762\text{ percent}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Divide: 496753 / 16 = 31047.06. ✓ <br> Answer: $31{,}048$ ✓ | 2 | M1 A1 | Final answer $31{,}048$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Without buffering: 49000 x 200 ns = 9.8 ms. ✓ <br> With buffering there are 245 calls (counted as an average), which cost 0.049 ms. ✓ <br> Answer: $9.751\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $9.751\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | The child calculates 6 + 5 + 3 = 14. ✓ <br> The parent waits for the child to end and then calculates 6 + 8 + 3 = 17. ✓ <br> Answer: $\texttt{14,\ 17}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{14,\ 17}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | Count the processes that reach the print. ✓ <br> Correct method shown ✓ <br> Answer: $4$ ✓ | 3 | M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | 2500 x 2 = 5000 microseconds per second. ✓ <br> Answer: $5\text{ ms}$ ✓ | 2 | M1 A1 | Final answer $5\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Divide: 537249 / 1024 = 524.6572. ✓ <br> Answer: $525$ ✓ | 2 | M1 A1 | Final answer $525$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | The child calculates 3 - 7 + 9 = 5. ✓ <br> The parent waits for the child to end and then calculates 3 + 5 + 9 = 17. ✓ <br> Answer: $\texttt{5,\ 17}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{5,\ 17}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | The exit codes are 4, 6, 8, 10. ✓ <br> The parent collects each code once, in any order. ✓ <br> Answer: $28$ ✓ | 3 | M1 M1 A1 | Final answer $28$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | One period is 2000 + 1 = 2001 microseconds. ✓ <br> Answer: $0.04998\text{ percent}$ ✓ | 2 | M1 A1 | Final answer $0.04998\text{ percent}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | The child calculates 15 + 3 + 1 = 19. ✓ <br> The parent waits for the child to end and then calculates 15 + 2 + 1 = 18. ✓ <br> Answer: $\texttt{19,\ 18}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{19,\ 18}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Without buffering: 21000 x 100 ns = 2.1 ms. ✓ <br> With buffering there are 1050 calls (counted as an average), which cost 0.105 ms. ✓ <br> Answer: $1.995\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $1.995\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Count all the processes first. ✓ <br> The loop gives 16 processes. Each one then forks: the parent goes straight to the print and the child becomes 2^2 = 4 processes. The total is 16 x (1 + 4) = 80. ✓ <br> Answer: $79$ ✓ | 3 | M1 M1 A1 | Final answer $79$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | The child calculates 15 + 6 + 9 = 30. ✓ <br> The parent waits for the child to end and then calculates 15 + 2 + 9 = 26. ✓ <br> Answer: $\texttt{30,\ 26}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{30,\ 26}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Count all the processes first. ✓ <br> The loop gives 8 processes. Each one then forks: the parent goes straight to the print and the child becomes 2^3 = 8 processes. The total is 8 x (1 + 8) = 72. ✓ <br> Answer: $71$ ✓ | 3 | M1 M1 A1 | Final answer $71$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Without buffering: 45000 x 150 ns = 6.75 ms. ✓ <br> With buffering there are 225 calls (counted as an average), which cost 0.03375 ms. ✓ <br> Answer: $6.716\text{ ms}$ ✓ | 3 | M1 M1 A1 | Final answer $6.716\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | 500 x 4 = 2000 microseconds per second. ✓ <br> Answer: $2\text{ ms}$ ✓ | 2 | M1 A1 | Final answer $2\text{ ms}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | The CPU has a user mode and a kernel mode, and privileged instructions fail in user mode ✓ <br> Programs can enter the kernel only through traps at fixed entry points ✓ <br> The kernel checks the arguments and permissions of each system call ✓ <br> A timer interrupt returns control to the kernel, so a program in an endless loop can be pre-empted ✓ <br> Each process has its own address space, so it cannot read or change the memory of others ✓ <br> A program that breaks the rules causes a trap, and the kernel can end it with a signal ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
