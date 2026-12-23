---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 8
page: "source"
tags: ["oc/ch08", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 8"]]})
```

> [!tabs]
> **Source** [[08 Simple Notes|Simple]] [[08 Derivations|Proofs]] [[08 Flashcards|Flashcards]] [[08 Practice Questions|Questions]] [[08 Exam Paper|Paper]] [[08 Definitions|Defs]] [[08 Equations|Eqns]] [[07 Source Notes|◀ 7]] [[09 Source Notes|9 ▶]]

# 8 · Logic gates and circuits

> [!lede]
> The full notes for chapter 8, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 8 · Source Notes
> Written for this site from the AQA and OCR A-level Computer Science specifications; read alongside *Dive Into Systems* (Matthews, Newhall, Webb) and Isaac Computer Science, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 8, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 8})
```

## Contents
[[#8.1 The six gates|8.1]] · [[#8.2 From circuit to expression|8.2]] · [[#8.3 From truth table to circuit|8.3]] · [[#8.4 Universal gates|8.4]] · [[#8.5 Half adders and full adders|8.5]] · [[#8.6 Adding whole numbers|8.6]] · [[#8.7 Remembering a bit|8.7]]

## 8.1 The six gates

> [!sec]- Read 8.1
> A **logic gate** is a circuit that takes one or more binary inputs and gives a single binary output. A **truth table** lists the output of a circuit for every possible combination of its inputs. With $n$ inputs there are $2^n$ rows, and writing them in binary counting order makes sure none is missed.
>
> | A | B | A AND B | A OR B | A XOR B | A NAND B | A NOR B |
> |---|---|---|---|---|---|---|
> | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
> | 0 | 1 | 0 | 1 | 1 | 1 | 0 |
> | 1 | 0 | 0 | 1 | 1 | 1 | 0 |
> | 1 | 1 | 1 | 1 | 0 | 0 | 0 |
>
> NOT has one input and reverses it. In words:
> - **AND gate**: the output is 1 only when both inputs are 1. Written $A \cdot B$.
> - **OR gate**: the output is 1 when at least one input is 1. Written $A + B$.
> - **XOR gate**: the output is 1 when the inputs are different. Written $A \oplus B$.
> - **NAND gate**: AND followed by NOT. Written $\overline{A \cdot B}$.
> - **NOR gate**: OR followed by NOT. Written $\overline{A + B}$.
>
> OCR papers may use the symbols $\wedge$ for AND, $\vee$ for OR, $\neg$ for NOT and $\veebar$ for XOR, while AQA uses the dot, plus and overbar.
>
> In diagrams, AND has a flat back and a round front, OR has a curved back and a pointed front, and XOR is an OR with a second curved line at the back. NOT is a triangle. A small circle on an output means "inverted", so a NAND is an AND with a circle.


## 8.2 From circuit to expression

> [!sec]- Read 8.2
> To read a circuit, work from the inputs to the output and write down the expression at the output of each gate. The label on the last gate is the expression for the whole circuit.
>
> > [!example] Reading a circuit
> > Gate 1 is an AND with inputs A and B. Gate 2 is a NOT with input C. Gate 3 is an OR with inputs from gates 1 and 2, and gives Q.
> > Gate 1 gives $A \cdot B$.
> > Gate 2 gives $\overline{C}$.
> > Gate 3 gives $Q = A \cdot B + \overline{C}$.
> > When A = 1, B = 0 and C = 1: gate 1 gives 0, gate 2 gives 0, so Q = 0.
>
> To draw a circuit from an expression, work outwards from the innermost brackets. In a **Boolean expression**, NOT is applied before AND, and AND is applied before OR, so $A + B \cdot C$ means $A + (B \cdot C)$.
>
> A truth table can be produced by machine in the same way:
>
> ```python
> def q(a, b, c):
>     return (a & b) | (1 - c)
>
> print("A B C Q")
> for n in range(8):
>     a, b, c = n >> 2 & 1, n >> 1 & 1, n & 1
>     print(a, b, c, q(a, b, c))
> # the Q column reads 1 0 1 0 1 0 1 1
> ```
>
> When you do it on paper, add a column for the output of each gate. Those middle columns earn method marks and make mistakes easy to spot. Two circuits are **logically equivalent** if their outputs match in every row of the truth table, even when they use different gates.


## 8.3 From truth table to circuit

> [!sec]- Read 8.3
> Designers usually start from what the circuit should do, which gives a truth table. A circuit can always be found from it by the **sum of products** method: write an AND term for each row whose output is 1, then join the terms with OR. In each term, an input that is 0 in that row is inverted.
>
> > [!example] A majority voter
> > Q is 1 when at least two of A, B and C are 1. The rows with Q = 1 are 011, 101, 110 and 111.
> > The terms are $\overline{A}BC$, $A\overline{B}C$, $AB\overline{C}$ and $ABC$.
> > So $Q = \overline{A}BC + A\overline{B}C + AB\overline{C} + ABC$.
> > Using the methods of chapter 9 this simplifies to $Q = AB + BC + AC$.
>
> The first expression needs three NOT gates, four 3-input ANDs and one 4-input OR, which is 8 gates. The simplified one needs three 2-input ANDs and one 3-input OR, which is 4. Fewer gates means lower cost, less power, less heat and often a faster circuit, because the signal passes through fewer stages.
>
> ```python
> rows = []
> for n in range(8):
>     a, b, c = n >> 2 & 1, n >> 1 & 1, n & 1
>     if a + b + c >= 2:
>         rows.append(format(n, "03b"))
>     simple = (a & b) | (b & c) | (a & c)
>     assert simple == (1 if a + b + c >= 2 else 0)
> print(rows)     # ['011', '101', '110', '111']
> ```
>
> This method shows something important: AND, OR and NOT together are enough to build every possible Boolean function, however many inputs it has.


## 8.4 Universal gates

> [!sec]- Read 8.4
> A **universal gate** is one from which every other gate, and so every circuit, can be made. NAND is universal, and so is NOR. Factories take advantage of this, as a chip made from one kind of gate is simpler and cheaper to produce.
>
> | Gate wanted | Made from NAND | NAND gates |
> |---|---|---|
> | NOT A | A NAND A | 1 |
> | A AND B | (A NAND B) then NOT | 2 |
> | A OR B | (NOT A) NAND (NOT B) | 3 |
> | A XOR B | shared-gate arrangement | 4 |
>
> > [!example] Showing that OR can be made from NAND
> > Start with $\overline{A}$ (one NAND) and $\overline{B}$ (another NAND).
> > NAND them together: $\overline{\overline{A} \cdot \overline{B}}$.
> > By De Morgan's law (chapter 9) this equals $A + B$.
> > Check the row A = 0, B = 0: both inverters give 1, and 1 NAND 1 = 0, which is right for OR.
>
> ```python
> def nand(a, b):
>     return 1 - (a & b)
>
> def xor(a, b):
>     m = nand(a, b)
>     return nand(nand(a, m), nand(b, m))
>
> print([xor(a, b) for a in (0, 1) for b in (0, 1)])   # [0, 1, 1, 0]
> ```
>
> The four-gate XOR uses the output of its first NAND twice. Once a signal exists, it can be sent to as many gates as needed (up to an electrical limit), so sharing a middle result saves gates.


## 8.5 Half adders and full adders

> [!sec]- Read 8.5
> Adding two bits gives a sum and a carry. From the table for $A + B$, the sum is 1 when the inputs differ and the carry is 1 when both are 1. So a **half adder** adds two bits using one XOR gate for the sum and one AND gate for the carry.
>
> A half adder has no way of accepting a carry from the column to its right. A **full adder** adds three bits, two data bits and a carry in, and gives a sum and a carry out.
>
> | A | B | Cin | Cout | S |
> |---|---|---|---|---|
> | 0 | 0 | 0 | 0 | 0 |
> | 0 | 0 | 1 | 0 | 1 |
> | 0 | 1 | 0 | 0 | 1 |
> | 0 | 1 | 1 | 1 | 0 |
> | 1 | 0 | 0 | 0 | 1 |
> | 1 | 0 | 1 | 1 | 0 |
> | 1 | 1 | 0 | 1 | 0 |
> | 1 | 1 | 1 | 1 | 1 |
>
> It is built from two half adders and an OR gate. The first half adder adds A and B. The second adds Cin to that sum, giving S. The OR gate combines the two carries. The equations are $S = A \oplus B \oplus C_{in}$ and $C_{out} = A \cdot B + C_{in} \cdot (A \oplus B)$.
>
> > [!example] Full adder with A = 1, B = 0, Cin = 1
> > First half adder: sum $1 \oplus 0 = 1$, carry $1 \cdot 0 = 0$.
> > Second half adder: sum $1 \oplus 1 = 0$, carry $1 \cdot 1 = 1$.
> > OR gate: $0 + 1 = 1$.
> > So S = 0 and Cout = 1, which is $10_2 = 2$, as expected for $1 + 0 + 1$.


## 8.6 Adding whole numbers

> [!sec]- Read 8.6
> To add two $n$-bit numbers, full adders are joined in a row, with the carry out of each one connected to the carry in of the next. This is a **ripple-carry adder**. The first carry in is 0, or a half adder can be used for the rightmost column.
>
> ```python
> def full_adder(a, b, cin):
>     s = a ^ b ^ cin
>     cout = (a & b) | (cin & (a ^ b))
>     return s, cout
>
> def add(x, y, n=4):
>     carry, result = 0, 0
>     for i in range(n):
>         s, carry = full_adder(x >> i & 1, y >> i & 1, carry)
>         result += s << i
>     return result, carry
>
> print(add(5, 6))     # (11, 0)
> print(add(12, 7))    # (3, 1)
> ```
>
> The second call shows overflow: $12 + 7 = 19$, which does not fit in 4 bits, so 3 is left with a carry out of 1 (and $16 + 3 = 19$).
>
> The weakness is speed. Every gate has a small **propagation delay**, the time between an input changing and the output settling. The last column cannot be right until the carry has passed through all the earlier ones, so the delay grows in proportion to $n$. Real processors use cleverer circuits that work out carries ahead of time (chapter 27).
>
> The same hardware can subtract. Invert each bit of the second number using XOR gates, and set the first carry in to 1. This adds the two's complement of the second number, exactly as in chapter 5.


## 8.7 Remembering a bit

> [!sec]- Read 8.7
> All the circuits so far are **combinational circuits**, in which the output depends only on the present inputs. A **sequential circuit** has memory, so its output depends on past inputs as well. The basic memory unit is the **flip-flop**, which stores one bit.
>
> An **edge-triggered D-type flip-flop** has a data input D, a clock input and an output Q. When the clock signal changes from 0 to 1 (the rising edge), the value of D at that moment is copied to Q. At all other times Q keeps its value, whatever D does.
>
> > [!example] Tracing a D-type flip-flop
> > Q starts at 0. At four rising edges in turn, D is 1, 1, 0, 1.
> > After edge 1, Q = 1. After edge 2, Q = 1. After edge 3, Q = 0. After edge 4, Q = 1.
> > If D changes to 0 and back to 1 between edges 1 and 2, Q does not change, because no edge took place.
>
> The **clock** gives a regular stream of pulses that keeps all the parts of a computer in step. Waiting for the edge means that the adders have time to settle before their result is stored, so half-finished values are never saved.
>
> Eight flip-flops with a shared clock form an 8-bit **register**, and static RAM is built from similar storage cells. So the two halves of a processor come from this chapter: combinational circuits do the calculations, and flip-flops hold the values between steps. Chapter 28 puts them together. AQA and OCR both expect you to know the purpose of the D-type flip-flop, but not its internal wiring.

## Key Terms

[[08 Definitions#Logic gate|logic gate]], [[08 Definitions#Truth table|truth table]], [[08 Definitions#NAND gate|nand gate]], [[08 Definitions#NOR gate|nor gate]], [[08 Definitions#XOR gate|xor gate]], [[08 Definitions#Universal gate|universal gate]], [[08 Definitions#Sum of products|sum of products]], [[08 Definitions#Half adder|half adder]], [[08 Definitions#Full adder|full adder]], [[08 Definitions#Ripple-carry adder|ripple-carry adder]], [[08 Definitions#Propagation delay|propagation delay]], [[08 Definitions#D-type flip-flop|d-type flip-flop]], [[08 Definitions#Combinational circuit|combinational circuit]], [[08 Definitions#Sequential circuit|sequential circuit]]

## Summary

A handful of simple gates can be wired together to compute any true/false function, to add numbers and to remember a bit.

---
Worked problems are in [[08 Practice Questions]] and the chapter paper is [[08 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 8})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 8, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
