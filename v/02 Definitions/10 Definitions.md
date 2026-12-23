---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 10
page: "defs"
tags: ["oc/ch10", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 10"]]})
```

> [!tabs]
> [[10 Source Notes|Source]] [[10 Simple Notes|Simple]] [[10 Derivations|Proofs]] [[10 Flashcards|Flashcards]] [[10 Practice Questions|Questions]] [[10 Exam Paper|Paper]] **Defs** [[10 Equations|Eqns]] [[09 Definitions|◀ 9]] [[11 Definitions|11 ▶]]

# 10 · Definitions

> [!hero] Chapter 10: The CPU and assembly language

> [!lede]
> Chapter 10: The CPU and assembly language

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Arithmetic logic unit
The part of the processor that carries out arithmetic, comparisons and logical operations.

### Control unit
The part of the processor that decodes instructions and sends control signals to the other parts.

### Program counter
The register that holds the address of the next instruction to be fetched.

### Memory address register
The register that holds the address of the memory location being read from or written to.

### Memory data register
The register that holds data just read from memory or about to be written; AQA calls it the memory buffer register.

### Current instruction register
The register that holds the instruction being decoded and executed.

### Bus
A set of parallel wires that carries signals between parts of a computer.

### Opcode
The part of a machine code instruction that says which operation to carry out.

### Operand
The part of an instruction that gives the data, or the address of the data, to be used.

### Addressing mode
The way in which the operand of an instruction is interpreted to find the data.

### Pipelining
Overlapping the stages of several instructions so that one can be fetched while others are decoded and executed.

### Von Neumann architecture
A design in which instructions and data share one memory and one set of buses.

### Harvard architecture
A design in which instructions and data have separate memories and separate buses.

### Cache
A small amount of very fast memory near the processor that holds recently used instructions and data.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
