---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 8
page: "questions"
tags: ["oc/ch08", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 8"]]})
```

> [!tabs]
> [[08 Source Notes|Source]] [[08 Simple Notes|Simple]] [[08 Derivations|Proofs]] [[08 Flashcards|Flashcards]] **Questions** [[08 Exam Paper|Paper]] [[08 Definitions|Defs]] [[08 Equations|Eqns]] [[07 Practice Questions|◀ 7]] [[09 Practice Questions|9 ▶]]

# 8 · Practice Questions

> [!lede]
> 28 questions for chapter 8

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 12 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 8})
```

> [!list]- Show all 28 questions as one long list (for searching or printing)
> ### Question 8-1
> State the output of each of these gates when both inputs are 1: AND, XOR, NOR. [3]
>
> > [!mine]- Mark scheme
> > - AND gives 1 ✓
> > - XOR gives 0 ✓
> > - NOR gives 0 ✓
>
>
> ### Question 8-2
> Describe how a full adder can be made from half adders. [4]
>
> > [!mine]- Mark scheme
> > - The first half adder adds A and B ✓
> > - The second half adder adds its sum to the carry in ✓
> > - The sum from the second half adder is the final sum ✓
> > - The two carries are joined with an OR gate to give the carry out ✓
>
>
> ### Question 8-3
> Compare combinational and sequential circuits, giving an example of each. [4]
>
> > [!mine]- Mark scheme
> > - The output of a combinational circuit depends only on the present inputs ✓
> > - for example an adder ✓
> > - The output of a sequential circuit also depends on past inputs, as it has memory ✓
> > - for example a flip-flop or register ✓
>
>
> ### Question 8-4
> Explain the purpose of the clock input of a D-type flip-flop. [2]
>
> > [!mine]- Mark scheme
> > - The value of D is copied to Q only on a clock edge ✓
> > - so the stored value is held between edges and all parts of the system change together ✓
>
>
> ### Question 8-5
> Why is NAND called a universal gate? [2]
>
> > [!mine]- Model answer
> > AND, OR and NOT can all be made from NAND gates, so any circuit can be built from NAND alone.
>
>
> ### Question 8-6
> Why can a half adder not be used for every column of an addition? [2]
>
> > [!mine]- Model answer
> > It has only two inputs, so it cannot take in the carry from the previous column.
>
>
> ### Question 8-7
> Why does a processor need a clock signal? [2]
>
> > [!mine]- Model answer
> > It keeps the parts in step, so that values are stored only after the circuits have settled.
>
>
> ### Question 8-8
> Why simplify a circuit before building it? [2]
>
> > [!mine]- Model answer
> > Fewer gates cost less, use less power and give a shorter delay.
>
>
> ### Question 8-9
> Why is a flip-flop described as memory? [2]
>
> > [!mine]- Model answer
> > Its output keeps the same value between clock edges, even when the input changes.
>
>
> ### Question 8-10
> True or false? A NAND gate gives 0 only when both inputs are 1. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It is the inverse of AND.
>
>
> ### Question 8-11
> True or false? A truth table for 3 inputs has 6 rows. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It has $2^3 = 8$ rows.
>
>
> ### Question 8-12
> True or false? Every logic circuit can be built from NOR gates alone. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** NOR is universal, just as NAND is.
>
>
> ### Question 8-13
> True or false? A half adder is made from two full adders. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is the other way round: a full adder uses two half adders and an OR.
>
>
> ### Question 8-14
> True or false? A D-type flip-flop copies D to Q whenever D changes. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It copies D only on the clock edge.
>
>
> ### Question 8-15
> True or false? Two circuits with different gates can be logically equivalent. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** They only need to have the same output for every input.
>
>
> ### Question 8-16
> True or false? The output of a combinational circuit depends on past inputs. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** That describes a sequential circuit.
>
>
> ### Question 8-17
> Write the output column of the truth table for $Q = A \cdot C + \overline{A} \cdot \overline{B}$ as 8 bits, with the rows in the order ABC = 000, 001, 010, 011, 100, 101, 110, 111. [3]
>
> > [!mine]- Worked answer
> > Work out each gate for each row, from the inside of the expression outwards.
> > Q is 1 in rows 000, 001, 101, 111.
> > The column is 11000101.
> > **Answer: $\texttt{11000101}$**
>
>
> ### Question 8-18
> For how many of the 8 input combinations is $Q = A \cdot C + \overline{A} \cdot B$ equal to 1? [3]
>
> > [!mine]- Worked answer
> > With 3 inputs there are 8 rows.
> > Q is 1 for 010, 011, 101, 111 (in the order ABC).
> > That is 4 combinations.
> > **Answer: $4$**
>
>
> ### Question 8-19
> In a circuit, gate 1 is XOR with inputs A and B. Gate 2 is AND with inputs C and D. Gate 3 is NAND with inputs from gates 1 and 2. Gate 4 is OR with inputs from gate 3 and A. When A = 0, B = 0, C = 1 and D = 0, write the outputs of gates 1, 2, 3 and 4 in order, separated by commas. [4]
>
> > [!mine]- Worked answer
> > Gate 1: 0 XOR 0 = 0.
> > Gate 2: 1 AND 0 = 0.
> > Gate 3: 0 NAND 0 = 1.
> > Gate 4: 1 OR 0 = 1.
> > The outputs are 0, 0, 1, 1.
> > **Answer: $\texttt{0,\ 0,\ 1,\ 1}$**
>
>
> ### Question 8-20
> A 4-bit ripple-carry adder adds `0101` and `1010` with a first carry in of 1. Give the 4 sum bits and then the final carry out, separated by a comma. [3]
>
> > [!mine]- Worked answer
> > Column 0: $1 + 0 + 1$ gives sum 0, carry 1.
> > Column 1: $0 + 1 + 1$ gives sum 0, carry 1.
> > Column 2: $1 + 0 + 1$ gives sum 0, carry 1.
> > Column 3: $0 + 1 + 1$ gives sum 0, carry 1.
> > The answer is 0000, 1.
> > **Answer: $\texttt{0000,\ 1}$**
>
>
> ### Question 8-21
> A D-type flip-flop is triggered by the rising edge of its clock. At the start Q = 1. At time steps 1 to 7 the clock is `0001010` and D is `0010011`. If the clock goes from 0 to 1 between two steps, Q takes the value of D at the later step. Write the value of Q at each step as 7 bits. [3]
>
> > [!mine]- Worked answer
> > Rising edges happen on reaching steps 4, 6.
> > At each of those steps Q copies D, and at every other step it keeps its value.
> > Q is 1110011.
> > **Answer: $\texttt{1110011}$**
>
>
> ### Question 8-22
> In NAND gates, a NOT costs 1, an AND costs 2, an OR costs 3 and an XOR costs 4. A circuit has 5 OR gates and 7 NOT gates. If each is replaced separately with no sharing, how many NAND gates are needed? [2]
>
> > [!mine]- Worked answer
> > $5 \times 3 = 15$ for the OR gates.
> > $7 \times 1 = 7$ for the NOT gates.
> > The total is 22.
> > **Answer: $22$**
>
>
> ### Question 8-23
> Write the output column of the truth table for $Q = \overline{A + C} \cdot \overline{B}$ as 8 bits, with the rows in the order ABC = 000, 001, 010, 011, 100, 101, 110, 111. [3]
>
> > [!mine]- Worked answer
> > Work out each gate for each row, from the inside of the expression outwards.
> > Q is 1 in rows 000.
> > The column is 10000000.
> > **Answer: $\texttt{10000000}$**
>
>
> ### Question 8-24
> For how many of the 8 input combinations is $Q = (A + B) \cdot C$ equal to 1? [3]
>
> > [!mine]- Worked answer
> > With 3 inputs there are 8 rows.
> > Q is 1 for 011, 101, 111 (in the order ABC).
> > That is 3 combinations.
> > **Answer: $3$**
>
>
> ### Question 8-25
> In a circuit, gate 1 is NAND with inputs A and B. Gate 2 is XOR with inputs C and D. Gate 3 is AND with inputs from gates 1 and 2. Gate 4 is OR with inputs from gate 3 and A. When A = 1, B = 0, C = 1 and D = 1, write the outputs of gates 1, 2, 3 and 4 in order, separated by commas. [4]
>
> > [!mine]- Worked answer
> > Gate 1: 1 NAND 0 = 1.
> > Gate 2: 1 XOR 1 = 0.
> > Gate 3: 1 AND 0 = 0.
> > Gate 4: 0 OR 1 = 1.
> > The outputs are 1, 0, 0, 1.
> > **Answer: $\texttt{1,\ 0,\ 0,\ 1}$**
>
>
> ### Question 8-26
> A 4-bit ripple-carry adder adds `1011` and `1110` with a first carry in of 1. List the carry out of each of the four full adders, starting from the rightmost column, separated by commas. [3]
>
> > [!mine]- Worked answer
> > Column 0: $1 + 0 + 1$ gives sum 0, carry 1.
> > Column 1: $1 + 1 + 1$ gives sum 1, carry 1.
> > Column 2: $0 + 1 + 1$ gives sum 0, carry 1.
> > Column 3: $1 + 1 + 1$ gives sum 1, carry 1.
> > The carries are 1, 1, 1, 1.
> > **Answer: $\texttt{1,\ 1,\ 1,\ 1}$**
>
>
> ### Question 8-27
> A D-type flip-flop is triggered by the rising edge of its clock. At the start Q = 1. At time steps 1 to 7 the clock is `0101101` and D is `0100101`. If the clock goes from 0 to 1 between two steps, Q takes the value of D at the later step. Write the value of Q at each step as 7 bits. [3]
>
> > [!mine]- Worked answer
> > Rising edges happen on reaching steps 2, 4, 7.
> > At each of those steps Q copies D, and at every other step it keeps its value.
> > Q is 1110001.
> > **Answer: $\texttt{1110001}$**
>
>
> ### Question 8-28
> In NAND gates, a NOT costs 1, an AND costs 2, an OR costs 3 and an XOR costs 4. A circuit has 11 XOR gates and 12 AND gates. If each is replaced separately with no sharing, how many NAND gates are needed? [2]
>
> > [!mine]- Worked answer
> > $11 \times 4 = 44$ for the XOR gates.
> > $12 \times 2 = 24$ for the AND gates.
> > The total is 68.
> > **Answer: $68$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
