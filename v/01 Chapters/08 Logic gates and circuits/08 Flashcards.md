---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 8
page: "flashcards"
tags: ["oc/ch08", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 8"]]})
```

> [!tabs]
> [[08 Source Notes|Source]] [[08 Simple Notes|Simple]] [[08 Derivations|Proofs]] **Flashcards** [[08 Practice Questions|Questions]] [[08 Exam Paper|Paper]] [[08 Definitions|Defs]] [[08 Equations|Eqns]] [[07 Flashcards|◀ 7]] [[09 Flashcards|9 ▶]]

# 8 · Flashcards

> [!lede]
> 83 flashcards for chapter 8. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch08/definitions
Define: Logic gate::A circuit that takes one or more binary inputs and gives a single binary output.
Define: Truth table::A table listing the output of a circuit or expression for every combination of inputs.
Define: NAND gate::A gate whose output is 0 only when both of its inputs are 1.
Define: NOR gate::A gate whose output is 1 only when both of its inputs are 0.
Define: XOR gate::A gate whose output is 1 when its two inputs are different.
Define: Universal gate::A gate, such as NAND or NOR, from which every other gate can be built.
Define: Sum of products::An expression made by joining AND terms with OR, one term for each row that gives 1.
Define: Half adder::A circuit that adds two bits and gives a sum and a carry.
Define: Full adder::A circuit that adds two bits and a carry in, giving a sum and a carry out.
Define: Ripple-carry adder::A row of full adders in which each carry out feeds the carry in of the next.
Define: Propagation delay::The time between a gate's input changing and its output settling.
Define: D-type flip-flop::A memory unit that copies its data input to its output at each clock edge and holds it until the next.
Define: Combinational circuit::A circuit whose output depends only on its present inputs.
Define: Sequential circuit::A circuit with memory, whose output depends on past inputs as well as present ones.

## Name the term
#flashcards/oc/ch08/terms
Which term means: A circuit that takes one or more binary inputs and gives a single binary output.::Logic gate
Which term means: A table listing the output of a circuit or expression for every combination of inputs.::Truth table
Which term means: A gate whose output is 0 only when both of its inputs are 1.::NAND gate
Which term means: A gate whose output is 1 only when both of its inputs are 0.::NOR gate
Which term means: A gate whose output is 1 when its two inputs are different.::XOR gate
Which term means: A gate, such as NAND or NOR, from which every other gate can be built.::Universal gate
Which term means: An expression made by joining AND terms with OR, one term for each row that gives 1.::Sum of products
Which term means: A circuit that adds two bits and gives a sum and a carry.::Half adder
Which term means: A circuit that adds two bits and a carry in, giving a sum and a carry out.::Full adder
Which term means: A row of full adders in which each carry out feeds the carry in of the next.::Ripple-carry adder
Which term means: The time between a gate's input changing and its output settling.::Propagation delay
Which term means: A memory unit that copies its data input to its output at each clock edge and holds it until the next.::D-type flip-flop
Which term means: A circuit whose output depends only on its present inputs.::Combinational circuit
Which term means: A circuit with memory, whose output depends on past inputs as well as present ones.::Sequential circuit

## Equations
#flashcards/oc/ch08/equations
State the formula for: Half adder::$S = A \oplus B \qquad C = A \cdot B$
In $S = A \oplus B \qquad C = A \cdot B$, what does each symbol mean?::$S$ = sum bit, $C$ = carry bit, $A$ = first input bit, $B$ = second input bit
When do you use: Half adder?::Use for adding the rightmost column, which has no carry in.
State the formula for: Full adder::$S = A \oplus B \oplus C_{in} \qquad C_{out} = A \cdot B + C_{in} \cdot (A \oplus B)$
In $S = A \oplus B \oplus C_{in} \qquad C_{out} = A \cdot B + C_{in} \cdot (A \oplus B)$, what does each symbol mean?::$S$ = sum bit, $C_{in}$ = carry from the column to the right, $C_{out}$ = carry to the column on the left
When do you use: Full adder?::Use for every column of a multi-bit adder.
State the formula for: Rows and functions::$\text{rows} = 2^{n} \qquad \text{functions} = 2^{2^{n}}$
In $\text{rows} = 2^{n} \qquad \text{functions} = 2^{2^{n}}$, what does each symbol mean?::$n$ = number of inputs
When do you use: Rows and functions?::Use for the size of a truth table. With 2 inputs there are 16 possible functions.
State the formula for: OR from NAND gates::$A + B = \overline{\overline{A} \cdot \overline{B}}$
In $A + B = \overline{\overline{A} \cdot \overline{B}}$, what does each symbol mean?::$A$ = first input, $B$ = second input
When do you use: OR from NAND gates?::Use to show that NAND is universal.

## Key facts
#flashcards/oc/ch08/facts
When is the output of an AND gate 1?::Only when all of its inputs are 1.
When is the output of a NOR gate 1?::Only when all of its inputs are 0.
How do OR and XOR differ?::When both inputs are 1, OR gives 1 and XOR gives 0.
How many rows are in the truth table for 4 inputs?::16.
Which two gates make a half adder?::XOR for the sum and AND for the carry.
What makes up a full adder?::Two half adders and an OR gate.
How do you make NOT from a NAND gate?::Connect the same signal to both inputs.
When does a D-type flip-flop change its output?::Only on the triggering edge of the clock, usually the rising edge.
Why is a ripple-carry adder slow for many bits?::Each column must wait for the carry from the one before it.
How many flip-flops are needed for a 16-bit register?::16, one for each bit.

## Explain why
#flashcards/oc/ch08/why
Why is NAND called a universal gate?::AND, OR and NOT can all be made from NAND gates, so any circuit can be built from NAND alone.
Why can a half adder not be used for every column of an addition?::It has only two inputs, so it cannot take in the carry from the previous column.
Why does a processor need a clock signal?::It keeps the parts in step, so that values are stored only after the circuits have settled.
Why simplify a circuit before building it?::Fewer gates cost less, use less power and give a shorter delay.
Why is a flip-flop described as memory?::Its output keeps the same value between clock edges, even when the input changes.

## True or false
#flashcards/oc/ch08/truefalse
True or false: A NAND gate gives 0 only when both inputs are 1.::True. It is the inverse of AND.
True or false: A truth table for 3 inputs has 6 rows.::False. It has $2^3 = 8$ rows.
True or false: Every logic circuit can be built from NOR gates alone.::True. NOR is universal, just as NAND is.
True or false: A half adder is made from two full adders.::False. It is the other way round: a full adder uses two half adders and an OR.
True or false: A D-type flip-flop copies D to Q whenever D changes.::False. It copies D only on the clock edge.
True or false: Two circuits with different gates can be logically equivalent.::True. They only need to have the same output for every input.
True or false: The output of a combinational circuit depends on past inputs.::False. That describes a sequential circuit.

## Quick questions
#flashcards/oc/ch08/mcq
Which gate gives 1 for the inputs 0, 0 and 0 for all other combinations?::NOR (NOR is 1 only when no input is 1.)
What is $Q = \overline{A \cdot B} + C$ when A = 1, B = 1 and C = 0?::0 ($A \cdot B = 1$, so its inverse is 0, and $0 + 0 = 0$.)
A full adder has inputs 1, 1 and carry in 1. What are the outputs?::Sum 1, carry 1 (The total is 3, which is $11_2$.)
How many NAND gates are needed to make one 2-input AND gate?::2 (One NAND, then a second one used as a NOT.)
Q is 0, D is 1 and the clock stays at 0. What happens to Q?::It stays at 0 (Without a rising edge the flip-flop holds its value.)
Which term represents the truth table row A = 1, B = 0, C = 1?::$A \cdot \overline{B} \cdot C$ (Inputs that are 0 in the row are inverted, and all are joined by AND.)
In which case do XOR and OR give different outputs?::Both inputs are 1 ($1 + 1 = 1$ for OR, but $1 \oplus 1 = 0$.)
A 4-bit ripple-carry adder adds 1001 and 0111. What are the 4 result bits?::0000 ($9 + 7 = 16$, so the sum bits are 0000 and the carry out is 1.)

## Cause and effect
#flashcards/oc/ch08/cause
What does this lead to: Both inputs of a NAND gate are joined together?::It behaves as a NOT gate.
What does this lead to: More columns are added to a ripple-carry adder?::The worst-case delay increases.
What does this lead to: D changes while the clock is steady?::Q keeps its old value.
What does this lead to: Both inputs of a half adder are 1?::The sum is 0 and the carry is 1.
What does this lead to: The clock runs too fast for the adder to settle?::A wrong value may be stored in the register.
What does this lead to: A circuit is replaced by an equivalent one with fewer gates?::It costs less and uses less power, with the same outputs.

## Common mistakes
#flashcards/oc/ch08/mistakes
What is wrong with: "XOR means "or", so 1 XOR 1 is 1."::XOR is exclusive: it gives 1 only when the inputs differ, so the answer is 0.
What is wrong with: "A full adder adds two whole numbers."::It adds three bits, which is one column. A row of them is needed for whole numbers.
What is wrong with: "$\overline{A \cdot B}$ is the same as $\overline{A} \cdot \overline{B}$."::They differ when only one input is 1. The first equals $\overline{A} + \overline{B}$.
What is wrong with: "In $A + B \cdot C$ the OR is done first."::AND comes before OR, so it means $A + (B \cdot C)$.
What is wrong with: "A flip-flop stores one byte."::It stores one bit; a byte needs eight.

## Sequences
#flashcards/oc/ch08/order
Put in order: From a problem to a circuit::List the inputs and outputs → Write a truth table for the behaviour wanted → Write an AND term for each row that gives 1 → Join the terms with OR → Simplify the expression → Draw the gates and check against the truth table
Put in order: Storing a result in a register::The inputs of the adder change → The signals ripple through the gates → The adder output settles and reaches the D inputs → The clock rises from 0 to 1 → Each flip-flop copies its D input to Q → Q holds the result until the next rising edge

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
