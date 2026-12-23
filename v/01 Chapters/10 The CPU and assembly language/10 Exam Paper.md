---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 10
page: "paper"
paper: "CH10"
marks: 58
type: "paper"
markscheme: "10 Mark Scheme"
chapters: [10]
tags: ["oc/paper", "oc/ch10"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 10"]]})
```

> [!tabs]
> [[10 Source Notes|Source]] [[10 Simple Notes|Simple]] [[10 Derivations|Proofs]] [[10 Flashcards|Flashcards]] [[10 Practice Questions|Questions]] **Paper** [[10 Mark Scheme|Mark scheme]] [[10 Definitions|Defs]] [[10 Equations|Eqns]] [[09 Exam Paper|◀ 9]] [[11 Exam Paper|11 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/10 The CPU and assembly language/10 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH10 · Chapter paper
> **Chapter 10: The CPU and assembly language**
> Time allowed: **1 hour** · Total: **58 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[10 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/10 The CPU and assembly language/10 Exam Paper.md", "code": "CH10", "mins": 60, "qs": [[1, 10], [2, 10], [3, 10], [4, 11], [5, 11], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH10", "paper": "01 Chapters/10 The CPU and assembly language/10 Exam Paper.md", "marks": 58, "mins": 60, "chapter": 10})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH10", "where": "paper", "marks": 58, "ms": "01 Chapters/10 The CPU and assembly language/10 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/10 The CPU and assembly language/10 Exam Paper.md", "ms": "01 Chapters/10 The CPU and assembly language/10 Mark Scheme.md", "code": "CH10", "marks": 58})
```

<span class="xq">1</span> This question is about **addressing modes**.

<span class="xp">(a)</span> In memory, location 22 holds 3, location 37 holds 45, location 40 holds 74, location 45 holds 5. The index register holds 3. A load instruction has the operand 37. What value is loaded with immediate addressing? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 197 instructions go through a 4-stage pipeline. Each stage takes one clock cycle and there are no stalls. How many cycles are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A processor has 14 address lines. How many different memory locations can it address? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> This program uses the Little Man Computer instructions. BRP branches when the accumulator is zero or positive.
```text
       INP
top    SUB  d
       BRP  show
       HLT
show   OUT
       BRA  top
d      DAT  6
```

The input is 28. List the numbers output, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> A program executes 8 billion instructions (8 × 10⁹) at an average of 5 clock cycles each on a 4 GHz processor. How long does it take in seconds? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **tracing assembly language**.

<span class="xp">(a)</span> This program uses the Little Man Computer instructions.
```text
       LDA  x
       ADD  y
       STA  z
       SUB  z
       ADD  y
       OUT
       HLT
x      DAT  6
y      DAT  4
z      DAT  16
```

What number is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A program executes 10 billion instructions (10 × 10⁹) at an average of 4 clock cycles each on a 1 GHz processor. How long does it take in seconds? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> 81 instructions each need 4 stages of one clock cycle. How many cycles are saved by using a 4-stage pipeline with no stalls? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A data bus is 16 bits wide. How many transfers are needed to move 296 bytes? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **processor speed**.

<span class="xp">(a)</span> A program executes 15 billion instructions (15 × 10⁹) at an average of 5 clock cycles each on a 4 GHz processor. How long does it take in seconds? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> This program uses the Little Man Computer instructions. BRP branches when the accumulator is zero or positive.
```text
       INP
top    SUB  d
       BRP  show
       HLT
show   OUT
       BRA  top
d      DAT  6
```

The input is 24. List the numbers output, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A data bus is 32 bits wide. How many transfers are needed to move 336 bytes? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> 81 instructions run in a 4-stage pipeline with one cycle per stage. 2 taken branches each waste 3 cycles through flushing, and there are no other stalls. How many cycles are needed? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **tracing assembly language**.

<span class="xp">(a)</span> This program uses the Little Man Computer instructions.
```text
       LDA  x
       ADD  x
       STA  z
       ADD  y
       ADD  x
       OUT
       HLT
x      DAT  7
y      DAT  24
z      DAT  13
```

What number is output? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A program executes 15 billion instructions (15 × 10⁹) at an average of 4 clock cycles each on a 2.5 GHz processor. How long does it take in seconds? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> This program uses the Little Man Computer instructions. BRP branches when the accumulator is zero or positive.
```text
       INP
top    SUB  d
       BRP  show
       HLT
show   OUT
       BRA  top
d      DAT  6
```

The input is 30. List the numbers output, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> In this program # marks an immediate value, and BNE branches if the values compared are not equal. The first register named in ADD, SUB and LSL receives the result.
```text
        MOV R0, #2
        MOV R1, #8
        MOV R2, #2
loop:   ADD R0, R0, R1
        SUB R2, R2, #1
        CMP R2, #0
        BNE loop
        HALT
```

What value is in R0 at the end? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **processor speed**.

<span class="xp">(a)</span> A program executes 4 billion instructions (4 × 10⁹) at an average of 2 clock cycles each on a 1 GHz processor. How long does it take in seconds? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> 91 instructions run in a 4-stage pipeline with one cycle per stage. 9 taken branches each waste 3 cycles through flushing, and there are no other stalls. How many cycles are needed? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> This program uses the Little Man Computer instructions. BRP branches when the accumulator is zero or positive.
```text
       INP
top    SUB  d
       BRP  show
       HLT
show   OUT
       BRA  top
d      DAT  3
```

The input is 9. List the numbers output, in order, separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A processor has 15 address lines. How many different memory locations can it address? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> In memory, location 27 holds 9, location 40 holds 17, location 48 holds 40, location 53 holds 92. The index register holds 5. A load instruction has the operand 48. What value is loaded with direct addressing? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company is choosing processors for a new range of battery-powered smart cameras. Discuss the features of the processor that it should consider. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
