---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 27
page: "questions"
tags: ["oc/ch27", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 27"]]})
```

> [!tabs]
> [[27 Source Notes|Source]] [[27 Simple Notes|Simple]] [[27 Derivations|Proofs]] [[27 Flashcards|Flashcards]] **Questions** [[27 Exam Paper|Paper]] [[27 Definitions|Defs]] [[27 Equations|Eqns]] [[26 Practice Questions|◀ 26]] [[28 Practice Questions|28 ▶]]

# 27 · Practice Questions

> [!lede]
> 30 questions for chapter 27

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 27})
```

> [!list]- Show all 30 questions as one long list (for searching or printing)
> ### Question 27-1
> State the function of a multiplexer and of a decoder. [2]
>
> > [!mine]- Mark scheme
> > - A multiplexer connects one chosen data input to its output ✓
> > - A decoder turns on the one output that matches its binary input ✓
>
>
> ### Question 27-2
> Compare a D latch with a D flip-flop. [3]
>
> > [!mine]- Mark scheme
> > - Both store one bit ✓
> > - A latch is level-sensitive, so its output follows the input while it is enabled ✓
> > - A flip-flop is edge-triggered, so it changes only at the clock edge ✓
>
>
> ### Question 27-3
> Explain why a carry-lookahead adder is faster than a ripple-carry adder and state its disadvantage. [4]
>
> > [!mine]- Mark scheme
> > - In a ripple-carry adder each stage waits for the carry from the stage before ✓
> > - Its delay grows in proportion to the number of bits ✓
> > - Carry-lookahead uses generate and propagate signals to find carries in parallel ✓
> > - It needs more gates and wiring ✓
>
>
> ### Question 27-4
> Describe how a D flip-flop can be built from two D latches. [3]
>
> > [!mine]- Mark scheme
> > - The two latches are connected in series ✓
> > - Their enables are opposite phases of the clock ✓
> > - At the edge the first latch freezes and the second passes the frozen value to the output ✓
>
>
> ### Question 27-5
> Why does carry-lookahead make an adder faster? [3]
>
> > [!mine]- Model answer
> > It calculates carries directly from the generate and propagate signals of many columns at once, so a column does not wait for the one before.
>
>
> ### Question 27-6
> Why do processors use flip-flops and not simple latches for a counter's register? [2]
>
> > [!mine]- Model answer
> > While a latch is enabled, the new value could travel round the feedback loop and change again. A flip-flop samples once per clock edge.
>
>
> ### Question 27-7
> Why is the input combination S = R = 1 avoided in an SR latch? [2]
>
> > [!mine]- Model answer
> > Both outputs become 0, so they are no longer opposites. If both inputs then fall together, the final state cannot be predicted.
>
>
> ### Question 27-8
> Why must the clock period be longer than the critical path delay? [3]
>
> > [!mine]- Model answer
> > The slowest signal must settle and be stable for the setup time before the next edge, or a wrong value is stored.
>
>
> ### Question 27-9
> Why is a multiplexer able to implement any truth table? [2]
>
> > [!mine]- Model answer
> > The input variables select one data line, and each data line can be wired to the required output for that row.
>
>
> ### Question 27-10
> True or false? The output of a combinational circuit can depend on its earlier inputs. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** That needs memory, which makes a circuit sequential.
>
>
> ### Question 27-11
> True or false? A decoder has exactly one active output for each input value. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Each output recognises one input pattern.
>
>
> ### Question 27-12
> True or false? Doubling the width of a ripple-carry adder roughly doubles its delay. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The carry must pass through twice as many stages.
>
>
> ### Question 27-13
> True or false? A D latch and a D flip-flop always behave in the same way. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The latch follows its input all the time it is enabled, while the flip-flop samples only at an edge.
>
>
> ### Question 27-14
> True or false? A register with write enable 0 loses its value at the next clock edge. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Its old output is fed back and stored again.
>
>
> ### Question 27-15
> True or false? Metastability can be removed completely by using two flip-flops in series. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** This makes a failure extremely unlikely, but the probability is never exactly zero.
>
>
> ### Question 27-16
> True or false? Splitting a long logic path with a register can allow a higher clock frequency. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Each cycle then has to cover only part of the path.
>
>
> ### Question 27-17
> A circuit must choose one of 4 words of 1 bit each. It is built only from 1-bit 2-to-1 multiplexers arranged as a tree for each bit. How many 2-to-1 multiplexers are needed? [2]
>
> > [!mine]- Worked answer
> > One 4-to-1 multiplexer for a single bit needs 2 + 1 = 3 of them.
> > For 1 bits this is 3 x 1 = 3.
> > **Answer: $3$**
>
>
> ### Question 27-18
> A memory has 256 words of 18 bits. A decoder selects one word line from the binary address. How many address bits does the decoder need? [2]
>
> > [!mine]- Worked answer
> > n address bits select 2^n lines.
> > 2^8 = 256, so 8 bits are needed.
> > **Answer: $8$**
>
>
> ### Question 27-19
> A 5-bit adder and subtractor has a control line M (0 = add, 1 = subtract). Its inputs are A = 10101, B = 01100 and M = 1. What is the 5-bit result? [3]
>
> > [!mine]- Worked answer
> > M = 1, so the adder receives B inverted: 10011, with a first carry in of 1.
> > 10101 + 10011 + 1 = 101001.
> > Keeping 5 bits gives 01001.
> > **Answer: $\texttt{01001}$**
>
>
> ### Question 27-20
> In a 32-bit ripple-carry adder the first stage produces its carry out 59 ps after the inputs arrive. Every later stage produces its carry out 38 ps after its carry in is ready. How many picoseconds pass before the final carry out is ready? [2]
>
> > [!mine]- Worked answer
> > The first stage takes 59 ps.
> > The other 31 stages add 31 x 38 = 1178 ps.
> > The total is 59 + 1178 = 1237 ps.
> > **Answer: $1{,}237$**
>
>
> ### Question 27-21
> Between two registers there are two logic paths. One has blocks with delays 410 ps in series, and the other has 380, 310 ps in series. The clock-to-Q delay is 65 ps and the setup time is 30 ps. What is the maximum clock frequency in GHz? (Give 3 significant figures.) [3]
>
> > [!mine]- Worked answer
> > The path delays are 410 ps and 690 ps, so the critical path is 690 ps.
> > The shortest period is 65 + 690 + 30 = 785 ps.
> > The frequency is 1000 / 785 = 1.274 GHz.
> > **Answer: $1.274\text{ GHz}$**
>
>
> ### Question 27-22
> An SR latch starts with Q = 0. Its inputs take these values of (S, R) in order: (1, 0), (0, 1), (1, 0), (1, 0), (0, 1), (0, 1), (0, 0). Give Q after each one, separated by commas. [3]
>
> > [!mine]- Worked answer
> > (1, 0) sets Q to 1, (0, 1) resets it to 0, and (0, 0) holds the old value.
> > Q is 1, 0, 1, 1, 0, 0, 0.
> > **Answer: $\texttt{1,\ 0,\ 1,\ 1,\ 0,\ 0,\ 0}$**
>
>
> ### Question 27-23
> A 3-bit register holds 7. At every rising clock edge it loads its own output plus 3, and any carry out of the top bit is lost. What value (in decimal) does it hold after 7 edges? [3]
>
> > [!mine]- Worked answer
> > Without a limit it would hold 7 + 7 x 3 = 28.
> > A 3-bit register works modulo 8.
> > 28 mod 8 = 4.
> > **Answer: $4$**
>
>
> ### Question 27-24
> An 8-to-1 multiplexer has data inputs D0 to D7 equal to 0, 1, 1, 1, 1, 1, 1, 1. The select lines are S2 = 1, S1 = 1, S0 = 1, with S2 the most significant. Which data input is selected? Give its number. [2]
>
> > [!mine]- Worked answer
> > The select lines form the binary number 111.
> > This is 7, so D7 is connected to the output (value 1).
> > **Answer: $7$**
>
>
> ### Question 27-25
> A memory has 32 words of 30 bits. A decoder selects one word line from the binary address. How many address bits does the decoder need? [2]
>
> > [!mine]- Worked answer
> > n address bits select 2^n lines.
> > 2^5 = 32, so 5 bits are needed.
> > **Answer: $5$**
>
>
> ### Question 27-26
> An 8-bit adder and subtractor has a control line M (0 = add, 1 = subtract). Its inputs are A = 01000101, B = 01000111 and M = 1. What is the 8-bit result? [3]
>
> > [!mine]- Worked answer
> > M = 1, so the adder receives B inverted: 10111000, with a first carry in of 1.
> > 01000101 + 10111000 + 1 = 11111110.
> > Keeping 8 bits gives 11111110.
> > **Answer: $\texttt{11111110}$**
>
>
> ### Question 27-27
> In a 64-bit ripple-carry adder the first stage produces its carry out 40 ps after the inputs arrive. Every later stage produces its carry out 30 ps after its carry in is ready. How many picoseconds pass before the final carry out is ready? [2]
>
> > [!mine]- Worked answer
> > The first stage takes 40 ps.
> > The other 63 stages add 63 x 30 = 1890 ps.
> > The total is 40 + 1890 = 1930 ps.
> > **Answer: $1{,}930$**
>
>
> ### Question 27-28
> Between two registers there are two logic paths. One has blocks with delays 370 ps in series, and the other has 280, 140 ps in series. The clock-to-Q delay is 20 ps and the setup time is 50 ps. What is the maximum clock frequency in GHz? (Give 3 significant figures.) [3]
>
> > [!mine]- Worked answer
> > The path delays are 370 ps and 420 ps, so the critical path is 420 ps.
> > The shortest period is 20 + 420 + 50 = 490 ps.
> > The frequency is 1000 / 490 = 2.041 GHz.
> > **Answer: $2.041\text{ GHz}$**
>
>
> ### Question 27-29
> An SR latch starts with Q = 0. Its inputs take these values of (S, R) in order: (0, 1), (1, 0), (1, 0), (0, 0), (1, 0), (0, 0). Give Q after each one, separated by commas. [3]
>
> > [!mine]- Worked answer
> > (1, 0) sets Q to 1, (0, 1) resets it to 0, and (0, 0) holds the old value.
> > Q is 0, 1, 1, 1, 1, 1.
> > **Answer: $\texttt{0,\ 1,\ 1,\ 1,\ 1,\ 1}$**
>
>
> ### Question 27-30
> A finite state machine has 213 states, and each state is stored as a different binary number. What is the smallest number of flip-flops that can hold the state? [2]
>
> > [!mine]- Worked answer
> > 2^7 = 128 is less than 213, and 2^8 = 256 is enough.
> > 8 flip-flops are needed.
> > **Answer: $8$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
