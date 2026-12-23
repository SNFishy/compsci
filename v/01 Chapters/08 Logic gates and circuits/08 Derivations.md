---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 8
page: "derivations"
tags: ["oc/ch08", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 8"]]})
```

> [!tabs]
> [[08 Source Notes|Source]] [[08 Simple Notes|Simple]] **Proofs** [[08 Flashcards|Flashcards]] [[08 Practice Questions|Questions]] [[08 Exam Paper|Paper]] [[08 Definitions|Defs]] [[08 Equations|Eqns]] [[07 Derivations|◀ 7]] [[09 Derivations|9 ▶]]

# 8 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 8, step by step. Practise putting the steps in order in [[Build the Proof]].

## Building a truth table for a three-gate circuit

> [!given] Start
> $Q = (A \oplus B) \cdot \overline{C}$

1. There are 3 inputs, so there are 8 rows, from 000 to 111.
2. $A \oplus B$ is 1 when A and B differ, which is in rows 010, 011, 100 and 101.
3. $\overline{C}$ is 1 when C is 0, which is in rows 000, 010, 100 and 110.
4. The AND needs both, which leaves rows 010 and 100.
5. In counting order the Q column is 0, 0, 1, 0, 1, 0, 0, 0.

> [!result] Result
> Q is 1 for the inputs 010 and 100 only.

## Making XOR from four NAND gates

> [!given] Start
> The inputs are A and B, and only NAND gates are available.

1. Gate 1: $M = \overline{A \cdot B}$.
2. Gate 2: $P = \overline{A \cdot M}$. Since $A \cdot \overline{AB} = A\overline{B}$, this is $P = \overline{A\overline{B}}$.
3. Gate 3: $R = \overline{B \cdot M}$, and in the same way $R = \overline{\overline{A}B}$.
4. Gate 4: $Q = \overline{P \cdot R}$, which by De Morgan is $\overline{P} + \overline{R}$.
5. So $Q = A\overline{B} + \overline{A}B$.

> [!result] Result
> $Q = A \oplus B$ from 4 NAND gates.

## Adding 0101 and 0011 with full adders

> [!given] Start
> $A = 0101$ (5), $B = 0011$ (3), and the first carry in is 0.

1. Column 0: $1 + 1 + 0$ gives sum 0, carry 1.
2. Column 1: $0 + 1 + 1$ gives sum 0, carry 1.
3. Column 2: $1 + 0 + 1$ gives sum 0, carry 1.
4. Column 3: $0 + 0 + 1$ gives sum 1, carry 0.
5. Reading from column 3 down to column 0 gives 1000.

> [!result] Result
> The result is $1000_2 = 8$ with no carry out.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
