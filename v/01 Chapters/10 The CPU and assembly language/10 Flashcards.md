---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 10
page: "flashcards"
tags: ["oc/ch10", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 10"]]})
```

> [!tabs]
> [[10 Source Notes|Source]] [[10 Simple Notes|Simple]] [[10 Derivations|Proofs]] **Flashcards** [[10 Practice Questions|Questions]] [[10 Exam Paper|Paper]] [[10 Definitions|Defs]] [[10 Equations|Eqns]] [[09 Flashcards|◀ 9]] [[11 Flashcards|11 ▶]]

# 10 · Flashcards

> [!lede]
> 85 flashcards for chapter 10. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch10/definitions
Define: Arithmetic logic unit::The part of the processor that carries out arithmetic, comparisons and logical operations.
Define: Control unit::The part of the processor that decodes instructions and sends control signals to the other parts.
Define: Program counter::The register that holds the address of the next instruction to be fetched.
Define: Memory address register::The register that holds the address of the memory location being read from or written to.
Define: Memory data register::The register that holds data just read from memory or about to be written; AQA calls it the memory buffer register.
Define: Current instruction register::The register that holds the instruction being decoded and executed.
Define: Bus::A set of parallel wires that carries signals between parts of a computer.
Define: Opcode::The part of a machine code instruction that says which operation to carry out.
Define: Operand::The part of an instruction that gives the data, or the address of the data, to be used.
Define: Addressing mode::The way in which the operand of an instruction is interpreted to find the data.
Define: Pipelining::Overlapping the stages of several instructions so that one can be fetched while others are decoded and executed.
Define: Von Neumann architecture::A design in which instructions and data share one memory and one set of buses.
Define: Harvard architecture::A design in which instructions and data have separate memories and separate buses.
Define: Cache::A small amount of very fast memory near the processor that holds recently used instructions and data.

## Name the term
#flashcards/oc/ch10/terms
Which term means: The part of the processor that carries out arithmetic, comparisons and logical operations.::Arithmetic logic unit
Which term means: The part of the processor that decodes instructions and sends control signals to the other parts.::Control unit
Which term means: The register that holds the address of the next instruction to be fetched.::Program counter
Which term means: The register that holds the address of the memory location being read from or written to.::Memory address register
Which term means: The register that holds data just read from memory or about to be written; AQA calls it the memory buffer register.::Memory data register
Which term means: The register that holds the instruction being decoded and executed.::Current instruction register
Which term means: A set of parallel wires that carries signals between parts of a computer.::Bus
Which term means: The part of a machine code instruction that says which operation to carry out.::Opcode
Which term means: The part of an instruction that gives the data, or the address of the data, to be used.::Operand
Which term means: The way in which the operand of an instruction is interpreted to find the data.::Addressing mode
Which term means: Overlapping the stages of several instructions so that one can be fetched while others are decoded and executed.::Pipelining
Which term means: A design in which instructions and data share one memory and one set of buses.::Von Neumann architecture
Which term means: A design in which instructions and data have separate memories and separate buses.::Harvard architecture
Which term means: A small amount of very fast memory near the processor that holds recently used instructions and data.::Cache

## Equations
#flashcards/oc/ch10/equations
State the formula for: Addressable locations::$N = 2^{a}$
In $N = 2^{a}$, what does each symbol mean?::$N$ = number of different addresses, $a$ = number of address bus lines
When do you use: Addressable locations?::Use to find the largest memory. Multiply by the bytes in each location for the size in bytes.
State the formula for: Number of opcodes::$I = 2^{k}$
In $I = 2^{k}$, what does each symbol mean?::$I$ = greatest number of different operations, $k$ = bits in the opcode
When do you use: Number of opcodes?::Use for instruction format questions. The operand has the bits that are left.
State the formula for: Cycles without and with a pipeline::$T_{\text{plain}} = n s \qquad T_{\text{pipe}} = s + (n - 1)$
In $T_{\text{plain}} = n s \qquad T_{\text{pipe}} = s + (n - 1)$, what does each symbol mean?::$n$ = number of instructions, $s$ = number of stages of one cycle each
When do you use: Cycles without and with a pipeline?::Use when there are no branches or other stalls.
State the formula for: Time for a program::$t = \frac{n \times c}{f}$
In $t = \frac{n \times c}{f}$, what does each symbol mean?::$t$ = time in seconds, $n$ = number of instructions, $c$ = average cycles per instruction, $f$ = clock speed in Hz
When do you use: Time for a program?::Use to compare processors: a higher clock speed helps only if $n$ and $c$ do not grow.

## Key facts
#flashcards/oc/ch10/facts
What does the PC hold?::The address of the next instruction.
Which bus is one-way?::The address bus, from the processor to memory.
When is the PC increased?::During the fetch stage, before the instruction is executed.
What does AQA call the MDR?::The memory buffer register (MBR).
What does `BRP` do in the LMC?::Branches if the accumulator is zero or positive.
What is the difference between LDA and STA?::LDA copies from memory to the accumulator; STA copies from the accumulator to memory.
What does the # mean in `MOV R1, #5`?::Immediate addressing: use the value 5 itself.
In indirect addressing, what is at the address given by the operand?::Another address, which is where the data is.
Which addressing mode is best for stepping through an array?::Indexed addressing.
How many cycles do 6 instructions take in a 3-stage pipeline with no branches?::8, from $3 + 5$.
What does flushing the pipeline mean?::Throwing away instructions that were fetched wrongly after a branch.
Give one difference between RISC and CISC.::RISC has fewer, simpler instructions that mostly take one cycle; CISC has more, and some take several cycles.

## Explain why
#flashcards/oc/ch10/why
Why is the address bus one-way?::Only the processor chooses which location to use, so addresses always travel from the processor to memory.
Why does a branch reduce the benefit of pipelining?::The instructions already fetched after the branch may be the wrong ones, and have to be thrown away and replaced.
Why does adding cache improve performance?::Recently used data and instructions can be read from fast memory near the processor rather than from slower main memory.
Why does doubling the number of cores not always halve the running time?::Some parts of a program must run in sequence, and the cores need time to share work and data.
Why can indirect addressing reach more memory than direct addressing?::The operand is short, but the location it points to can hold a full-length address.

## True or false
#flashcards/oc/ch10/truefalse
True or false: The MDR can hold either an instruction or data.::True. Everything read from memory passes through it.
True or false: The accumulator holds the address of the next instruction.::False. That is the program counter. The accumulator holds the latest result.
True or false: One line of assembly language usually becomes one machine code instruction.::True. This is the main difference from a high-level language.
True or false: Pipelining makes each single instruction finish in fewer cycles.::False. Each still passes through all the stages; more instructions finish per second overall.
True or false: In immediate addressing the operand is the data itself.::True. No memory access is needed to get the value.
True or false: `BRP` branches when the accumulator is 0.::True. It branches when the accumulator is zero or positive.
True or false: A processor with a higher clock speed is always faster.::False. Cores, cache, and the work done per cycle also matter.

## Quick questions
#flashcards/oc/ch10/mcq
At the start of the fetch stage, the contents of the PC are copied to which register?::MAR (The MAR holds the address that will be read.)
A computer has a 20-line address bus. How many locations can it address?::1,048,576 ($2^{20} = 1\,048\,576$.)
Location 7 holds 12 and location 12 holds 30. What does `load 7` give with indirect addressing?::30 (Location 7 gives the address 12, and location 12 holds 30.)
What is in the accumulator after `LDA x`, `SUB y`, `ADD x`, if x holds 9 and y holds 4?::14 ($9 - 4 = 5$, then $5 + 9 = 14$.)
Which statement describes the Harvard architecture?::Instructions and data are held in separate memories (Separate memories and buses let both be fetched at the same time.)
How many clock cycles do 20 instructions need in a 4-stage pipeline, with no stalls?::23 ($4 + (20 - 1) = 23$.)
A 16-bit instruction has a 4-bit opcode and one operand. What is the largest direct address?::4095 (The operand has 12 bits, so addresses run from 0 to $2^{12} - 1$.)
Which is a feature of RISC processors?::Simple instructions that suit pipelining (Most RISC instructions take one cycle, so pipeline stages stay in step.)

## Cause and effect
#flashcards/oc/ch10/cause
What does this lead to: One more line is added to the address bus?::The number of addressable locations doubles.
What does this lead to: A branch is taken in a pipelined processor?::Instructions already fetched are thrown away.
What does this lead to: The data needed is already in the cache?::Main memory does not have to be read, so the processor waits less.
What does this lead to: An interrupt signal is detected?::The registers are saved and a service routine runs.
What does this lead to: The clock speed is raised a lot?::More instructions run each second, but more heat is produced.
What does this lead to: A branch instruction is executed?::The PC is given a new address.

## Common mistakes
#flashcards/oc/ch10/mistakes
What is wrong with: "The PC stores the instruction being executed."::That is the CIR. The PC stores the address of the next instruction.
What is wrong with: "The data bus carries addresses."::Addresses use the address bus. The data bus carries data and instructions.
What is wrong with: "`ADD 5` adds the number 5 in the LMC."::It adds the contents of location 5, because LMC uses direct addressing.
What is wrong with: "A pipeline with 3 stages makes every program 3 times faster."::That is only the limit. Branches and the time to fill the pipeline reduce it.
What is wrong with: "`STA x` loads x into the accumulator."::It stores the accumulator in x. LDA loads.

## Sequences
#flashcards/oc/ch10/order
Put in order: The fetch stage::The PC is copied to the MAR → The address is sent on the address bus with a read signal → The instruction arrives in the MDR along the data bus → The PC is increased to point to the next instruction → The MDR is copied to the CIR
Put in order: Handling an interrupt::The current instruction finishes → The processor finds that an interrupt is waiting → The contents of the registers are saved on a stack → The interrupt service routine runs → The saved register contents are restored → The original program continues

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
