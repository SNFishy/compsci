---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 8
page: "paper"
paper: "CH08"
marks: 61
type: "paper"
markscheme: "08 Mark Scheme"
chapters: [8]
tags: ["oc/paper", "oc/ch08"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 8"]]})
```

> [!tabs]
> [[08 Source Notes|Source]] [[08 Simple Notes|Simple]] [[08 Derivations|Proofs]] [[08 Flashcards|Flashcards]] [[08 Practice Questions|Questions]] **Paper** [[08 Mark Scheme|Mark scheme]] [[08 Definitions|Defs]] [[08 Equations|Eqns]] [[07 Exam Paper|◀ 7]] [[09 Exam Paper|9 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/08 Logic gates and circuits/08 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH08 · Chapter paper
> **Chapter 8: Logic gates and circuits**
> Time allowed: **1 hour** · Total: **61 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[08 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/08 Logic gates and circuits/08 Exam Paper.md", "code": "CH08", "mins": 60, "qs": [[1, 11], [2, 10], [3, 10], [4, 12], [5, 12], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH08", "paper": "01 Chapters/08 Logic gates and circuits/08 Exam Paper.md", "marks": 61, "mins": 60, "chapter": 8})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH08", "where": "paper", "marks": 61, "ms": "01 Chapters/08 Logic gates and circuits/08 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/08 Logic gates and circuits/08 Exam Paper.md", "ms": "01 Chapters/08 Logic gates and circuits/08 Mark Scheme.md", "code": "CH08", "marks": 61})
```

<span class="xq">1</span> This question is about **d-type flip-flop**.

<span class="xp">(a)</span> A D-type flip-flop is triggered by the rising edge of its clock. At the start Q = 0. At time steps 1 to 7 the clock is `0101001` and D is `1000011`. If the clock goes from 0 to 1 between two steps, Q takes the value of D at the later step. Write the value of Q at each step as 7 bits. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A 4-bit ripple-carry adder adds `0010` and `0001` with a first carry in of 1. Give the 4 sum bits and then the final carry out, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In NAND gates, a NOT costs 1, an AND costs 2, an OR costs 3 and an XOR costs 4. A circuit has 6 XOR gates and 11 OR gates. If each is replaced separately with no sharing, how many NAND gates are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Write the output column of the truth table for $Q = (\overline{B} + \overline{C}) \oplus \overline{A}$ as 8 bits, with the rows in the order ABC = 000, 001, 010, 011, 100, 101, 110, 111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **d-type flip-flop**.

<span class="xp">(a)</span> A D-type flip-flop is triggered by the rising edge of its clock. At the start Q = 1. At time steps 1 to 7 the clock is `0101011` and D is `0010000`. If the clock goes from 0 to 1 between two steps, Q takes the value of D at the later step. Write the value of Q at each step as 7 bits. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> In a circuit, gate 1 is NOR with inputs A and B. Gate 2 is XOR with inputs C and D. Gate 3 is AND with inputs from gates 1 and 2. Gate 4 is OR with inputs from gate 3 and A. When A = 1, B = 1, C = 0 and D = 0, write the outputs of gates 1, 2, 3 and 4 in order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Write the output column of the truth table for $Q = (C \oplus \overline{B}) \cdot A$ as 8 bits, with the rows in the order ABC = 000, 001, 010, 011, 100, 101, 110, 111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **truth tables**.

<span class="xp">(a)</span> Write the output column of the truth table for $Q = (\overline{C} + A) \cdot B$ as 8 bits, with the rows in the order ABC = 000, 001, 010, 011, 100, 101, 110, 111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> For how many of the 8 input combinations is $Q = (C \oplus \overline{A}) \cdot B$ equal to 1? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In a circuit, gate 1 is OR with inputs A and B. Gate 2 is NOR with inputs C and D. Gate 3 is NOR with inputs from gates 1 and 2. Gate 4 is AND with inputs from gate 3 and A. When A = 1, B = 0, C = 1 and D = 0, write the outputs of gates 1, 2, 3 and 4 in order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **following a circuit**.

<span class="xp">(a)</span> In a circuit, gate 1 is NOR with inputs A and B. Gate 2 is NAND with inputs C and D. Gate 3 is NAND with inputs from gates 1 and 2. Gate 4 is NAND with inputs from gate 3 and A. When A = 0, B = 1, C = 0 and D = 1, write the outputs of gates 1, 2, 3 and 4 in order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Write the output column of the truth table for $Q = \overline{C + \overline{B}} \cdot \overline{A}$ as 8 bits, with the rows in the order ABC = 000, 001, 010, 011, 100, 101, 110, 111. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In NAND gates, a NOT costs 1, an AND costs 2, an OR costs 3 and an XOR costs 4. A circuit has 10 XOR gates and 8 NOT gates. If each is replaced separately with no sharing, how many NAND gates are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A D-type flip-flop is triggered by the rising edge of its clock. At the start Q = 0. At time steps 1 to 7 the clock is `0101101` and D is `1111101`. If the clock goes from 0 to 1 between two steps, Q takes the value of D at the later step. Write the value of Q at each step as 7 bits. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **d-type flip-flop**.

<span class="xp">(a)</span> A D-type flip-flop is triggered by the rising edge of its clock. At the start Q = 0. At time steps 1 to 7 the clock is `0101010` and D is `1001111`. If the clock goes from 0 to 1 between two steps, Q takes the value of D at the later step. Write the value of Q at each step as 7 bits. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> In a circuit, gate 1 is AND with inputs A and B. Gate 2 is XOR with inputs C and D. Gate 3 is NAND with inputs from gates 1 and 2. Gate 4 is AND with inputs from gate 3 and A. When A = 1, B = 1, C = 0 and D = 1, write the outputs of gates 1, 2, 3 and 4 in order, separated by commas. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In NAND gates, a NOT costs 1, an AND costs 2, an OR costs 3 and an XOR costs 4. A circuit has 8 OR gates and 10 XOR gates. If each is replaced separately with no sharing, how many NAND gates are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A 4-bit ripple-carry adder adds `1111` and `1100` with a first carry in of 0. Give the 4 sum bits and then the final carry out, separated by a comma. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain how logic circuits allow a processor to add two 8-bit numbers and keep the answer. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
