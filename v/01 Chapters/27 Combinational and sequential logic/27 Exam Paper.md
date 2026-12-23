---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 27
page: "paper"
paper: "CH27"
marks: 58
type: "paper"
markscheme: "27 Mark Scheme"
chapters: [27]
tags: ["oc/paper", "oc/ch27"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 27"]]})
```

> [!tabs]
> [[27 Source Notes|Source]] [[27 Simple Notes|Simple]] [[27 Derivations|Proofs]] [[27 Flashcards|Flashcards]] [[27 Practice Questions|Questions]] **Paper** [[27 Mark Scheme|Mark scheme]] [[27 Definitions|Defs]] [[27 Equations|Eqns]] [[26 Exam Paper|◀ 26]] [[28 Exam Paper|28 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/27 Combinational and sequential logic/27 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH27 · Chapter paper
> **Chapter 27: Combinational and sequential logic**
> Time allowed: **1 hour** · Total: **58 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[27 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/27 Combinational and sequential logic/27 Exam Paper.md", "code": "CH27", "mins": 60, "qs": [[1, 10], [2, 12], [3, 10], [4, 11], [5, 10], [6, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH27", "paper": "01 Chapters/27 Combinational and sequential logic/27 Exam Paper.md", "marks": 58, "mins": 60, "chapter": 27})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH27", "where": "paper", "marks": 58, "ms": "01 Chapters/27 Combinational and sequential logic/27 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/27 Combinational and sequential logic/27 Exam Paper.md", "ms": "01 Chapters/27 Combinational and sequential logic/27 Mark Scheme.md", "code": "CH27", "marks": 58})
```

<span class="xq">1</span> This question is about **multiplexers**.

<span class="xp">(a)</span> A circuit must choose one of 8 words of 1 bit each. It is built only from 1-bit 2-to-1 multiplexers arranged as a tree for each bit. How many 2-to-1 multiplexers are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> In a 16-bit ripple-carry adder the first stage produces its carry out 52 ps after the inputs arrive. Every later stage produces its carry out 13 ps after its carry in is ready. How many picoseconds pass before the final carry out is ready? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Between two registers there are two logic paths. One has blocks with delays 80, 200, 430 ps in series, and the other has 50, 360 ps in series. The clock-to-Q delay is 55 ps and the setup time is 70 ps. What is the maximum clock frequency in GHz? (Give 3 significant figures.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> An SR latch starts with Q = 0. Its inputs take these values of (S, R) in order: (0, 0), (0, 1), (0, 0), (0, 1), (0, 0), (0, 1). Give Q after each one, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **state machines**.

<span class="xp">(a)</span> A 3-bit register holds 5. At every rising clock edge it loads its own output plus 7, and any carry out of the top bit is lost. What value (in decimal) does it hold after 15 edges? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A circuit must choose one of 8 words of 4 bits each. It is built only from 1-bit 2-to-1 multiplexers arranged as a tree for each bit. How many 2-to-1 multiplexers are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> In a 64-bit ripple-carry adder the first stage produces its carry out 36 ps after the inputs arrive. Every later stage produces its carry out 41 ps after its carry in is ready. How many picoseconds pass before the final carry out is ready? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A memory has 128 words of 50 bits. A decoder selects one word line from the binary address. How many address bits does the decoder need? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A 5-bit register holds 3. At every rising clock edge it loads its own output plus 5, and any carry out of the top bit is lost. What value (in decimal) does it hold after 16 edges? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **latches and flip-flops**.

<span class="xp">(a)</span> An SR latch starts with Q = 0. Its inputs take these values of (S, R) in order: (0, 1), (0, 0), (0, 0), (1, 0), (1, 0), (1, 0). Give Q after each one, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A 5-bit register holds 0. At every rising clock edge it loads its own output plus 3, and any carry out of the top bit is lost. What value (in decimal) does it hold after 6 edges? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> In an 8-bit ripple-carry adder the first stage produces its carry out 55 ps after the inputs arrive. Every later stage produces its carry out 38 ps after its carry in is ready. How many picoseconds pass before the final carry out is ready? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> An 8-to-1 multiplexer has data inputs D0 to D7 equal to 0, 1, 1, 1, 1, 1, 0, 0. The select lines are S2 = 1, S1 = 1, S0 = 1, with S2 the most significant. Which data input is selected? Give its number. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **adders**.

<span class="xp">(a)</span> A 5-bit adder and subtractor has a control line M (0 = add, 1 = subtract). Its inputs are A = 00111, B = 10100 and M = 0. What is the 5-bit result? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An 8-to-1 multiplexer has data inputs D0 to D7 equal to 1, 1, 0, 0, 1, 1, 1, 0. The select lines are S2 = 0, S1 = 1, S0 = 0, with S2 the most significant. Which data input is selected? Give its number. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A 4-bit register holds 0. At every rising clock edge it loads its own output plus 3, and any carry out of the top bit is lost. What value (in decimal) does it hold after 15 edges? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Between two registers there are two logic paths. One has blocks with delays 180, 50, 140 ps in series, and the other has 160, 150 ps in series. The clock-to-Q delay is 55 ps and the setup time is 75 ps. What is the maximum clock frequency in GHz? (Give 3 significant figures.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **state machines**.

<span class="xp">(a)</span> A 3-bit register holds 1. At every rising clock edge it loads its own output plus 1, and any carry out of the top bit is lost. What value (in decimal) does it hold after 23 edges? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An SR latch starts with Q = 0. Its inputs take these values of (S, R) in order: (0, 1), (1, 0), (1, 0), (0, 1), (1, 0), (0, 1). Give Q after each one, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A memory has 64 words of 1 bit. A decoder selects one word line from the binary address. How many address bits does the decoder need? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> In a 32-bit ripple-carry adder the first stage produces its carry out 49 ps after the inputs arrive. Every later stage produces its carry out 26 ps after its carry in is ready. How many picoseconds pass before the final carry out is ready? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Explain why digital systems are normally built as synchronous circuits, and discuss what limits their speed. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
