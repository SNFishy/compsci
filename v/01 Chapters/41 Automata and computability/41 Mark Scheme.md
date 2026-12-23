---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 41
page: "markscheme"
paper: "CH41"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 41"]]})
```

> [!tabs]
> [[41 Source Notes|Source]] [[41 Simple Notes|Simple]] [[41 Derivations|Proofs]] [[41 Flashcards|Flashcards]] [[41 Practice Questions|Questions]] [[41 Exam Paper|Paper]] **Mark scheme** [[41 Definitions|Defs]] [[41 Equations|Eqns]] [[40 Exam Paper|◀ 40]] [[42 Exam Paper|42 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/41 Automata and computability/41 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH41", "where": "ms", "marks": 62})
```

> [!ms] CH41 Mark Scheme · Chapter 41: Automata and computability
> Maximum mark **62**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | After 0: {B, C}. ✓ <br> After 011: {B}. ✓ <br> Answer: $\texttt{B}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{B}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | On bit b, state r goes to (2r + b) mod 11. ✓ <br> Correct method shown ✓ <br> Answer: $\texttt{0,\ 1,\ 2,\ 5,\ 10,\ 10,\ 9,\ 7}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 1,\ 2,\ 5,\ 10,\ 10,\ 9,\ 7}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | Examples that fit: 00000, 00001, 00010, 00100 and so on. ✓ <br> Answer: $13$ ✓ | 2 | M1 A1 | Final answer $13$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | Read 1: go to 1. ✓ <br> Read 1: go to 2. ✓ <br> Answer: $\texttt{0,\ 1,\ 1,\ 1,\ 2,\ 2}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 1,\ 1,\ 1,\ 2,\ 2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Check: 10000110 is 134 in decimal. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | From each set, collect the moves on 0 and on 1. ✓ <br> Sets reached: {A}; {C}; the empty set. ✓ <br> Correct method shown ✓ <br> Answer: $3$ ✓ | 4 | M1 M1 M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | After 01: {B, C}. ✓ <br> After 01000: {B, C}. ✓ <br> Answer: $\texttt{B,\ C}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{B,\ C}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | Examples that fit: 0000, 0010, 0100, 0110 and so on. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Check: 11010 is 26 in decimal. ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | From each set, collect the moves on 0 and on 1. ✓ <br> Sets reached: {A}; {A, C}; {B}; {A, B, C}; the empty set; {A, B}. ✓ <br> Correct method shown ✓ <br> Answer: $6$ ✓ | 4 | M1 M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | After 10: {A, C}. ✓ <br> After 1001: {A, C}. ✓ <br> Answer: $\texttt{A,\ C}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{A,\ C}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | Examples that fit: 00000, 00010, 00100, 00110 and so on. ✓ <br> Answer: $16$ ✓ | 2 | M1 A1 | Final answer $16$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Examples that fit: 0011, 0101, 0110, 1001 and so on. ✓ <br> Answer: $6$ ✓ | 2 | M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Check: 1011000 is 88 in decimal. ✓ <br> Answer: $4$ ✓ | 2 | M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | After 10: {B}. ✓ <br> After 10111: {B}. ✓ <br> Answer: $\texttt{B}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{B}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | From each set, collect the moves on 0 and on 1. ✓ <br> Sets reached: {A}; the empty set; {A, C}; {A, B, C}. ✓ <br> Correct method shown ✓ <br> Answer: $4$ ✓ | 4 | M1 M1 M1 A1 | Final answer $4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | After 1: {C}. ✓ <br> After 111: {A, C}. ✓ <br> Answer: $\texttt{A,\ C}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{A,\ C}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Examples that fit: 000, 001, 010, 100 and so on. ✓ <br> Answer: $5$ ✓ | 2 | M1 A1 | Final answer $5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | From each set, collect the moves on 0 and on 1. ✓ <br> Sets reached: {A}; {C}; the empty set; {B, C}; {A, B, C}; {A, B}; {A, C}; {B}. ✓ <br> Correct method shown ✓ <br> Answer: $8$ ✓ | 4 | M1 M1 M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | After 11: {A, B, C}. ✓ <br> After 11010: {A, B, C}. ✓ <br> Answer: $\texttt{A,\ B,\ C}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{A,\ B,\ C}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | the claim amounts to solving the halting problem ✓ <br> suppose the tool exists and build a program that asks the tool about itself and does the opposite ✓ <br> whatever the tool predicts is wrong for this program, so no such tool exists ✓ <br> Rice's theorem extends this to every non-trivial property of what programs compute ✓ <br> a real tool can be correct for some programs and answer don't know for the rest ✓ <br> or it can allow false alarms or missed cases, use time limits, or restrict the language ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
