---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 11
page: "flashcards"
tags: ["oc/ch11", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 11"]]})
```

> [!tabs]
> [[11 Source Notes|Source]] [[11 Simple Notes|Simple]] [[11 Derivations|Proofs]] **Flashcards** [[11 Practice Questions|Questions]] [[11 Exam Paper|Paper]] [[11 Definitions|Defs]] [[11 Equations|Eqns]] [[10 Flashcards|◀ 10]] [[12 Flashcards|12 ▶]]

# 11 · Flashcards

> [!lede]
> 87 flashcards for chapter 11. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch11/definitions
Define: Operating system::System software that manages the hardware and provides services to application programs.
Define: Device driver::A program that lets the operating system communicate with a particular piece of hardware.
Define: Paging::Dividing memory into fixed-size blocks so that a program can be spread over any free frames.
Define: Segmentation::Dividing a program into blocks of different sizes that match its logical structure.
Define: Virtual memory::Secondary storage used as if it were main memory when RAM is full.
Define: Disk thrashing::The state in which the computer spends more time swapping pages than doing useful work.
Define: Interrupt::A signal to the processor from hardware or software asking for attention.
Define: Interrupt service routine::The section of code that runs to deal with a particular type of interrupt.
Define: Round robin::A scheduling algorithm that gives each process a fixed time slice in turn.
Define: Compiler::A translator that converts a whole high-level program into machine code before it is run.
Define: Interpreter::A translator that converts and executes a program one statement at a time.
Define: Assembler::A translator that converts assembly language into machine code.
Define: Bytecode::Intermediate code that is run by a virtual machine rather than directly by a processor.
Define: Lexical analysis::The first stage of compilation, which removes comments and whitespace and splits the source into tokens.
Define: Linker::A program that joins compiled modules and library code into one executable program.

## Name the term
#flashcards/oc/ch11/terms
Which term means: System software that manages the hardware and provides services to application programs.::Operating system
Which term means: A program that lets the operating system communicate with a particular piece of hardware.::Device driver
Which term means: Dividing memory into fixed-size blocks so that a program can be spread over any free frames.::Paging
Which term means: Dividing a program into blocks of different sizes that match its logical structure.::Segmentation
Which term means: Secondary storage used as if it were main memory when RAM is full.::Virtual memory
Which term means: The state in which the computer spends more time swapping pages than doing useful work.::Disk thrashing
Which term means: A signal to the processor from hardware or software asking for attention.::Interrupt
Which term means: The section of code that runs to deal with a particular type of interrupt.::Interrupt service routine
Which term means: A scheduling algorithm that gives each process a fixed time slice in turn.::Round robin
Which term means: A translator that converts a whole high-level program into machine code before it is run.::Compiler
Which term means: A translator that converts and executes a program one statement at a time.::Interpreter
Which term means: A translator that converts assembly language into machine code.::Assembler
Which term means: Intermediate code that is run by a virtual machine rather than directly by a processor.::Bytecode
Which term means: The first stage of compilation, which removes comments and whitespace and splits the source into tokens.::Lexical analysis
Which term means: A program that joins compiled modules and library code into one executable program.::Linker

## Equations
#flashcards/oc/ch11/equations
State the formula for: Page number and offset::$p = A \operatorname{DIV} S \qquad d = A \operatorname{MOD} S$
In $p = A \operatorname{DIV} S \qquad d = A \operatorname{MOD} S$, what does each symbol mean?::$p$ = page number, $d$ = offset within the page, $A$ = logical address, $S$ = page size
When do you use: Page number and offset?::Use as the first step when translating an address.
State the formula for: Physical address::$P = f \times S + d$
In $P = f \times S + d$, what does each symbol mean?::$P$ = physical address, $f$ = frame number from the page table, $S$ = page size, $d$ = offset
When do you use: Physical address?::Use after looking up the page. The offset is not changed by translation.
State the formula for: Pages needed::$N = \left\lceil \frac{M}{S} \right\rceil$
In $N = \left\lceil \frac{M}{S} \right\rceil$, what does each symbol mean?::$N$ = number of pages, $M$ = size of the program, $S$ = page size
When do you use: Pages needed?::Use to find how many frames a program needs. The last page may be partly empty.
State the formula for: Turnaround and waiting time::$T = C - A \qquad W = T - R$
In $T = C - A \qquad W = T - R$, what does each symbol mean?::$T$ = turnaround time, $C$ = completion time, $A$ = arrival time, $W$ = waiting time, $R$ = running time needed
When do you use: Turnaround and waiting time?::Use for comparing scheduling algorithms by their mean values.

## Key facts
#flashcards/oc/ch11/facts
What is the difference between system software and application software?::System software runs the computer; application software does tasks for the user.
What is the difference between paging and segmentation?::Pages are all the same size; segments vary in size and match the logical parts of a program.
What is virtual memory?::Disk space used as if it were RAM when RAM is full.
Why are register contents pushed onto a stack at an interrupt?::So that the program can continue from the same point, and so that interrupts can be nested.
Which scheduling algorithm gives each process an equal time slice in turn?::Round robin.
What does pre-emptive mean?::The scheduler can stop a running process before it has finished.
What are the four stages of compilation in OCR?::Lexical analysis, syntax analysis, code generation and optimisation.
In which stage are missing brackets found?::Syntax analysis.
What is stored in a symbol table?::Identifiers with details such as their type, scope and address.
What is an advantage of bytecode?::It runs on any computer that has the virtual machine.
What does a loader do?::Copies an executable from storage into main memory and prepares it to run.
What is the difference between static and dynamic linking?::Static linking copies library code into the executable; dynamic linking finds the library when the program is loaded or run.

## Explain why
#flashcards/oc/ch11/why
Why does an interpreter suit program development?::It runs the code straight away and stops at the line with the error, so faults are quick to find and correct.
Why do software companies usually release compiled programs?::The code runs faster, and users do not see the source code or need a translator.
Why can shortest job first cause starvation?::If short jobs keep arriving, a long job is always passed over and may never run.
Why does a computer slow down when it relies on virtual memory?::Pages have to be moved between RAM and secondary storage, which is far slower than RAM.
Why is a stack used when handling interrupts?::A higher-priority interrupt can break into a service routine, and the latest one must be finished first, which is last in, first out.

## True or false
#flashcards/oc/ch11/truefalse
True or false: Pages in a paging system are all the same size.::True. Segments are the ones that vary in size.
True or false: Virtual memory makes programs run faster than if they were in RAM.::False. Secondary storage is much slower. Its benefit is that more can fit.
True or false: An interrupt is always caused by hardware.::False. Software can cause one too, for example through an error such as division by zero.
True or false: A compiled program can be run without the compiler being present.::True. The output is machine code that the processor can run directly.
True or false: Round robin with a very long time slice behaves like first come first served.::True. Every job finishes in its first slice, so they run in order of arrival.
True or false: Syntax errors are found during lexical analysis.::False. The order of the tokens is checked in the next stage, syntax analysis.
True or false: Bytecode is run directly by any processor.::False. It needs a virtual machine for that type of computer.

## Quick questions
#flashcards/oc/ch11/mcq
Which scheduling algorithm is NOT pre-emptive?::First come first served (With first come first served, each job runs to the end once it has started.)
A page is 1024 bytes. Which page and offset does logical address 3000 have?::Page 2, offset 952 ($3000 = 2 \times 1024 + 952$.)
At which stage of compilation are comments removed?::Lexical analysis (Comments and whitespace mean nothing to later stages, so they go first.)
Which translator turns one mnemonic into one machine instruction?::Assembler (Assembly language matches machine code almost line for line.)
Jobs need 6, 2 and 4 units and all arrive at time 0. What is the mean completion time with shortest job first?::6.67 (They finish at 2, 6 and 12, and $20 \div 3 = 6.67$.)
Which operating system suits the control system of an airbag?::Real-time (The response must come within a guaranteed time.)
What does disk thrashing describe?::Too much time spent swapping pages (There is too little RAM for the programs in use, so pages move in and out all the time.)
A library is updated and every program that uses it benefits at once. Which linking was used?::Dynamic (With dynamic linking the programs share one copy of the library.)

## Cause and effect
#flashcards/oc/ch11/cause
What does this lead to: RAM is full and another program is opened?::Pages that are not in use are moved to virtual memory.
What does this lead to: The time slice in round robin is made very short?::More time is lost in switching between processes.
What does this lead to: Short jobs keep arriving under shortest job first?::A long job may starve.
What does this lead to: A dynamically linked library is deleted?::Programs that depend on it stop working.
What does this lead to: A source file has a missing bracket?::Syntax analysis fails and no object code is produced.
What does this lead to: A higher-priority interrupt arrives during a service routine?::The routine is paused, its registers are saved on the stack and the new routine runs.

## Common mistakes
#flashcards/oc/ch11/mistakes
What is wrong with: "A page and a segment are the same thing."::Pages have a fixed size. Segments vary and follow the logical structure.
What is wrong with: "An interpreter produces an executable file."::It produces no file; it runs the program as it translates it.
What is wrong with: "Virtual memory is extra RAM."::It is space on secondary storage that is used as if it were RAM.
What is wrong with: "Interrupts are checked in the middle of an instruction."::They are checked at the end of each fetch-decode-execute cycle.
What is wrong with: "Optimisation corrects errors in the program."::It makes correct code faster or smaller. It does not find mistakes.

## Sequences
#flashcards/oc/ch11/order
Put in order: Stages of compilation::Comments and whitespace are removed → The source is split into tokens → The tokens are checked against the grammar and a syntax tree is built → Object code is generated from the tree → The code is optimised
Put in order: Starting a computer::The power is switched on → The BIOS or UEFI runs from non-volatile memory → The hardware is tested → The bootstrap loader copies the operating system into RAM → The operating system takes control and shows the user interface

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
