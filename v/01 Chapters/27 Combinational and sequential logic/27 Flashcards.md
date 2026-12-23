---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 27
page: "flashcards"
tags: ["oc/ch27", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 27"]]})
```

> [!tabs]
> [[27 Source Notes|Source]] [[27 Simple Notes|Simple]] [[27 Derivations|Proofs]] **Flashcards** [[27 Practice Questions|Questions]] [[27 Exam Paper|Paper]] [[27 Definitions|Defs]] [[27 Equations|Eqns]] [[26 Flashcards|◀ 26]] [[28 Flashcards|28 ▶]]

# 27 · Flashcards

> [!lede]
> 85 flashcards for chapter 27. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch27/definitions
Define: Combinational circuit::A circuit whose outputs depend only on its present inputs.
Define: Sequential circuit::A circuit with memory, whose outputs depend on present and past inputs.
Define: Multiplexer::A circuit that uses its select lines to connect one of several data inputs to its output.
Define: Decoder::A circuit that turns on exactly one of its 2^n outputs, chosen by an n-bit input.
Define: Full adder::A circuit that adds two bits and a carry in, giving a sum bit and a carry out.
Define: Ripple-carry adder::A row of full adders in which each carry out feeds the carry in of the next stage.
Define: Propagation delay::The longest time from a change of a circuit's inputs until its outputs have settled.
Define: Critical path::The slowest route through a circuit from an input to an output.
Define: D latch::A one-bit store whose output follows its data input while it is enabled and holds its value otherwise.
Define: D flip-flop::A one-bit store that copies its data input to its output only on a clock edge.
Define: Register::A row of flip-flops with a common clock that stores one word.
Define: Setup time::The time for which data must be stable before the clock edge.
Define: Hold time::The time for which data must stay stable after the clock edge.

## Name the term
#flashcards/oc/ch27/terms
Which term means: A circuit whose outputs depend only on its present inputs.::Combinational circuit
Which term means: A circuit with memory, whose outputs depend on present and past inputs.::Sequential circuit
Which term means: A circuit that uses its select lines to connect one of several data inputs to its output.::Multiplexer
Which term means: A circuit that turns on exactly one of its 2^n outputs, chosen by an n-bit input.::Decoder
Which term means: A circuit that adds two bits and a carry in, giving a sum bit and a carry out.::Full adder
Which term means: A row of full adders in which each carry out feeds the carry in of the next stage.::Ripple-carry adder
Which term means: The longest time from a change of a circuit's inputs until its outputs have settled.::Propagation delay
Which term means: The slowest route through a circuit from an input to an output.::Critical path
Which term means: A one-bit store whose output follows its data input while it is enabled and holds its value otherwise.::D latch
Which term means: A one-bit store that copies its data input to its output only on a clock edge.::D flip-flop
Which term means: A row of flip-flops with a common clock that stores one word.::Register
Which term means: The time for which data must be stable before the clock edge.::Setup time
Which term means: The time for which data must stay stable after the clock edge.::Hold time

## Equations
#flashcards/oc/ch27/equations
State the formula for: 2-to-1 multiplexer::$Y = \overline{S}\cdot D_0 + S\cdot D_1$
In $Y = \overline{S}\cdot D_0 + S\cdot D_1$, what does each symbol mean?::$Y$ = output, $S$ = select line, $D_0$ = input chosen when $S$ is 0, $D_1$ = input chosen when $S$ is 1
When do you use: 2-to-1 multiplexer?::Use for one-bit selection. Repeat it for each bit of a word.
State the formula for: Full adder::$S = A\oplus B\oplus C_{in},\qquad C_{out} = A\cdot B + C_{in}\cdot(A\oplus B)$
In $S = A\oplus B\oplus C_{in},\qquad C_{out} = A\cdot B + C_{in}\cdot(A\oplus B)$, what does each symbol mean?::$A$ = first bit, $B$ = second bit, $C_{in}$ = carry in, $S$ = sum bit, $C_{out}$ = carry out
When do you use: Full adder?::Use for each column of a binary adder.
State the formula for: Subtraction with an adder::$A - B = A + \overline{B} + 1$
In $A - B = A + \overline{B} + 1$, what does each symbol mean?::$\overline{B}$ = $B$ with every bit inverted
When do you use: Subtraction with an adder?::Use when one adder must both add and subtract in two's complement. The 1 enters through the first carry in.
State the formula for: Minimum clock period::$T_{clk} \ge t_{cq} + t_{logic} + t_{su}$
In $T_{clk} \ge t_{cq} + t_{logic} + t_{su}$, what does each symbol mean?::$T_{clk}$ = clock period, $t_{cq}$ = clock-to-Q delay, $t_{logic}$ = longest logic delay between registers, $t_{su}$ = setup time
When do you use: Minimum clock period?::Use when finding the maximum frequency, which is $1/T_{clk}$.
State the formula for: Hold condition::$t_{cq} + t_{short} \ge t_h$
In $t_{cq} + t_{short} \ge t_h$, what does each symbol mean?::$t_{short}$ = shortest logic delay between registers, $t_h$ = hold time
When do you use: Hold condition?::Use when checking that new data does not arrive too early.

## Key facts
#flashcards/oc/ch27/facts
How many select lines does a 16-to-1 multiplexer need?::4, because 2 to the power 4 is 16.
How many outputs does a 5-bit decoder have, and how many are on at once?::32 outputs, with exactly one on.
What are the sum and carry of a half adder?::The sum is A XOR B and the carry is A AND B.
How does an adder subtract B from A?::It inverts every bit of B and sets the first carry in to 1.
How is signed overflow detected in an adder?::The carry into the top bit is XORed with the carry out of it.
Why is a ripple-carry adder slow?::In the worst case a carry must travel through every stage.
What does an SR latch do when S = R = 0?::It holds its stored value.
What is the difference between a latch and a flip-flop?::A latch is transparent while enabled. A flip-flop changes only at a clock edge.
What limits the clock frequency of a synchronous circuit?::Its critical path plus the clock-to-Q delay and setup time.
Can a slower clock fix a hold violation?::No, because the hold condition does not depend on the clock period.
How many flip-flops does a state machine with 10 states need at least?::4, because 3 bits give only 8 states.

## Explain why
#flashcards/oc/ch27/why
Why does carry-lookahead make an adder faster?::It calculates carries directly from the generate and propagate signals of many columns at once, so a column does not wait for the one before.
Why do processors use flip-flops and not simple latches for a counter's register?::While a latch is enabled, the new value could travel round the feedback loop and change again. A flip-flop samples once per clock edge.
Why is the input combination S = R = 1 avoided in an SR latch?::Both outputs become 0, so they are no longer opposites. If both inputs then fall together, the final state cannot be predicted.
Why must the clock period be longer than the critical path delay?::The slowest signal must settle and be stable for the setup time before the next edge, or a wrong value is stored.
Why is a multiplexer able to implement any truth table?::The input variables select one data line, and each data line can be wired to the required output for that row.

## True or false
#flashcards/oc/ch27/truefalse
True or false: The output of a combinational circuit can depend on its earlier inputs.::False. That needs memory, which makes a circuit sequential.
True or false: A decoder has exactly one active output for each input value.::True. Each output recognises one input pattern.
True or false: Doubling the width of a ripple-carry adder roughly doubles its delay.::True. The carry must pass through twice as many stages.
True or false: A D latch and a D flip-flop always behave in the same way.::False. The latch follows its input all the time it is enabled, while the flip-flop samples only at an edge.
True or false: A register with write enable 0 loses its value at the next clock edge.::False. Its old output is fed back and stored again.
True or false: Metastability can be removed completely by using two flip-flops in series.::False. This makes a failure extremely unlikely, but the probability is never exactly zero.
True or false: Splitting a long logic path with a register can allow a higher clock frequency.::True. Each cycle then has to cover only part of the path.

## Quick questions
#flashcards/oc/ch27/mcq
A multiplexer has 8 data inputs. How many select lines does it need?::3 (2 to the power 3 is 8.)
What is stored by a D flip-flop just after a rising edge?::The value that D had at the edge (It samples D at the edge. Following D while the clock is high is the behaviour of a latch.)
An adder is used to work out A - B. What must happen?::B is inverted and the first carry in is 1 (Two's complement gives A - B = A + NOT B + 1.)
A circuit has clock-to-Q 40 ps, longest logic path 300 ps and setup time 60 ps. What is the shortest clock period?::400 ps (All three times are added: 40 + 300 + 60.)
A 4-bit adder adds 0111 and 0001 as signed numbers. What is the result?::1000 with overflow (7 + 1 is 8, which cannot be held in 4-bit two's complement, so 1000 means -8 and overflow is set.)
What does a D latch do while its enable input is 1?::Its output follows its data input (The latch is transparent while enabled.)
Which change will fix a hold time violation?::Adding delay to the shortest logic path (The hold condition compares the shortest path with the hold time. The clock period does not appear in it.)
How many full adders does a 16-bit ripple-carry adder with a carry in use?::16 (Each bit position needs one full adder.)

## Cause and effect
#flashcards/oc/ch27/cause
What does this lead to: The clock period is shorter than the critical path plus the flip-flop delays?::A wrong value may be stored (a setup violation)
What does this lead to: A path between two flip-flops is too short?::New data can arrive before the hold time ends
What does this lead to: An input changes exactly at the clock edge?::The flip-flop may become metastable
What does this lead to: The adder is made twice as wide with ripple carry?::The worst-case delay roughly doubles
What does this lead to: The enable of a D latch falls to 0?::The latch holds the last value of D
What does this lead to: Subtract is chosen but the first carry in stays 0?::The answer is one too small

## Common mistakes
#flashcards/oc/ch27/mistakes
What is wrong with: "A flip-flop follows its input for as long as the clock is high."::That is a latch. A flip-flop samples its input only at the edge.
What is wrong with: "Lowering the clock speed fixes every timing problem."::It fixes setup violations only. Hold violations do not depend on the clock period.
What is wrong with: "An 8-input multiplexer needs 8 select lines."::It needs 3, because 3 bits can name 8 inputs.
What is wrong with: "A carry out of the top bit always means signed overflow."::Signed overflow happens when the carries into and out of the top bit are different.
What is wrong with: "A ripple-carry adder adds all columns at the same time, so its delay does not depend on its width."::The later columns must wait for the carry, so the delay grows with the width.

## Sequences
#flashcards/oc/ch27/order
Put in order: One clock cycle in a synchronous circuit::The rising clock edge arrives → The flip-flops capture their inputs → After the clock-to-Q delay the new outputs appear → The new values travel through the combinational logic → The slowest path settles → The data stays stable for the setup time before the next edge
Put in order: Subtracting with a 4-bit adder::Set the subtract control line to 1 → Invert each bit of B with an XOR gate → Feed 1 into the first carry in → Add the columns from right to left → Compare the carries into and out of the top bit to detect overflow

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
