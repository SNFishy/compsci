---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 9
page: "questions"
tags: ["oc/ch09", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 9"]]})
```

> [!tabs]
> [[09 Source Notes|Source]] [[09 Simple Notes|Simple]] [[09 Derivations|Proofs]] [[09 Flashcards|Flashcards]] **Questions** [[09 Exam Paper|Paper]] [[09 Definitions|Defs]] [[09 Equations|Eqns]] [[08 Practice Questions|◀ 8]] [[10 Practice Questions|10 ▶]]

# 9 · Practice Questions

> [!lede]
> 24 questions for chapter 9

> [!about]- How this page works
> 15 written questions (short answers, proofs, explain-why, true or false) and 9 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 9})
```

> [!list]- Show all 24 questions as one long list (for searching or printing)
> ### Question 9-1
> Use Boolean algebra to simplify $A \cdot B + A \cdot \overline{B} + \overline{A} \cdot B$. Show each step. [4]
>
> > [!mine]- Mark scheme
> > - Take out A from the first two terms: $A(B + \overline{B}) + \overline{A}B$ ✓
> > - Use $B + \overline{B} = 1$ to get $A + \overline{A}B$ ✓
> > - Use the distributive law: $(A + \overline{A})(A + B)$ ✓
> > - The answer is $A + B$ ✓
>
>
> ### Question 9-2
> State De Morgan's two laws and explain what they are used for. [3]
>
> > [!mine]- Mark scheme
> > - $\overline{A + B} = \overline{A} \cdot \overline{B}$ ✓
> > - $\overline{A \cdot B} = \overline{A} + \overline{B}$ ✓
> > - They are used to remove a bar over several terms or to change between AND and OR ✓
>
>
> ### Question 9-3
> Describe the rules for grouping cells on a Karnaugh map. [4]
>
> > [!mine]- Mark scheme
> > - Groups contain only 1s, or don't cares ✓
> > - The size of a group must be a power of 2 ✓
> > - Groups should be as large as possible and may overlap or wrap round the edges ✓
> > - Every 1 must be covered, using as few groups as possible ✓
>
>
> ### Question 9-4
> Compare simplifying by Boolean algebra with simplifying by Karnaugh map. [3]
>
> > [!mine]- Mark scheme
> > - Algebra works for any number of variables while maps become impractical above about four ✓
> > - A map shows clearly when the simplest form has been reached ✓
> > - Algebra depends on spotting which law to use, while a map follows fixed rules ✓
>
>
> ### Question 9-5
> Why are the columns of a Karnaugh map in the order 00, 01, 11, 10? [2]
>
> > [!mine]- Model answer
> > Only one variable changes between neighbours, so two adjacent 1s can be combined and that variable removed.
>
>
> ### Question 9-6
> Why should groups on a Karnaugh map be as large as possible? [2]
>
> > [!mine]- Model answer
> > A larger group removes more variables, giving a shorter term and a circuit with fewer gates.
>
>
> ### Question 9-7
> Why is a truth table a complete proof that two expressions are equivalent? [2]
>
> > [!mine]- Model answer
> > There are only finitely many input combinations and the table checks every one of them.
>
>
> ### Question 9-8
> Why is De Morgan's law useful to circuit designers? [2]
>
> > [!mine]- Model answer
> > It changes AND into OR with inverted signals, so a circuit can be built using only NAND or only NOR gates.
>
>
> ### Question 9-9
> True or false? $A \cdot A = A$ for every Boolean value of A. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Both 0 and 1 satisfy it: this is the idempotent law.
>
>
> ### Question 9-10
> True or false? $\overline{A \cdot B} = \overline{A} \cdot \overline{B}$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The sign must change too, so the right-hand side should be $\overline{A} + \overline{B}$.
>
>
> ### Question 9-11
> True or false? Groups on a Karnaugh map may overlap. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Overlapping is allowed and often gives larger groups.
>
>
> ### Question 9-12
> True or false? A Karnaugh map group may contain 6 cells. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Sizes must be powers of 2.
>
>
> ### Question 9-13
> True or false? $A + BC$ equals $(A + B)(A + C)$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** This is the second distributive law, and a truth table confirms it.
>
>
> ### Question 9-14
> True or false? Every simplified expression is unique. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** There can be more than one simplest form with the same number of terms.
>
>
> ### Question 9-15
> True or false? A don't care cell must always be included in a group. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is used only if it helps to make a group larger.
>
>
> ### Question 9-16
> Write the column for $F = (A + B) \cdot \overline{C}$ in a truth table as 8 bits, with ABC in the order 000, 001, up to 111. [3]
>
> > [!mine]- Worked answer
> > Split any bar with De Morgan first if that makes it easier.
> > F is 1 for ABC = 010, 100, 110.
> > The column is 00101010.
> > **Answer: $\texttt{00101010}$**
>
>
> ### Question 9-17
> A Karnaugh map for $F = (A \cdot B) \oplus C$ has A down the side and BC along the top in the order 00, 01, 11, 10. Write the four entries of the row A = 1, from left to right, as 4 bits. [3]
>
> > [!mine]- Worked answer
> > Put A = 1 into F and work out each column.
> > BC = 00: F = 0.
> > BC = 01: F = 1.
> > BC = 11: F = 0.
> > BC = 10: F = 1.
> > The row is 0101.
> > **Answer: $\texttt{0101}$**
>
>
> ### Question 9-18
> A group of 16 cells is made on a Karnaugh map with 5 variables. How many variables appear in the term for this group? [2]
>
> > [!mine]- Worked answer
> > $16 = 2^4$, so 4 variables are removed.
> > $5 - 4 = 1$.
> > **Answer: $1$**
>
>
> ### Question 9-19
> How many cells of a four-variable Karnaugh map (A, B, C, D) contain a 1 for $F = A \cdot B \cdot \overline{D} + \overline{A} \cdot \overline{B} \cdot C$? [3]
>
> > [!mine]- Worked answer
> > The first term covers 2 cells and the second covers 2.
> > They share 0 cells.
> > $2 + 2 - 0 = 4$ cells.
> > **Answer: $4$**
>
>
> ### Question 9-20
> A student claims that $F = \overline{\overline{B} \cdot \overline{C}}$ and $G = B \cdot C$ are equivalent. For how many of the 8 combinations of A, B and C do F and G have different values? [4]
>
> > [!mine]- Worked answer
> > In the order ABC = 000 to 111, F is 01110111.
> > In the same order, G is 00010001.
> > They differ for 001, 010, 101, 110.
> > That is 4 combinations, so the claim is false.
> > **Answer: $4$**
>
>
> ### Question 9-21
> The input combinations ABC are numbered 0 to 7 by reading them as a binary number, with A as the most significant bit. List, in ascending order and separated by commas, the numbers for which $F = (\overline{B} + C) \cdot (C + \overline{A})$ is 1. [3]
>
> > [!mine]- Worked answer
> > Fill in the truth table for F.
> > F is 1 for ABC = 000, 001, 011, 101, 111.
> > The numbers are 0, 1, 3, 5, 7.
> > **Answer: $\texttt{0,\ 1,\ 3,\ 5,\ 7}$**
>
>
> ### Question 9-22
> A Karnaugh map for $F = (\overline{A} + C) \cdot B$ has A down the side and BC along the top in the order 00, 01, 11, 10. Write the four entries of the row A = 0, from left to right, as 4 bits. [3]
>
> > [!mine]- Worked answer
> > Put A = 0 into F and work out each column.
> > BC = 00: F = 0.
> > BC = 01: F = 0.
> > BC = 11: F = 1.
> > BC = 10: F = 1.
> > The row is 0011.
> > **Answer: $\texttt{0011}$**
>
>
> ### Question 9-23
> A group of 1 cell is made on a Karnaugh map with 6 variables. How many variables appear in the term for this group? [2]
>
> > [!mine]- Worked answer
> > $1 = 2^0$, so 0 variables are removed.
> > $6 - 0 = 6$.
> > **Answer: $6$**
>
>
> ### Question 9-24
> How many cells of a four-variable Karnaugh map (A, B, C, D) contain a 1 for $F = A \cdot \overline{D} + \overline{C} \cdot D$? [3]
>
> > [!mine]- Worked answer
> > The first term covers 4 cells and the second covers 4.
> > They share 0 cells.
> > $4 + 4 - 0 = 8$ cells.
> > **Answer: $8$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
