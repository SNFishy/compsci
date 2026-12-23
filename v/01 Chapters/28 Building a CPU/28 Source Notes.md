---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 28
page: "source"
tags: ["oc/ch28", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 28"]]})
```

> [!tabs]
> **Source** [[28 Simple Notes|Simple]] [[28 Derivations|Proofs]] [[28 Flashcards|Flashcards]] [[28 Practice Questions|Questions]] [[28 Exam Paper|Paper]] [[28 Definitions|Defs]] [[28 Equations|Eqns]] [[27 Source Notes|◀ 27]] [[29 Source Notes|29 ▶]]

# 28 · Building a CPU

> [!lede]
> The full notes for chapter 28, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 28 · Source Notes
> Written for this site from read alongside *Basic Computer Architecture* (Sarangi) and *Dive Into Systems* (Matthews, Newhall, Webb), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 28, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 28})
```

## Contents
[[#28.1 The instruction set as a contract|28.1]] · [[#28.2 Instruction formats|28.2]] · [[#28.3 The parts of a single-cycle datapath|28.3]] · [[#28.4 Control signals|28.4]] · [[#28.5 The cost of a single cycle|28.5]] · [[#28.6 The performance equation|28.6]]

## 28.1 The instruction set as a contract

> [!sec]- Read 28.1
> An **instruction set architecture** (ISA) defines what a programmer can rely on: the registers, the instructions, their binary formats and their effects. The **microarchitecture** is one particular circuit that carries out those rules. Two processors with the same ISA run the same programs, even if one is ten times faster.
>
> This chapter uses a small part of **RISC-V**, an open instruction set. In the 32-bit version there are 32 registers of 32 bits, called x0 to x31. Register x0 always reads as 0, and writing to it has no effect. Every basic instruction is 32 bits long, so the next instruction is at PC + 4.
>
> | Instruction | Meaning |
> |---|---|
> | `add x5, x6, x7` | x5 = x6 + x7 |
> | `addi x5, x6, -3` | x5 = x6 - 3 |
> | `lw x5, 8(x6)` | x5 = the word in memory at address x6 + 8 |
> | `sw x5, 8(x6)` | the word in memory at x6 + 8 = x5 |
> | `beq x5, x6, L` | if x5 equals x6, go to label L |
>
> RISC-V is a **load-store architecture**: only loads and stores use memory, and all arithmetic is between registers. Its regular formats keep the hardware simple. Many useful operations need no instruction of their own. For example, `add x5, x6, x0` copies a register, `addi x5, x0, 7` loads a small constant, and `sub x5, x0, x6` negates.


## 28.2 Instruction formats

> [!sec]- Read 28.2
> An instruction is split into fields. The **opcode** in the lowest 7 bits gives the general type. The fields rd, rs1 and rs2 are 5-bit register numbers for the destination and the two sources. The funct3 and funct7 fields choose the exact operation. An **immediate** is a constant stored inside the instruction.
>
> | Format | Fields from bit 31 down to bit 0 | Used for |
> |---|---|---|
> | R | funct7 (7), rs2 (5), rs1 (5), funct3 (3), rd (5), opcode (7) | add, sub, and, or |
> | I | imm (12), rs1 (5), funct3 (3), rd (5), opcode (7) | addi, lw |
> | S | imm high (7), rs2 (5), rs1 (5), funct3 (3), imm low (5), opcode (7) | sw |
> | B | like S, but the immediate is a branch offset | beq, bne |
>
> The register fields are in the same places in every format that has them, so the registers can be read before the instruction has been fully decoded. That is why the S format splits its immediate in two.
>
> ```python
> def encode_r(f7, rs2, rs1, f3, rd, op):
>     return f7 << 25 | rs2 << 20 | rs1 << 15 | f3 << 12 | rd << 7 | op
>
> def decode(w):
>     return dict(op=w & 127, rd=w >> 7 & 31, f3=w >> 12 & 7,
>                 rs1=w >> 15 & 31, rs2=w >> 20 & 31, f7=w >> 25)
>
> w = encode_r(0, 7, 6, 0, 5, 0b0110011)     # add x5, x6, x7
> print(f"{w:08X}")       # 007302B3
> print(decode(w))
> # {'op': 51, 'rd': 5, 'f3': 0, 'rs1': 6, 'rs2': 7, 'f7': 0}
> ```
>
> A 12-bit immediate is a two's complement number from $-2048$ to $2047$. It is **sign-extended** to 32 bits before use, by copying its top bit into all the higher positions. The B format does not store bit 0 of the offset, because it is always 0, so branches reach from $-4096$ to $+4094$ bytes from the branch instruction.


## 28.3 The parts of a single-cycle datapath

> [!sec]- Read 28.3
> A **datapath** is the set of units through which data flows. In a **single-cycle processor** each instruction finishes in one clock cycle. The main parts are:
>
> - the **program counter** (PC), a register with the address of the current instruction;
> - the instruction memory, which gives the instruction at that address;
> - the **register file**, with 32 registers, two read ports and one write port;
> - the immediate generator, which picks out and sign-extends the constant;
> - the ALU, which adds, subtracts, compares or does logic, and gives a Zero output;
> - the data memory, used only by loads and stores;
> - two adders, one for PC + 4 and one for the branch target, PC + immediate.
>
> Different instructions need different connections, so multiplexers are placed where paths meet. One mux chooses the second ALU input: a register or the immediate. One chooses what is written to the register file: the ALU result or data from memory. One chooses the next PC: PC + 4 or the branch target.
>
> Instruction memory and data memory are drawn as separate units because a load needs both in the same cycle. In a real processor these are two separate level 1 caches in front of one shared main memory.
>
> > [!example] The path of `lw x5, 8(x6)`
> > Fetch: the PC addresses the instruction memory, and the 32-bit instruction comes out.
> > Decode: the register file reads x6, and the immediate generator produces 8.
> > Execute: the mux passes the immediate to the ALU, which works out x6 + 8.
> > Memory: the data memory reads the word at that address.
> > Write back: the mux passes the memory data to the register file, which writes it to x5 at the clock edge. The PC becomes PC + 4 at the same edge.


## 28.4 Control signals

> [!sec]- Read 28.4
> The **control unit** is combinational logic that turns the opcode (and the funct fields) into control signals for the muxes, memories and ALU.
>
> | Signal | Effect when 1 | add | lw | sw | beq |
> |---|---|---|---|---|---|
> | RegWrite | the register file is written | 1 | 1 | 0 | 0 |
> | ALUSrc | the second ALU input is the immediate | 0 | 1 | 1 | 0 |
> | MemRead | the data memory is read | 0 | 1 | 0 | 0 |
> | MemWrite | the data memory is written | 0 | 0 | 1 | 0 |
> | MemToReg | memory data is written to the register | 0 | 1 | any | any |
> | Branch | take the branch if Zero is 1 | 0 | 0 | 0 | 1 |
>
> An entry of "any" is a **don't care**: a store and a branch write no register, so the value of MemToReg has no effect. A branch is taken when Branch AND Zero is 1. For `beq` the ALU subtracts, so Zero is 1 exactly when the two registers are equal.
>
> The small simulator below uses the same signals. Notice that there is no separate code for each instruction. The signals alone steer the data.
>
> ```python
> CONTROL = {   # RegWrite, ALUSrc, MemWrite, MemToReg, Branch, ALU op
>     "add": (1, 0, 0, 0, 0, "+"), "sub": (1, 0, 0, 0, 0, "-"), "addi": (1, 1, 0, 0, 0, "+"),
>     "lw": (1, 1, 0, 1, 0, "+"), "sw": (0, 1, 1, 0, 0, "+"), "beq": (0, 0, 0, 0, 1, "-")}
>
> def run(prog, mem):
>     x, pc = [0] * 32, 0
>     while pc < 4 * len(prog):
>         name, rd, rs1, rs2, imm = prog[pc // 4]
>         rw, src, mw, m2r, br, op = CONTROL[name]
>         a, b = x[rs1], imm if src else x[rs2]
>         alu = a + b if op == "+" else a - b
>         if mw: mem[alu] = x[rs2]
>         if rw and rd != 0: x[rd] = mem[alu] if m2r else alu
>         pc = pc + imm if br and alu == 0 else pc + 4
>     return x
>
> prog = [("addi", 1, 0, 0, 5), ("add", 2, 2, 1, 0), ("addi", 1, 1, 0, -1),
>         ("beq", 0, 1, 0, 8), ("beq", 0, 0, 0, -12), ("sw", 0, 0, 2, 100)]
> mem = {}
> x = run(prog, mem)
> print(x[2], mem)      # 15 {100: 15}
> ```
>
> The program adds 5 + 4 + 3 + 2 + 1. The second `beq` compares x0 with itself, so it always jumps back.


## 28.5 The cost of a single cycle

> [!sec]- Read 28.5
> In a single-cycle design the clock must be slow enough for the slowest instruction. Suppose that the units have these delays: each memory 200 ps, ALU 200 ps, and register file 100 ps to read or write. Ignore the muxes and the control unit.
>
> | Instruction | Fetch | Read registers | ALU | Data memory | Write register | Total |
> |---|---|---|---|---|---|---|
> | lw | 200 | 100 | 200 | 200 | 100 | 800 |
> | sw | 200 | 100 | 200 | 200 | | 700 |
> | add | 200 | 100 | 200 | | 100 | 600 |
> | beq | 200 | 100 | 200 | | | 500 |
>
> The critical path is the load, so every instruction takes 800 ps, even a branch that could finish in 500. The design wastes time and also wastes hardware, since each unit is busy for only part of the cycle.
>
> There are two improvements. A **multicycle processor** splits each instruction into short steps and uses only the steps that it needs, so one memory and one ALU can be reused in different steps. Its control unit is a finite state machine, built as fixed logic or as a stored table called **microcode**. A **pipelined processor** also splits the work into stages, but starts a new instruction every cycle, like an assembly line. With five stages the clock here could be 200 ps. That idea, with its hazards, is the subject of chapter 42.


## 28.6 The performance equation

> [!sec]- Read 28.6
> The only complete measure of performance is the time to run a real program. It is the product of three factors:
> $$T = IC \times CPI \times T_{clk} = \frac{IC \times CPI}{f}.$$
>
> $IC$ is the **instruction count**, the number of instructions executed (not the number in the program file). $CPI$ is the average number of **cycles per instruction**. $T_{clk}$ is the clock period and $f$ the clock frequency. When different kinds of instruction take different numbers of cycles, the average is weighted by how often each kind is executed.
>
> > [!example] Average CPI
> > A program executes 50% ALU instructions (1 cycle), 30% loads and stores (3 cycles) and 20% branches (2 cycles).
> > $CPI = 0.5\times1 + 0.3\times3 + 0.2\times2 = 1.8$.
> > For $2\times10^{9}$ instructions at 3 GHz the time is $2\times10^{9}\times1.8/(3\times10^{9}) = 1.2$ s.
>
> The three factors pull against each other. A better compiler lowers $IC$. A more powerful instruction set may lower $IC$ but raise $CPI$ or $T_{clk}$. Deeper pipelines lower $T_{clk}$ but tend to raise $CPI$. So comparing two processors by clock frequency alone is a mistake, and so is counting only millions of instructions per second across different instruction sets.
>
> **Speedup** is the old time divided by the new time. If only a fraction $p$ of the time is improved, by a factor $s$, then **Amdahl's law** gives an overall speedup of $1/((1-p)+p/s)$. Making branches infinitely fast in the example removes 0.4 of the 1.8 cycles, so the speedup is only $1.8/1.4 \approx 1.29$. The lesson is to improve the common case.

## Key Terms

[[28 Definitions#Instruction set architecture|instruction set architecture]], [[28 Definitions#Microarchitecture|microarchitecture]], [[28 Definitions#Load-store architecture|load-store architecture]], [[28 Definitions#Opcode|opcode]], [[28 Definitions#Immediate|immediate]], [[28 Definitions#Sign extension|sign extension]], [[28 Definitions#Datapath|datapath]], [[28 Definitions#Control unit|control unit]], [[28 Definitions#Register file|register file]], [[28 Definitions#Program counter|program counter]], [[28 Definitions#Single-cycle processor|single-cycle processor]], [[28 Definitions#CPI|CPI]], [[28 Definitions#Speedup|speedup]]

## Summary

A processor is a register file, an ALU and memory joined by multiplexers, with control signals that are worked out from the bits of each instruction.

---
Worked problems are in [[28 Practice Questions]] and the chapter paper is [[28 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 28})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 28, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
