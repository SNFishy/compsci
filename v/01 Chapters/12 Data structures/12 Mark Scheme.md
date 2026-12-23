---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 12
page: "markscheme"
paper: "CH12"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 12"]]})
```

> [!tabs]
> [[12 Source Notes|Source]] [[12 Simple Notes|Simple]] [[12 Derivations|Proofs]] [[12 Flashcards|Flashcards]] [[12 Practice Questions|Questions]] [[12 Exam Paper|Paper]] **Mark scheme** [[12 Definitions|Defs]] [[12 Equations|Eqns]] [[11 Exam Paper|◀ 11]] [[13 Exam Paper|13 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/12 Data structures/12 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH12", "where": "ms", "marks": 60})
```

> [!ms] CH12 Mark Scheme · Chapter 12: Data structures
> Maximum mark **60**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Multiply matching components: $1 \times 0 = 0$, $-4 \times (-2) = 8$, $1 \times 3 = 3$. ✓ <br> Answer: $11$ ✓ | 2 | M1 A1 | Final answer $11$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | $95 \bmod 10 = 5$, so 95 goes in 5. ✓ <br> $70 \bmod 10 = 0$, so 70 goes in 0. ✓ <br> $96 \bmod 10 = 6$, which is taken, so 96 moves along to 7. ✓ <br> Answer: $\texttt{2,\ 5,\ 6,\ 0,\ 7}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $\texttt{2,\ 5,\ 6,\ 0,\ 7}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | After enqueuing 4, the rear is at $(2 + 4) \bmod 8 = 6$. ✓ <br> After dequeuing 3, the front is at $(0 + 3) \bmod 8 = 3$. ✓ <br> Answer: $\texttt{3,\ 6}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{3,\ 6}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | In reverse Polish it is `9 4 2 + 3 * -`. ✓ <br> Answer: $\texttt{9\ 4\ 2\ +\ 3\ *\ -}$ ✓ | 2 | M1 A1 | Final answer $\texttt{9\ 4\ 2\ +\ 3\ *\ -}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | In reverse Polish it is `2 9 * 9 -`. ✓ <br> Answer: $\texttt{2\ 9\ *\ 9\ -}$ ✓ | 2 | M1 A1 | Final answer $\texttt{2\ 9\ *\ 9\ -}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Items before it: $4 \times 11 + 9 = 53$. ✓ <br> Correct method shown ✓ <br> Answer: $3{,}324$ ✓ | 3 | M1 M1 A1 | Final answer $3{,}324$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | After enqueuing 5, the rear is at $(3 + 5) \bmod 8 = 0$. ✓ <br> After dequeuing 1, the front is at $(1 + 1) \bmod 8 = 2$. ✓ <br> Answer: $\texttt{2,\ 0}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{2,\ 0}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | Start at index 3. ✓ <br> The indexes visited are 3, 2, 1, 4, 0. ✓ <br> Answer: $\texttt{Elk,\ Cat,\ Bee,\ Hen,\ Fox}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{Elk,\ Cat,\ Bee,\ Hen,\ Fox}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Multiply matching components: $9 \times (-3) = -27$, $4 \times 2 = 8$. ✓ <br> Answer: $-19$ ✓ | 2 | M1 A1 | Final answer $-19$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | At `+`: pop 7 and 6, and push 13. ✓ <br> At `+`: pop -5 and 4, and push -1. ✓ <br> Answer: $-1$ ✓ | 3 | M1 M1 A1 | Final answer $-1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | After enqueuing 3, the rear is at $(2 + 3) \bmod 6 = 5$. ✓ <br> After dequeuing 5, the front is at $(0 + 5) \bmod 6 = 5$. ✓ <br> Answer: $\texttt{5,\ 5}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{5,\ 5}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | The new node takes over that pointer, so its Next is 1. ✓ <br> Then index 0 points to the new node at 5. ✓ <br> Answer: $\texttt{1,\ 5}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{1,\ 5}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | The new node takes over that pointer, so its Next is 4. ✓ <br> Then index 0 points to the new node at 5. ✓ <br> Answer: $\texttt{4,\ 5}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{4,\ 5}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Multiply matching components: $9 \times 6 = 54$, $-2 \times 0 = 0$. ✓ <br> Answer: $54$ ✓ | 2 | M1 A1 | Final answer $54$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Address = start + index × size. ✓ <br> Answer: $1{,}760$ ✓ | 2 | M1 A1 | Final answer $1{,}760$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | After enqueuing 2, the rear is at $(5 + 2) \bmod 6 = 1$. ✓ <br> After dequeuing 2, the front is at $(4 + 2) \bmod 6 = 0$. ✓ <br> Answer: $\texttt{0,\ 1}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{0,\ 1}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | In reverse Polish it is `9 9 4 + * 1 +`. ✓ <br> Answer: $\texttt{9\ 9\ 4\ +\ *\ 1\ +}$ ✓ | 2 | M1 A1 | Final answer $\texttt{9\ 9\ 4\ +\ *\ 1\ +}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | Start at index 4. ✓ <br> The indexes visited are 4, 0, 3, 1, 2. ✓ <br> Answer: $\texttt{Ant,\ Elk,\ Gnu,\ Fox,\ Rat}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{Ant,\ Elk,\ Gnu,\ Fox,\ Rat}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Multiply matching components: $8 \times 2 = 16$, $-3 \times 8 = -24$, $4 \times 0 = 0$. ✓ <br> Answer: $-8$ ✓ | 2 | M1 A1 | Final answer $-8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Each pop removes the item pushed most recently. ✓ <br> Answer: $\texttt{12,\ 44,\ 24}$ ✓ | 2 | M1 A1 | Final answer $\texttt{12,\ 44,\ 24}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (e) | Each pop removes the item pushed most recently. ✓ <br> Answer: $\texttt{19,\ 6}$ ✓ | 2 | M1 A1 | Final answer $\texttt{19,\ 6}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Each patient's details suit a record, because the fields have different types ✓ <br> A hash table keyed by patient number allows fast look-up ✓ <br> Collisions must be handled, for example by chaining ✓ <br> A simple queue would see patients in order of arrival, which is not safe for urgent cases ✓ <br> A priority queue lets the most urgent patients be seen first, and keeps arrival order for equal priority ✓ <br> The structures should be dynamic because the number of patients is not known in advance ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
