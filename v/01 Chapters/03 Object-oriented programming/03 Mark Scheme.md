---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 3
page: "markscheme"
paper: "CH03"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 3"]]})
```

> [!tabs]
> [[03 Source Notes|Source]] [[03 Simple Notes|Simple]] [[03 Derivations|Proofs]] [[03 Flashcards|Flashcards]] [[03 Practice Questions|Questions]] [[03 Exam Paper|Paper]] **Mark scheme** [[03 Definitions|Defs]] [[03 Equations|Eqns]] [[02 Exam Paper|◀ 2]] [[04 Exam Paper|4 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/03 Object-oriented programming/03 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH03", "where": "ms", "marks": 61})
```

> [!ms] CH03 Mark Scheme · Chapter 3: Object-oriented programming
> Maximum mark **61**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | The superclass constructor sets `w` to $2 + 6 = 8$ and `n` to 1. ✓ <br> Then `n` becomes $1 + 5 = 6$. ✓ <br> Answer: $48$ ✓ | 3 | M1 M1 A1 | Final answer $48$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Q overrides f, giving $7 \times 6 = 42$. ✓ <br> R has no f of its own, so it inherits P's version. ✓ <br> Answer: $\texttt{12,\ 12,\ 12,\ 42}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{12,\ 12,\ 12,\ 42}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | $7 + 7 + 4 = 18$ option classes. ✓ <br> Answer: $19$ ✓ | 2 | M1 A1 | Final answer $19$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | For an A object, g gives 16, so h gives $16 \times 4 = 64$. ✓ <br> B inherits h, but `self.g()` finds B's own g first, which gives $16 + 4 = 20$. ✓ <br> Answer: $\texttt{64,\ 80}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{64,\ 80}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | The superclass constructor sets `w` to $6 + 6 = 12$ and `n` to 1. ✓ <br> Then `n` becomes $1 + 3 = 4$. ✓ <br> Answer: $48$ ✓ | 3 | M1 M1 A1 | Final answer $48$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Each combination needs its own class, so multiply the numbers of options. ✓ <br> Answer: $144$ ✓ | 2 | M1 A1 | Final answer $144$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | For an A object, g gives 21, so h gives $21 \times 5 = 105$. ✓ <br> B inherits h, but `self.g()` finds B's own g first, which gives 14. ✓ <br> Answer: $\texttt{105,\ 70}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{105,\ 70}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | Q overrides f, giving $4 \times 3 = 12$. ✓ <br> R has no f of its own, so it inherits P's version. ✓ <br> Answer: $\texttt{10,\ 10,\ 10,\ 10}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{10,\ 10,\ 10,\ 10}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | For an A object, g gives 3, so h gives $3 \times 3 = 9$. ✓ <br> B inherits h, but `self.g()` finds B's own g first, which gives $3 + 9 = 12$. ✓ <br> Answer: $\texttt{9,\ 36}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{9,\ 36}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | $3 + 2 + 2 = 7$ option classes. ✓ <br> Answer: $8$ ✓ | 2 | M1 A1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | The superclass constructor sets `w` to $16 + 5 = 21$ and `n` to 1. ✓ <br> Then `n` becomes $1 + 4 = 5$. ✓ <br> Answer: $105$ ✓ | 3 | M1 M1 A1 | Final answer $105$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | Q overrides f, giving $9 \times 4 = 36$. ✓ <br> R has no f of its own, so it inherits P's version. ✓ <br> Answer: $\texttt{36,\ 36,\ 16,\ 16}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{36,\ 36,\ 16,\ 16}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | p and q are separate objects. p has $32 + 7 = 39$. ✓ <br> q has $79 - 8 = 71$. ✓ <br> Answer: $\texttt{39,\ 71}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{39,\ 71}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | $5 + 5 + 2 = 12$ option classes. ✓ <br> Answer: $13$ ✓ | 2 | M1 A1 | Final answer $13$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | The superclass constructor sets `w` to $3 + 4 = 7$ and `n` to 1. ✓ <br> Then `n` becomes $1 + 9 = 10$. ✓ <br> Answer: $70$ ✓ | 3 | M1 M1 A1 | Final answer $70$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Q overrides f, giving $5 \times 4 = 20$. ✓ <br> R has no f of its own, so it inherits P's version. ✓ <br> Answer: $\texttt{13,\ 13,\ 20,\ 20}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{13,\ 13,\ 20,\ 20}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | p and q are separate objects. p has $41 + 19 = 60$. ✓ <br> q has $58 - 17 = 41$. ✓ <br> Answer: $\texttt{60,\ 41}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{60,\ 41}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | $3 + 7 + 3 = 13$ option classes. ✓ <br> Answer: $14$ ✓ | 2 | M1 A1 | Final answer $14$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | For an A object, g gives 5, so h gives $5 \times 5 = 25$. ✓ <br> B inherits h, but `self.g()` finds B's own g first, which gives 25. ✓ <br> Answer: $\texttt{25,\ 125}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{25,\ 125}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | Q overrides f, giving $8 \times 7 = 56$. ✓ <br> R has no f of its own, so it inherits P's version. ✓ <br> Answer: $\texttt{56,\ 56,\ 14,\ 14}$ ✓ | 3 | M1 M1 A1 | Final answer $\texttt{56,\ 56,\ 14,\ 14}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Encapsulation protects data such as salaries because it is only changed through methods ✓ <br> Inheritance lets types of employee share code from one superclass ✓ <br> Polymorphism lets a pay method be called on any employee without testing the type ✓ <br> Classes can be developed and tested separately by different programmers and reused ✓ <br> It takes time and money to design and rewrite, and staff may need training ✓ <br> Method calls and extra structure can use more memory and time, though this rarely matters for payroll ✓ | 6 | B1 B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
