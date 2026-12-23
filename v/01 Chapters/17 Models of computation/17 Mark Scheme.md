---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 17
page: "markscheme"
paper: "CH17"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 17"]]})
```

> [!tabs]
> [[17 Source Notes|Source]] [[17 Simple Notes|Simple]] [[17 Derivations|Proofs]] [[17 Flashcards|Flashcards]] [[17 Practice Questions|Questions]] [[17 Exam Paper|Paper]] **Mark scheme** [[17 Definitions|Defs]] [[17 Equations|Eqns]] [[16 Exam Paper|◀ 16]] [[18 Exam Paper|18 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/17 Models of computation/17 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH17", "where": "ms", "marks": 59})
```

> [!ms] CH17 Mark Scheme · Chapter 17: Models of computation
> Maximum mark **59**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The matching strings are xy, xxxx. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | S0 reads 1: output 0, go to S2. ✓ <br> S2 reads 0: output 0, go to S2. ✓ <br> Answer: $\texttt{0010100}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0010100}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | S0 reads 1: write 0, move right, go to S0. ✓ <br> S0 reads 0: write 1, move right, go to S0. ✓ <br> S0 reads B: write 0, move right, go to Halt. ✓ <br> Answer: $\texttt{00110}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{00110}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | Answer: $35$ ✓ | 1 | B1 | Final answer $35$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | S0 reads 0: output 0, go to S0. ✓ <br> S1 reads 1: output 0, go to S0. ✓ <br> Answer: $\texttt{0000010}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0000010}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | The matching strings are xxxy. ✓ <br> Answer: $1$ ✓ | 2 | M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | S0 reads 0: go to S2. ✓ <br> S0 reads 1: go to S0. ✓ <br> Answer: $\texttt{S0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{S0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | There are 2 choices for each of the 5 positions. ✓ <br> Answer: $32$ ✓ | 2 | M1 A1 | Final answer $32$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | The matching strings are 0001, 01. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | S0 reads 1: write 0, move right, go to S1. ✓ <br> S1 reads 1: write 1, move right, go to S0. ✓ <br> S0 reads B: write 0, move right, go to Halt. ✓ <br> Answer: $\texttt{1101010}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{1101010}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | There are 3 choices for each of the 4 positions. ✓ <br> Answer: $81$ ✓ | 2 | M1 A1 | Final answer $81$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | S0 reads 0: go to S0. ✓ <br> S1 reads 0: go to S1. ✓ <br> Answer: $\texttt{S1}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{S1}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | There are 4 choices for each of the 3 positions. ✓ <br> Answer: $64$ ✓ | 2 | M1 A1 | Final answer $64$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | S0 reads 0: output 1, go to S0. ✓ <br> S0 reads 1: output 0, go to S1. ✓ <br> Answer: $\texttt{1111110}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{1111110}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | S1 reads 1: write 1, move right, go to S0. ✓ <br> S1 reads B: write 1, move right, go to Halt. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{1111}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{1111}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | The matching strings are xx. ✓ <br> Answer: $1$ ✓ | 2 | M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | The matching strings are ab. ✓ <br> Answer: $1$ ✓ | 2 | M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | S0 reads 0: output 0, go to S1. ✓ <br> S1 reads 0: output 0, go to S1. ✓ <br> Answer: $\texttt{11010}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{11010}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | S2 reads 0: go to S0. ✓ <br> S2 reads 1: go to S0. ✓ <br> Answer: $\texttt{S0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{S0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Answer: $30$ ✓ | 1 | B1 | Final answer $30$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (e) | The matching strings are xyx, xyyx. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | a finite state machine has a fixed number of states and no other memory ✓ <br> it accepts exactly the regular languages, which regular expressions describe ✓ <br> BNF describes context-free languages, which include nested structures such as brackets ✓ <br> a Turing machine has an infinite tape that it can read and write, so its memory is unlimited ✓ <br> a Turing machine can compute anything that is computable ✓ <br> some problems, such as the halting problem, cannot be solved even by a Turing machine ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
