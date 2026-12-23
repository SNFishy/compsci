---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 28
page: "paper"
paper: "CH28"
marks: 58
type: "paper"
markscheme: "28 Mark Scheme"
chapters: [28]
tags: ["oc/paper", "oc/ch28"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 28"]]})
```

> [!tabs]
> [[28 Source Notes|Source]] [[28 Simple Notes|Simple]] [[28 Derivations|Proofs]] [[28 Flashcards|Flashcards]] [[28 Practice Questions|Questions]] **Paper** [[28 Mark Scheme|Mark scheme]] [[28 Definitions|Defs]] [[28 Equations|Eqns]] [[27 Exam Paper|◀ 27]] [[29 Exam Paper|29 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/28 Building a CPU/28 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH28 · Chapter paper
> **Chapter 28: Building a CPU**
> Time allowed: **1 hour** · Total: **58 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[28 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/28 Building a CPU/28 Exam Paper.md", "code": "CH28", "mins": 60, "qs": [[1, 12], [2, 11], [3, 10], [4, 10], [5, 10], [6, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH28", "paper": "01 Chapters/28 Building a CPU/28 Exam Paper.md", "marks": 58, "mins": 60, "chapter": 28})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH28", "where": "paper", "marks": 58, "ms": "01 Chapters/28 Building a CPU/28 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/28 Building a CPU/28 Exam Paper.md", "ms": "01 Chapters/28 Building a CPU/28 Mark Scheme.md", "code": "CH28", "marks": 58})
```

<span class="xq">1</span> This question is about **instruction formats**.

<span class="xp">(a)</span> The RISC-V I format is immediate (12 bits), rs1 (5), funct3 (3), rd (5), opcode (7), from bit 31 down to bit 0. What is the source register number rs1 in the I format instruction 0xA11B6713? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> In a single-cycle processor the instruction memory takes 260 ps, a register file read or write 50 ps, the ALU 150 ps and the data memory 340 ps. Other delays are ignored. The clock period is set by `lw`. How many picoseconds of each cycle are wasted when `sw` runs? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A program executes 40% ALU instructions (1 cycle each), 15% loads and stores (3 cycles each) and 45% branches (2 cycles each). It executes 8 x 10^9 instructions on a 4 GHz processor. How many seconds does it take? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> The RISC-V I format is immediate (12 bits), rs1 (5), funct3 (3), rd (5), opcode (7), from bit 31 down to bit 0. What is the source register number rs1 in the I format instruction 0x880D0E93? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **instruction execution**.

<span class="xp">(a)</span> 
```text
addi x5, x0, 5
addi x6, x0, 7
sw x6, 32(x0)
lw x6, 32(x0)
sw x5, 4(x0)
lw x6, 4(x0)
addi x7, x6, 4
```
All registers start at 0. What value (in decimal) does x7 hold after this RISC-V program? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A single-cycle RISC-V processor executes `bne x5, x6, offset` at address 0x1E4, where the offset is -36 bytes. Register x5 holds 8 and x6 holds 7. What is the next value of the PC, in hex? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The RISC-V I format is immediate (12 bits), rs1 (5), funct3 (3), rd (5), opcode (7), from bit 31 down to bit 0. What is the immediate as a signed decimal number in the I format instruction 0x2A1CC713? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> In a single-cycle processor the instruction memory takes 220 ps, a register file read or write 90 ps, the ALU 180 ps and the data memory 270 ps. Other delays are ignored. What is the shortest clock period in picoseconds if the processor must support `add`, `lw`, `sw` and `beq`? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **datapath timing**.

<span class="xp">(a)</span> In a single-cycle processor the instruction memory takes 200 ps, a register file read or write 60 ps, the ALU 200 ps and the data memory 230 ps. Other delays are ignored. The clock period is set by `lw`. How many picoseconds of each cycle are wasted when `beq` runs? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 95% of a program's running time is made 5 times faster. The rest does not change. What is the overall speedup, to 3 significant figures? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The RISC-V R format is funct7 (7 bits), rs2 (5), rs1 (5), funct3 (3), rd (5), opcode (7), from bit 31 down to bit 0. For `xor`, funct7 = 0000000, funct3 = 100 and opcode = 0110011. Encode `xor x13, x16, x6` as 8 hex digits. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **instruction formats**.

<span class="xp">(a)</span> The RISC-V R format is funct7 (7 bits), rs2 (5), rs1 (5), funct3 (3), rd (5), opcode (7), from bit 31 down to bit 0. For `sub`, funct7 = 0100000, funct3 = 000 and opcode = 0110011. Encode `sub x20, x7, x30` as 8 hex digits. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> 
```text
addi x5, x0, 3
addi x6, x0, 7
sub x7, x5, x7
sw x5, 12(x0)
lw x7, 12(x0)
sub x6, x6, x6
```
All registers start at 0. What value (in decimal) does x6 hold after this RISC-V program? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The RISC-V I format is immediate (12 bits), rs1 (5), funct3 (3), rd (5), opcode (7), from bit 31 down to bit 0. What is the immediate as a signed decimal number in the I format instruction 0x58D0F893? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **branches**.

<span class="xp">(a)</span> A single-cycle RISC-V processor executes `beq x5, x6, offset` at address 0x374, where the offset is -128 bytes. Register x5 holds 7 and x6 holds 4. What is the next value of the PC, in hex? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The RISC-V I format is immediate (12 bits), rs1 (5), funct3 (3), rd (5), opcode (7), from bit 31 down to bit 0. What is the destination register number rd in the I format instruction 0xE763E613? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A program executes 50% ALU instructions (1 cycle each), 15% loads and stores (3 cycles each) and 35% branches (2 cycles each). What is its average CPI? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> In a single-cycle processor the instruction memory takes 160 ps, a register file read or write 120 ps, the ALU 210 ps and the data memory 180 ps. Other delays are ignored. What is the shortest clock period in picoseconds if the processor must support `add`, `lw`, `sw` and `beq`? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A designer wants to add a powerful new instruction that loads a value from memory and adds it to a register. Discuss the effect on a single-cycle processor's performance and design. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
