---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 28
page: "questions"
tags: ["oc/ch28", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 28"]]})
```

> [!tabs]
> [[28 Source Notes|Source]] [[28 Simple Notes|Simple]] [[28 Derivations|Proofs]] [[28 Flashcards|Flashcards]] **Questions** [[28 Exam Paper|Paper]] [[28 Definitions|Defs]] [[28 Equations|Eqns]] [[27 Practice Questions|◀ 27]] [[29 Practice Questions|29 ▶]]

# 28 · Practice Questions

> [!lede]
> 30 questions for chapter 28

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 28})
```

> [!list]- Show all 30 questions as one long list (for searching or printing)
> ### Question 28-1
> Describe what happens in the datapath during `lw x5, 8(x6)`. [5]
>
> > [!mine]- Mark scheme
> > - The instruction is fetched from the address in the PC ✓
> > - Register x6 is read and the immediate 8 is sign-extended ✓
> > - The ALU adds them to give the address ✓
> > - The data memory reads the word at that address ✓
> > - The word is written to x5 and the PC becomes PC + 4 ✓
>
>
> ### Question 28-2
> Explain the purpose of the ALUSrc and MemToReg multiplexers. [2]
>
> > [!mine]- Mark scheme
> > - The ALUSrc multiplexer chooses whether the second ALU input is a register or the immediate ✓
> > - The MemToReg multiplexer chooses whether the ALU result or memory data is written to the register file ✓
>
>
> ### Question 28-3
> State the three factors in the performance equation and give one way of improving each. [3]
>
> > [!mine]- Mark scheme
> > - Instruction count, for example by using a better compiler ✓
> > - CPI, for example by using pipelining, caches or better branch handling ✓
> > - Clock period, for example by shortening the critical path or using faster transistors ✓
>
>
> ### Question 28-4
> Compare a single-cycle design with a multicycle design. [4]
>
> > [!mine]- Mark scheme
> > - A single-cycle design finishes each instruction in one long cycle ✓
> > - Its clock period is fixed by the slowest instruction ✓
> > - A multicycle design uses several short cycles and quick instructions use fewer of them ✓
> > - It can reuse units such as the ALU and memory, but its control is a more complex state machine ✓
>
>
> ### Question 28-5
> Why does a single-cycle datapath need separate instruction and data memories? [2]
>
> > [!mine]- Model answer
> > A load or store must fetch its instruction and use data memory in the same clock cycle, and one memory port cannot serve two addresses at once.
>
>
> ### Question 28-6
> Why are register numbers in the same bit positions in all RISC-V formats? [2]
>
> > [!mine]- Model answer
> > The register file can start reading before the opcode has been decoded, and fewer multiplexers are needed.
>
>
> ### Question 28-7
> Why is clock frequency alone a poor measure of performance? [2]
>
> > [!mine]- Model answer
> > Execution time also depends on the instruction count and the CPI, which can be worse on the processor with the faster clock.
>
>
> ### Question 28-8
> Why is a single-cycle processor inefficient? [2]
>
> > [!mine]- Model answer
> > The clock must suit the slowest instruction, so quicker ones waste time, and each unit is idle for most of the cycle.
>
>
> ### Question 28-9
> Why must a branch offset be sign-extended? [2]
>
> > [!mine]- Model answer
> > Offsets can be negative, for backward jumps in loops. Copying the sign bit keeps the value the same in 32 bits.
>
>
> ### Question 28-10
> True or false? Two processors with the same instruction set must have the same microarchitecture. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The instruction set says what happens, and each design can achieve it in its own way.
>
>
> ### Question 28-11
> True or false? In RISC-V, `addi x0, x0, 5` changes no register. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Writes to x0 are ignored.
>
>
> ### Question 28-12
> True or false? In a single-cycle processor the CPI is always 1. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Each instruction takes exactly one clock cycle, though that cycle is long.
>
>
> ### Question 28-13
> True or false? Halving the clock period always halves the execution time. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Only if the instruction count and CPI stay the same. A faster clock often raises the CPI.
>
>
> ### Question 28-14
> True or false? The control unit of a single-cycle processor can be purely combinational. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** All signals depend only on the current instruction, so no memory of earlier steps is needed.
>
>
> ### Question 28-15
> True or false? A branch instruction writes its result to the register file. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It changes only the PC, so RegWrite is 0.
>
>
> ### Question 28-16
> True or false? Making half of the execution time infinitely fast doubles the overall speed. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The remaining half still takes the same time, so the speedup is 1 / 0.5 = 2.
>
>
> ### Question 28-17
> The RISC-V R format is funct7 (7 bits), rs2 (5), rs1 (5), funct3 (3), rd (5), opcode (7), from bit 31 down to bit 0. For `and`, funct7 = 0000000, funct3 = 111 and opcode = 0110011. Encode `and x18, x12, x28` as 8 hex digits. [4]
>
> > [!mine]- Worked answer
> > rs2 = 28 = 11100, rs1 = 12 = 01100, rd = 18 = 10010.
> > Together: 0000000 11100 01100 111 10010 0110011.
> > In groups of four: 0000 0001 1100 0110 0111 1001 0011 0011.
> > In hex this is 01C67933.
> > **Answer: $\texttt{01C67933}$**
>
>
> ### Question 28-18
> The RISC-V I format is immediate (12 bits), rs1 (5), funct3 (3), rd (5), opcode (7), from bit 31 down to bit 0. What is the immediate as a signed decimal number in the I format instruction 0x86670693? [3]
>
> > [!mine]- Worked answer
> > In binary: 100001100110 01110 000 01101 0010011.
> > The immediate field is 100001100110, which is 2150 as an unsigned number.
> > Its top bit is 1, so subtract 4096: 2150 - 4096 = -1946.
> > **Answer: $-1{,}946$**
>
>
> ### Question 28-19
> A single-cycle RISC-V processor executes `bne x5, x6, offset` at address 0x7F0, where the offset is 52 bytes. Register x5 holds 8 and x6 holds 7. What is the next value of the PC, in hex? [3]
>
> > [!mine]- Worked answer
> > `bne` branches when the registers are not equal, so the branch is taken.
> > The next PC is PC + offset = 2032 + (52) = 2084 in decimal.
> > In hex this is 824.
> > **Answer: $\texttt{824}$**
>
>
> ### Question 28-20
> A program executes 45% ALU instructions (1 cycle each), 40% loads and stores (3 cycles each) and 15% branches (3 cycles each). It executes 5 x 10^9 instructions on a 2.5 GHz processor. How many seconds does it take? [3]
>
> > [!mine]- Worked answer
> > CPI = 0.45 x 1 + 0.4 x 3 + 0.15 x 3 = 2.1.
> > Cycles = 5 x 10^9 x 2.1 = 10.5 x 10^9.
> > Time = 10.5 / 2.5 = 4.2 s.
> > **Answer: $4.2\text{ s}$**
>
>
> ### Question 28-21
> 45% of a program's running time is made 5 times faster. The rest does not change. What is the overall speedup, to 3 significant figures? [3]
>
> > [!mine]- Worked answer
> > The part that does not change takes 0.55 of the old time.
> > The improved part now takes 0.45 / 5 = 0.09.
> > Speedup = 1 / (0.55 + 0.09) = 1.562.
> > **Answer: $1.562$**
>
>
> ### Question 28-22
> In a single-cycle processor the instruction memory takes 250 ps, a register file read or write 110 ps, the ALU 150 ps and the data memory 230 ps. Other delays are ignored. What is the shortest clock period in picoseconds if the processor must support `add`, `lw`, `sw` and `beq`? [2]
>
> > [!mine]- Worked answer
> > The slowest instruction is `lw`, which uses every unit and writes a register.
> > 250 + 110 + 150 + 230 + 110 = 850 ps.
> > **Answer: $850$**
>
>
> ### Question 28-23
>
> ```text
> addi x5, x0, 16
> addi x6, x0, 2
> sub x6, x5, x5
> addi x6, x6, -4
> addi x6, x5, -1
> add x5, x5, x6
> ```
> All registers start at 0. What value (in decimal) does x5 hold after this RISC-V program? [3]
>
> > [!mine]- Worked answer
> > x5 = 16 and x6 = 2.
> > After `sub x6, x5, x5`, x6 = 0.
> > After `addi x6, x6, -4`, x6 = -4.
> > After `addi x6, x5, -1`, x6 = 15.
> > After `add x5, x5, x6`, x5 = 31.
> > The final value of x5 is 31.
> > **Answer: $31$**
>
>
> ### Question 28-24
> The RISC-V R format is funct7 (7 bits), rs2 (5), rs1 (5), funct3 (3), rd (5), opcode (7), from bit 31 down to bit 0. For `add`, funct7 = 0000000, funct3 = 000 and opcode = 0110011. Encode `add x18, x3, x17` as 8 hex digits. [4]
>
> > [!mine]- Worked answer
> > rs2 = 17 = 10001, rs1 = 3 = 00011, rd = 18 = 10010.
> > Together: 0000000 10001 00011 000 10010 0110011.
> > In groups of four: 0000 0001 0001 0001 1000 1001 0011 0011.
> > In hex this is 01118933.
> > **Answer: $\texttt{01118933}$**
>
>
> ### Question 28-25
> The RISC-V I format is immediate (12 bits), rs1 (5), funct3 (3), rd (5), opcode (7), from bit 31 down to bit 0. What is the immediate as a signed decimal number in the I format instruction 0xCE77E713? [3]
>
> > [!mine]- Worked answer
> > In binary: 110011100111 01111 110 01110 0010011.
> > The immediate field is 110011100111, which is 3303 as an unsigned number.
> > Its top bit is 1, so subtract 4096: 3303 - 4096 = -793.
> > **Answer: $-793$**
>
>
> ### Question 28-26
> A single-cycle RISC-V processor executes `bne x5, x6, offset` at address 0x890, where the offset is 140 bytes. Register x5 holds 5 and x6 holds 3. What is the next value of the PC, in hex? [3]
>
> > [!mine]- Worked answer
> > `bne` branches when the registers are not equal, so the branch is taken.
> > The next PC is PC + offset = 2192 + (140) = 2332 in decimal.
> > In hex this is 91C.
> > **Answer: $\texttt{91C}$**
>
>
> ### Question 28-27
> A program executes 40% ALU instructions (1 cycle each), 40% loads and stores (5 cycles each) and 20% branches (3 cycles each). It executes 3 x 10^9 instructions on a 3 GHz processor. How many seconds does it take? [3]
>
> > [!mine]- Worked answer
> > CPI = 0.4 x 1 + 0.4 x 5 + 0.2 x 3 = 3.
> > Cycles = 3 x 10^9 x 3 = 9 x 10^9.
> > Time = 9 / 3 = 3 s.
> > **Answer: $3\text{ s}$**
>
>
> ### Question 28-28
> 50% of a program's running time is made 20 times faster. The rest does not change. What is the overall speedup, to 3 significant figures? [3]
>
> > [!mine]- Worked answer
> > The part that does not change takes 0.5 of the old time.
> > The improved part now takes 0.5 / 20 = 0.025.
> > Speedup = 1 / (0.5 + 0.025) = 1.905.
> > **Answer: $1.905$**
>
>
> ### Question 28-29
> In a single-cycle processor the instruction memory takes 220 ps, a register file read or write 90 ps, the ALU 190 ps and the data memory 190 ps. Other delays are ignored. The clock period is set by `lw`. How many picoseconds of each cycle are wasted when `sw` runs? [3]
>
> > [!mine]- Worked answer
> > `lw` needs 220 + 90 + 190 + 190 + 90 = 780 ps.
> > `sw` needs 220 + 90 + 190 + 190 = 690 ps.
> > The waste is 780 - 690 = 90 ps.
> > **Answer: $90$**
>
>
> ### Question 28-30
>
> ```text
> addi x5, x0, 3
> addi x6, x0, 15
> addi x5, x6, -5
> addi x7, x6, 6
> add x6, x6, x5
> addi x7, x6, -7
> ```
> All registers start at 0. What value (in decimal) does x7 hold after this RISC-V program? [3]
>
> > [!mine]- Worked answer
> > x5 = 3 and x6 = 15.
> > After `addi x5, x6, -5`, x5 = 10.
> > After `addi x7, x6, 6`, x7 = 21.
> > After `add x6, x6, x5`, x6 = 25.
> > After `addi x7, x6, -7`, x7 = 18.
> > The final value of x7 is 18.
> > **Answer: $18$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
