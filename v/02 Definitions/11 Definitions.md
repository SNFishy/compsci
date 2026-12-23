---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 11
page: "defs"
tags: ["oc/ch11", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 11"]]})
```

> [!tabs]
> [[11 Source Notes|Source]] [[11 Simple Notes|Simple]] [[11 Derivations|Proofs]] [[11 Flashcards|Flashcards]] [[11 Practice Questions|Questions]] [[11 Exam Paper|Paper]] **Defs** [[11 Equations|Eqns]] [[10 Definitions|◀ 10]] [[12 Definitions|12 ▶]]

# 11 · Definitions

> [!hero] Chapter 11: Operating systems and translators

> [!lede]
> Chapter 11: Operating systems and translators

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Operating system
System software that manages the hardware and provides services to application programs.

### Device driver
A program that lets the operating system communicate with a particular piece of hardware.

### Paging
Dividing memory into fixed-size blocks so that a program can be spread over any free frames.

### Segmentation
Dividing a program into blocks of different sizes that match its logical structure.

### Virtual memory
Secondary storage used as if it were main memory when RAM is full.

### Disk thrashing
The state in which the computer spends more time swapping pages than doing useful work.

### Interrupt
A signal to the processor from hardware or software asking for attention.

### Interrupt service routine
The section of code that runs to deal with a particular type of interrupt.

### Round robin
A scheduling algorithm that gives each process a fixed time slice in turn.

### Compiler
A translator that converts a whole high-level program into machine code before it is run.

### Interpreter
A translator that converts and executes a program one statement at a time.

### Assembler
A translator that converts assembly language into machine code.

### Bytecode
Intermediate code that is run by a virtual machine rather than directly by a processor.

### Lexical analysis
The first stage of compilation, which removes comments and whitespace and splits the source into tokens.

### Linker
A program that joins compiled modules and library code into one executable program.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
