---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 28
page: "flashcards"
tags: ["oc/ch28", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 28"]]})
```

> [!tabs]
> [[28 Source Notes|Source]] [[28 Simple Notes|Simple]] [[28 Derivations|Proofs]] **Flashcards** [[28 Practice Questions|Questions]] [[28 Exam Paper|Paper]] [[28 Definitions|Defs]] [[28 Equations|Eqns]] [[27 Flashcards|◀ 27]] [[29 Flashcards|29 ▶]]

# 28 · Flashcards

> [!lede]
> 82 flashcards for chapter 28. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch28/definitions
Define: Instruction set architecture::The definition of the registers, instructions, formats and effects that software can rely on.
Define: Microarchitecture::The particular circuit design that implements an instruction set.
Define: Load-store architecture::An instruction set in which only load and store instructions use memory.
Define: Opcode::The field of an instruction that gives its general type.
Define: Immediate::A constant stored inside an instruction.
Define: Sign extension::Widening a two's complement number by copying its top bit into the new higher bits.
Define: Datapath::The registers, ALU, memories, multiplexers and wires through which data flows.
Define: Control unit::The logic that turns the bits of an instruction into signals that steer the datapath.
Define: Register file::A small, fast memory that holds the processor's registers and has separate read and write ports.
Define: Program counter::The register that holds the address of the current instruction.
Define: Single-cycle processor::A design in which every instruction finishes in exactly one long clock cycle.
Define: CPI::The average number of clock cycles per executed instruction.
Define: Speedup::The old execution time divided by the new execution time.

## Name the term
#flashcards/oc/ch28/terms
Which term means: The definition of the registers, instructions, formats and effects that software can rely on.::Instruction set architecture
Which term means: The particular circuit design that implements an instruction set.::Microarchitecture
Which term means: An instruction set in which only load and store instructions use memory.::Load-store architecture
Which term means: The field of an instruction that gives its general type.::Opcode
Which term means: A constant stored inside an instruction.::Immediate
Which term means: Widening a two's complement number by copying its top bit into the new higher bits.::Sign extension
Which term means: The registers, ALU, memories, multiplexers and wires through which data flows.::Datapath
Which term means: The logic that turns the bits of an instruction into signals that steer the datapath.::Control unit
Which term means: A small, fast memory that holds the processor's registers and has separate read and write ports.::Register file
Which term means: The register that holds the address of the current instruction.::Program counter
Which term means: A design in which every instruction finishes in exactly one long clock cycle.::Single-cycle processor
Which term means: The average number of clock cycles per executed instruction.::CPI
Which term means: The old execution time divided by the new execution time.::Speedup

## Equations
#flashcards/oc/ch28/equations
State the formula for: Performance equation::$T = IC \times CPI \times T_{clk} = \frac{IC\times CPI}{f}$
In $T = IC \times CPI \times T_{clk} = \frac{IC\times CPI}{f}$, what does each symbol mean?::$T$ = execution time in seconds, $IC$ = instructions executed, $CPI$ = average cycles per instruction, $T_{clk}$ = clock period in seconds, $f$ = clock frequency in hertz
When do you use: Performance equation?::Use when comparing processors or compilers on the same program.
State the formula for: Average CPI::$CPI = \sum_i p_i \times CPI_i$
In $CPI = \sum_i p_i \times CPI_i$, what does each symbol mean?::$p_i$ = fraction of executed instructions of type $i$, $CPI_i$ = cycles for type $i$
When do you use: Average CPI?::Use when different kinds of instruction take different numbers of cycles.
State the formula for: Amdahl's law::$S = \frac{1}{(1-p) + p/s}$
In $S = \frac{1}{(1-p) + p/s}$, what does each symbol mean?::$S$ = overall speedup, $p$ = fraction of the old time that is improved, $s$ = speedup of that part
When do you use: Amdahl's law?::Use when only part of the execution time is made faster.
State the formula for: Branch target::$PC_{next} = \begin{cases} PC + imm & \text{if the branch is taken}\\ PC + 4 & \text{otherwise}\end{cases}$
In $PC_{next} = \begin{cases} PC + imm & \text{if the branch is taken}\\ PC + 4 & \text{otherwise}\end{cases}$, what does each symbol mean?::$PC$ = address of the branch instruction, $imm$ = sign-extended byte offset
When do you use: Branch target?::Use for RISC-V conditional branches with 4-byte instructions.

## Key facts
#flashcards/oc/ch28/facts
What is special about RISC-V register x0?::It always reads as 0, and writes to it have no effect.
How many bits does a register field need for 32 registers?::5.
What range does a 12-bit signed immediate cover?::From -2048 to 2047.
What does `lw x5, 8(x6)` do?::It loads into x5 the word at memory address x6 + 8.
What does ALUSrc choose between?::A register value and the immediate, for the second ALU input.
Which of add, lw, sw and beq write a register?::add and lw.
Which instruction sets the clock period of a simple single-cycle processor?::The load word, because it uses every main unit.
How does the datapath decide whether beq is taken?::The ALU subtracts the registers and the branch is taken if the Zero output is 1.
What are the three factors of execution time?::Instruction count, cycles per instruction and clock period.
What is a don't care control signal?::One whose value does not matter for that instruction, such as MemToReg for a store.
What is microcode?::A stored table of control signals that steps a processor through each instruction.

## Explain why
#flashcards/oc/ch28/why
Why does a single-cycle datapath need separate instruction and data memories?::A load or store must fetch its instruction and use data memory in the same clock cycle, and one memory port cannot serve two addresses at once.
Why are register numbers in the same bit positions in all RISC-V formats?::The register file can start reading before the opcode has been decoded, and fewer multiplexers are needed.
Why is clock frequency alone a poor measure of performance?::Execution time also depends on the instruction count and the CPI, which can be worse on the processor with the faster clock.
Why is a single-cycle processor inefficient?::The clock must suit the slowest instruction, so quicker ones waste time, and each unit is idle for most of the cycle.
Why must a branch offset be sign-extended?::Offsets can be negative, for backward jumps in loops. Copying the sign bit keeps the value the same in 32 bits.

## True or false
#flashcards/oc/ch28/truefalse
True or false: Two processors with the same instruction set must have the same microarchitecture.::False. The instruction set says what happens, and each design can achieve it in its own way.
True or false: In RISC-V, `addi x0, x0, 5` changes no register.::True. Writes to x0 are ignored.
True or false: In a single-cycle processor the CPI is always 1.::True. Each instruction takes exactly one clock cycle, though that cycle is long.
True or false: Halving the clock period always halves the execution time.::False. Only if the instruction count and CPI stay the same. A faster clock often raises the CPI.
True or false: The control unit of a single-cycle processor can be purely combinational.::True. All signals depend only on the current instruction, so no memory of earlier steps is needed.
True or false: A branch instruction writes its result to the register file.::False. It changes only the PC, so RegWrite is 0.
True or false: Making half of the execution time infinitely fast doubles the overall speed.::True. The remaining half still takes the same time, so the speedup is 1 / 0.5 = 2.

## Quick questions
#flashcards/oc/ch28/mcq
What does `sw x9, 12(x4)` do?::Stores x9 in memory at address x4 + 12 (For a store, the first register is the source of the data and the second is the base address.)
Which control signals are 1 for a store word instruction?::ALUSrc and MemWrite (The address needs the immediate, so ALUSrc is 1, and memory is written. No register is written.)
A program runs 4 billion instructions with a CPI of 1.5 at 2 GHz. How long does it take?::3 s (4 x 1.5 / 2 = 3 seconds.)
What is the 12-bit immediate 0xFFC as a signed number?::-4 (0xFFC is 4092, and 4092 - 4096 = -4.)
Which instruction does not use the data memory?::add x1, x2, x3 (In a load-store architecture only loads and stores use data memory.)
A beq at address 0x40 has offset -16 and is taken. What is the next PC?::0x30 (The offset is added to the address of the branch itself: 0x40 - 0x10 = 0x30.)
Machine A has CPI 2 at 4 GHz. Machine B has CPI 1 at 2.5 GHz. Both run the same program with the same instruction set. Which is faster?::B, by a factor of 1.25 (A completes 4 / 2 = 2 billion instructions per second, and B completes 2.5 billion.)
In which part of the datapath is the address of a load calculated?::The ALU (The ALU adds the base register and the immediate.)

## Cause and effect
#flashcards/oc/ch28/cause
What does this lead to: ALUSrc is set to 1?::The immediate is used as the second ALU input
What does this lead to: Branch is 1 and the ALU gives Zero?::The PC is loaded with the branch target
What does this lead to: RegWrite is wrongly 1 during a store?::A register is overwritten with a wrong value
What does this lead to: The slowest instruction in a single-cycle design gets slower?::Every instruction gets slower, because they share one clock period
What does this lead to: A deeper pipeline is used?::The clock period falls but the CPI tends to rise
What does this lead to: A negative immediate is not sign-extended?::It is treated as a large positive number and the address is wrong

## Common mistakes
#flashcards/oc/ch28/mistakes
What is wrong with: "In `sw x5, 0(x6)` the result goes into register x5."::The value of x5 goes to memory at address x6. No register is written.
What is wrong with: "A 3 GHz processor is always faster than a 2 GHz one."::The execution time also depends on instruction count and CPI.
What is wrong with: "The instruction count is the number of lines in the program."::It is the number of instructions executed, so the body of a loop is counted once for every pass.
What is wrong with: "In a single-cycle processor a branch finishes sooner than a load."::All instructions take one full clock cycle, whose length is set by the slowest.
What is wrong with: "The average CPI is the plain mean of the CPI of each type."::It must be weighted by the fraction of executed instructions of each type.

## Sequences
#flashcards/oc/ch28/order
Put in order: Stages of a load instruction::Fetch the instruction from instruction memory → Read the base register and sign-extend the immediate → Add them in the ALU to get the address → Read the data memory at that address → Write the data to the destination register
Put in order: Finding execution time from an instruction mix::Find what fraction of the executed instructions is of each type → Multiply each fraction by the cycles for that type → Add the products to get the average CPI → Multiply by the instruction count to get the total cycles → Divide by the clock frequency to get the time

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
