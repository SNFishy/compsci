---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 28
page: "defs"
tags: ["oc/ch28", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 28"]]})
```

> [!tabs]
> [[28 Source Notes|Source]] [[28 Simple Notes|Simple]] [[28 Derivations|Proofs]] [[28 Flashcards|Flashcards]] [[28 Practice Questions|Questions]] [[28 Exam Paper|Paper]] **Defs** [[28 Equations|Eqns]] [[27 Definitions|◀ 27]] [[29 Definitions|29 ▶]]

# 28 · Definitions

> [!hero] Chapter 28: Building a CPU

> [!lede]
> Chapter 28: Building a CPU

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Instruction set architecture
The definition of the registers, instructions, formats and effects that software can rely on.

### Microarchitecture
The particular circuit design that implements an instruction set.

### Load-store architecture
An instruction set in which only load and store instructions use memory.

### Opcode
The field of an instruction that gives its general type.

### Immediate
A constant stored inside an instruction.

### Sign extension
Widening a two's complement number by copying its top bit into the new higher bits.

### Datapath
The registers, ALU, memories, multiplexers and wires through which data flows.

### Control unit
The logic that turns the bits of an instruction into signals that steer the datapath.

### Register file
A small, fast memory that holds the processor's registers and has separate read and write ports.

### Program counter
The register that holds the address of the current instruction.

### Single-cycle processor
A design in which every instruction finishes in exactly one long clock cycle.

### CPI
The average number of clock cycles per executed instruction.

### Speedup
The old execution time divided by the new execution time.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
