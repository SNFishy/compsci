---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 9
page: "paper"
paper: "CH09"
marks: 59
type: "paper"
markscheme: "09 Mark Scheme"
chapters: [9]
tags: ["oc/paper", "oc/ch09"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 9"]]})
```

> [!tabs]
> [[09 Source Notes|Source]] [[09 Simple Notes|Simple]] [[09 Derivations|Proofs]] [[09 Flashcards|Flashcards]] [[09 Practice Questions|Questions]] **Paper** [[09 Mark Scheme|Mark scheme]] [[09 Definitions|Defs]] [[09 Equations|Eqns]] [[08 Exam Paper|◀ 8]] [[10 Exam Paper|10 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/09 Boolean algebra and Karnaugh maps/09 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH09 · Chapter paper
> **Chapter 9: Boolean algebra and Karnaugh maps**
> Time allowed: **1 hour** · Total: **59 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[09 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/09 Boolean algebra and Karnaugh maps/09 Exam Paper.md", "code": "CH09", "mins": 60, "qs": [[1, 10], [2, 11], [3, 12], [4, 11], [5, 10], [6, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH09", "paper": "01 Chapters/09 Boolean algebra and Karnaugh maps/09 Exam Paper.md", "marks": 59, "mins": 60, "chapter": 9})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH09", "where": "paper", "marks": 59, "ms": "01 Chapters/09 Boolean algebra and Karnaugh maps/09 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/09 Boolean algebra and Karnaugh maps/09 Exam Paper.md", "ms": "01 Chapters/09 Boolean algebra and Karnaugh maps/09 Mark Scheme.md", "code": "CH09", "marks": 59})
```

<span class="xq">1</span> This question is about **testing equivalence**.

<span class="xp">(a)</span> A student claims that $F = B \oplus \overline{A}$ and $G = B \cdot A + C$ are equivalent. For how many of the 8 combinations of A, B and C do F and G have different values? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The input combinations ABC are numbered 0 to 7 by reading them as a binary number, with A as the most significant bit. List, in ascending order and separated by commas, the numbers for which $F = \overline{(\overline{A} + B) \cdot C}$ is 1. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> How many cells of a four-variable Karnaugh map (A, B, C, D) contain a 1 for $F = A \cdot C \cdot \overline{D} + C \cdot D$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **testing equivalence**.

<span class="xp">(a)</span> A student claims that $F = C + \overline{B} \cdot A$ and $G = (C + \overline{B}) \cdot A$ are equivalent. For how many of the 8 combinations of A, B and C do F and G have different values? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A term with 2 letters is read from a Karnaugh map with 5 variables. How many cells are in its group? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> The input combinations ABC are numbered 0 to 7 by reading them as a binary number, with A as the most significant bit. List, in ascending order and separated by commas, the numbers for which $F = \overline{B \cdot \overline{A} + \overline{C}}$ is 1. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A group of 8 cells is made on a Karnaugh map with 4 variables. How many variables appear in the term for this group? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **testing equivalence**.

<span class="xp">(a)</span> A student claims that $F = \overline{\overline{B} \cdot C}$ and $G = B \cdot \overline{C}$ are equivalent. For how many of the 8 combinations of A, B and C do F and G have different values? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A term with 4 letters is read from a Karnaugh map with 5 variables. How many cells are in its group? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Write the column for $F = (B \oplus A) + C$ in a truth table as 8 bits, with ABC in the order 000, 001, up to 111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> How many cells of a four-variable Karnaugh map (A, B, C, D) contain a 1 for $F = A \cdot \overline{B} \cdot C + \overline{A} \cdot B \cdot \overline{D}$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **filling in a Karnaugh map**.

<span class="xp">(a)</span> A Karnaugh map for $F = A \cdot B + \overline{A} \cdot C$ has A down the side and BC along the top in the order 00, 01, 11, 10. Write the four entries of the row A = 0, from left to right, as 4 bits. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A term with 4 letters is read from a Karnaugh map with 4 variables. How many cells are in its group? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> How many cells of a four-variable Karnaugh map (A, B, C, D) contain a 1 for $F = \overline{A} \cdot B + \overline{B} \cdot C \cdot \overline{D}$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Write the column for $F = (C + \overline{A}) \oplus B$ in a truth table as 8 bits, with ABC in the order 000, 001, up to 111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **checking with a truth table**.

<span class="xp">(a)</span> Write the column for $F = (C + B) \cdot A$ in a truth table as 8 bits, with ABC in the order 000, 001, up to 111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> How many cells of a four-variable Karnaugh map (A, B, C, D) contain a 1 for $F = A \cdot C \cdot D + \overline{B} \cdot \overline{C} \cdot D$? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A student claims that $F = \overline{B} + B \cdot A$ and $G = (\overline{B} + A) \cdot (\overline{B} + C)$ are equivalent. For how many of the 8 combinations of A, B and C do F and G have different values? <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain how a designer could take a problem described in words and produce a circuit with as few gates as possible, and why this is worth doing. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
