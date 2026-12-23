---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 10
page: "source"
tags: ["oc/ch10", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 10"]]})
```

> [!tabs]
> **Source** [[10 Simple Notes|Simple]] [[10 Derivations|Proofs]] [[10 Flashcards|Flashcards]] [[10 Practice Questions|Questions]] [[10 Exam Paper|Paper]] [[10 Definitions|Defs]] [[10 Equations|Eqns]] [[09 Source Notes|◀ 9]] [[11 Source Notes|11 ▶]]

# 10 · The CPU and assembly language

> [!lede]
> The full notes for chapter 10, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 10 · Source Notes
> Written for this site from the AQA and OCR A-level Computer Science specifications; read alongside *Dive Into Systems* (Matthews, Newhall, Webb) and Isaac Computer Science, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 10, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 10})
```

## Contents
[[#10.1 Inside the processor|10.1]] · [[#10.2 The fetch-decode-execute cycle|10.2]] · [[#10.3 Instructions and addressing modes|10.3]] · [[#10.4 A small assembly language|10.4]] · [[#10.5 AQA's register-based assembly language|10.5]] · [[#10.6 Performance and pipelining|10.6]] · [[#10.7 Architectures|10.7]]

## 10.1 Inside the processor

> [!sec]- Read 10.1
> The processor has three main parts. The **arithmetic logic unit** (ALU) carries out calculations, comparisons and logical operations. The **control unit** decodes instructions and sends signals that coordinate the other parts. **Registers** are tiny, very fast storage locations inside the processor.
>
> | Register | Holds |
> |---|---|
> | Program counter (PC) | the address of the next instruction |
> | Memory address register (MAR) | the address about to be read from or written to |
> | Memory data register (MDR), called the memory buffer register (MBR) by AQA | the data or instruction just read, or about to be written |
> | Current instruction register (CIR) | the instruction being decoded and executed |
> | Accumulator (ACC), OCR | the result of the latest calculation |
> | Status register, AQA | flags such as zero, negative, carry and overflow |
>
> AQA's model has several general-purpose registers in place of one accumulator.
>
> A **bus** is a set of parallel wires that connects two or more parts of the computer. The **address bus** carries memory addresses from the processor, so it is one-way. The **data bus** carries data and instructions in both directions. The **control bus** carries signals such as read, write, clock and interrupt request.
>
> > [!example] What bus widths allow
> > With 16 address lines there are $2^{16} = 65\,536$ different addresses.
> > Each extra address line doubles the number of addresses.
> > With 32 data lines, 4 bytes can be moved in one transfer, so moving 64 bytes takes 16 transfers.
>
> The clock sends regular pulses that keep everything in step. A 3 GHz clock gives $3 \times 10^9$ pulses every second.


## 10.2 The fetch-decode-execute cycle

> [!sec]- Read 10.2
> The **fetch-decode-execute cycle** is the sequence of steps that a processor repeats for every instruction in a program.
>
> **Fetch**
> 1. The contents of the PC are copied to the MAR.
> 2. The address goes along the address bus and a read signal goes along the control bus.
> 3. The instruction at that address travels along the data bus into the MDR.
> 4. The PC is increased by 1, so it points to the next instruction.
> 5. The contents of the MDR are copied to the CIR.
>
> **Decode**: the control unit splits the instruction into its opcode and operand and works out what has to be done.
>
> **Execute**: the instruction is carried out. A load copies the operand address to the MAR and brings the data into the MDR and then the accumulator. A calculation uses the ALU. A jump puts a new address in the PC.
>
> The PC is updated during the fetch stage, before the instruction is executed. That is why a branch works: it simply overwrites the PC with another address, and the next fetch starts from there.
>
> > [!example] Register contents during one fetch
> > The PC holds 20 and memory location 20 holds the instruction `LDA 35`.
> > After the first step the MAR holds 20.
> > After the memory read, the MDR holds `LDA 35`.
> > The PC becomes 21 and the CIR holds `LDA 35`.
> > During execution the MAR holds 35, and the MDR and then the ACC receive the data stored at 35.
>
> At the end of each cycle the processor checks for an **interrupt**, which is a signal that something needs attention. If one is found, the register contents are saved on a stack and an interrupt service routine is run (chapter 11).


## 10.3 Instructions and addressing modes

> [!sec]- Read 10.3
> A machine code instruction is a bit pattern in two parts. The **opcode** says which operation to carry out, and the **operand** gives the data or the address to use. A 16-bit instruction with a 6-bit opcode can have up to $2^6 = 64$ operations and has 10 bits left for the operand. The complete list of operations for a processor is its **instruction set**, and machine code for one kind of processor does not run on another.
>
> An **addressing mode** is the way in which the operand is interpreted.
>
> | Mode | The operand is | With operand 40, the value used is |
> |---|---|---|
> | Immediate | the value itself | 40 |
> | Direct | the address of the value | the contents of location 40 |
> | Indirect | the address of a location that holds the address | the contents of the location whose address is stored in 40 |
> | Indexed | added to the index register to give the address | the contents of location 40 + index |
>
> AQA needs only immediate and direct; OCR needs all four.
>
> > [!example] One operand, four answers
> > Location 40 holds 52, location 52 holds 9, location 43 holds 17, and the index register holds 3.
> > Immediate: 40.
> > Direct: 52.
> > Indirect: go to 40, find 52, go to 52, and use 9.
> > Indexed: $40 + 3 = 43$, so use 17.
>
> Immediate addressing suits constants. Direct is simple, but it can reach only as many locations as the operand has room for. Indirect addressing can reach more memory, because a whole word can hold the address. Indexed addressing is ideal for arrays: the operand is the start of the array and the index register counts through it.


## 10.4 A small assembly language

> [!sec]- Read 10.4
> **Assembly language** uses a short mnemonic for each machine code instruction, so one line of it normally becomes one machine instruction. OCR questions use the **Little Man Computer** (LMC) instructions:
>
> | Mnemonic | Meaning |
> |---|---|
> | INP / OUT | input to the accumulator / output from it |
> | LDA x | load the contents of x into the accumulator |
> | STA x | store the accumulator in x |
> | ADD x / SUB x | add or subtract the contents of x |
> | BRA label | branch always |
> | BRZ label | branch if the accumulator is zero |
> | BRP label | branch if the accumulator is zero or positive |
> | HLT | stop |
> | x DAT n | reserve a location called x, holding n |
>
> This program inputs two numbers and outputs the larger:
>
> ```text
>         INP
>         STA first
>         INP
>         STA second
>         SUB first
>         BRP big
>         LDA first
>         OUT
>         HLT
> big     LDA second
>         OUT
>         HLT
> first   DAT
> second  DAT
> ```
>
> The subtraction gives second − first. If that is zero or positive, second is at least as large, so the program branches to `big`.
>
> A loop needs a label at the top and a branch back to it. This one counts down from 3 and outputs 3, 2, 1:
>
> ```text
> loop    LDA count
>         BRZ end
>         OUT
>         SUB one
>         STA count
>         BRA loop
> end     HLT
> count   DAT 3
> one     DAT 1
> ```
>
> There is no multiply instruction, so multiplication is done by repeated addition.


## 10.5 AQA's register-based assembly language

> [!sec]- Read 10.5
> AQA papers print an instruction table with every question, so you do not need to memorise it, but you must be able to use it. Instructions name registers: `ADD R2, R0, R1` puts R0 + R1 in R2. A value written `#5` is immediate. `LDR R1, 100` copies the contents of memory location 100 into R1, and `STR R1, 101` stores R1 in location 101.
>
> Selection takes two steps. `CMP R0, #10` compares and sets the flags in the **status register**. Then a **conditional branch**, `BEQ`, `BNE`, `BGT` or `BLT`, jumps only if the flags match. `B` always jumps. This program multiplies R0 by R1 (at least 1), with the answer in R2:
>
> ```text
>         MOV R2, #0
> loop:   ADD R2, R2, R0
>         SUB R1, R1, #1
>         CMP R1, #0
>         BNE loop
>         HALT
> ```
>
> There are also bitwise instructions: `AND`, `ORR`, `EOR` (XOR), `MVN` (NOT), `LSL` and `LSR` (logical shifts).
>
> A processor is simple enough to imitate in a few lines. This Python program runs LMC-style code:
>
> ```python
> def run(prog, data):
>     pc, acc, out = 0, 0, []
>     while True:
>         op, arg = prog[pc]          # fetch and decode
>         pc += 1
>         if op == "LDA": acc = data[arg]
>         elif op == "STA": data[arg] = acc
>         elif op == "ADD": acc += data[arg]
>         elif op == "SUB": acc -= data[arg]
>         elif op == "OUT": out.append(acc)
>         elif op == "BRA": pc = arg
>         elif op == "BRZ" and acc == 0: pc = arg
>         elif op == "BRP" and acc >= 0: pc = arg
>         elif op == "HLT": return out
>
> prog = [("LDA", "n"), ("BRZ", 6), ("OUT", 0), ("SUB", "one"),
>         ("STA", "n"), ("BRA", 0), ("HLT", 0)]
> print(run(prog, {"n": 3, "one": 1}))    # [3, 2, 1]
> ```
>
> Assembly is used where speed, size or direct control of hardware matters, such as in device drivers and embedded systems.


## 10.6 Performance and pipelining

> [!sec]- Read 10.6
> Several factors affect how fast a processor gets through a program:
> - **Clock speed**: more cycles each second, so more instructions, but also more heat.
> - **Number of cores**: each core can run its own instructions, but only programs that can be split into parallel parts gain much.
> - **Cache**: a small amount of very fast memory close to the processor that holds recently used data and instructions, so fewer slow trips to main memory are needed.
> - **Word length** and bus width (named by AQA): more bits handled or moved at a time.
>
> **Pipelining** (named by OCR) overlaps the stages of different instructions, so while one instruction is being executed the next is being decoded and the one after that is being fetched.
>
> | Cycle | Fetch | Decode | Execute |
> |---|---|---|---|
> | 1 | I1 | | |
> | 2 | I2 | I1 | |
> | 3 | I3 | I2 | I1 |
> | 4 | I4 | I3 | I2 |
>
> > [!example] Cycles saved by a pipeline
> > 10 instructions pass through 3 stages of one cycle each.
> > Without a pipeline: $10 \times 3 = 30$ cycles.
> > With one: the first instruction takes 3 cycles and each of the other 9 finishes one cycle later, giving $3 + 9 = 12$ cycles.
>
> One instruction still takes 3 cycles; it is the rate of finishing that improves. The gain is lost at a branch. If the branch is taken, the instructions already fetched are the wrong ones and must be thrown away, which is called **flushing the pipeline**.
>
> ```python
> def cycles(n, stages, pipelined):
>     return stages + n - 1 if pipelined else stages * n
>
> print(cycles(10, 3, False), cycles(10, 3, True))      # 30 12
> print(cycles(1000, 5, False) / cycles(1000, 5, True))  # 4.9800796812749
> ```


## 10.7 Architectures

> [!sec]- Read 10.7
> The **stored program concept** says that machine code instructions are held in main memory and fetched and executed one after another by the processor. It lets one machine do any job, just by loading a different program.
>
> In the **von Neumann architecture**, instructions and data share the same memory and the same buses. In the **Harvard architecture**, instructions and data have separate memories and separate buses.
>
> | | von Neumann | Harvard |
> |---|---|---|
> | Memory | shared by instructions and data | separate |
> | Fetching an instruction and data together | not possible, as they share a bus | possible |
> | Cost and design | simpler and cheaper | more complex |
> | Flexibility | memory can be divided as needed | unused program memory cannot hold data |
> | Used in | general-purpose computers | embedded systems, digital signal processing |
>
> The shared bus is a limit on speed, known as the von Neumann bottleneck. Modern processors mix the two: main memory is shared, but the cache closest to the core is split into separate instruction and data parts.
>
> OCR also compares two styles of instruction set. **CISC** (complex instruction set computer) has many instructions, some of which take several clock cycles, so programs are shorter. **RISC** (reduced instruction set computer) has a small set of simple instructions that mostly take one cycle each, which makes pipelining easier and saves power, though the compiler has to produce more instructions.
>
> A **graphics processing unit** (GPU) has a very large number of simple cores that carry out the same operation on many pieces of data at once. It was designed for images, but it is also used for scientific modelling, machine learning and breaking passwords.

## Key Terms

[[10 Definitions#Arithmetic logic unit|arithmetic logic unit]], [[10 Definitions#Control unit|control unit]], [[10 Definitions#Program counter|program counter]], [[10 Definitions#Memory address register|memory address register]], [[10 Definitions#Memory data register|memory data register]], [[10 Definitions#Current instruction register|current instruction register]], [[10 Definitions#Bus|bus]], [[10 Definitions#Opcode|opcode]], [[10 Definitions#Operand|operand]], [[10 Definitions#Addressing mode|addressing mode]], [[10 Definitions#Pipelining|pipelining]], [[10 Definitions#Von Neumann architecture|von neumann architecture]], [[10 Definitions#Harvard architecture|harvard architecture]], [[10 Definitions#Cache|cache]]

## Summary

A processor repeats one simple cycle, fetching an instruction, decoding it and executing it, billions of times a second.

---
Worked problems are in [[10 Practice Questions]] and the chapter paper is [[10 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 10})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 10, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
