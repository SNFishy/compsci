---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 11
page: "source"
tags: ["oc/ch11", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 11"]]})
```

> [!tabs]
> **Source** [[11 Simple Notes|Simple]] [[11 Derivations|Proofs]] [[11 Flashcards|Flashcards]] [[11 Practice Questions|Questions]] [[11 Exam Paper|Paper]] [[11 Definitions|Defs]] [[11 Equations|Eqns]] [[10 Source Notes|◀ 10]] [[12 Source Notes|12 ▶]]

# 11 · Operating systems and translators

> [!lede]
> The full notes for chapter 11, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 11 · Source Notes
> Written for this site from the AQA and OCR A-level Computer Science specifications; read alongside *Operating Systems: Three Easy Pieces* (Arpaci-Dusseau) and Isaac Computer Science, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 11, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 11})
```

## Contents
[[#11.1 What an operating system does|11.1]] · [[#11.2 Memory management|11.2]] · [[#11.3 Interrupts|11.3]] · [[#11.4 Scheduling|11.4]] · [[#11.5 Translators|11.5]] · [[#11.6 The stages of compilation|11.6]] · [[#11.7 Linkers, loaders and software licences|11.7]]

## 11.1 What an operating system does

> [!sec]- Read 11.1
> **Software** is divided into two groups. **Application software** carries out tasks for the user, such as writing a letter. **System software** runs and manages the computer itself, and includes the operating system, utility programs, libraries and translators.
>
> The **operating system** is the software that manages the hardware and gives applications a simpler machine to work with. Its main jobs are:
> - managing the processor by scheduling processes
> - managing memory, so that each process has its own space
> - managing input and output through **device drivers**, which are programs that tell the operating system how to use a particular piece of hardware
> - managing files, folders and access rights
> - security, user accounts and the user interface
>
> AQA describes this as hiding the complexities of the hardware by providing a virtual machine. A program just asks for a file to be opened, and does not need to know what kind of disk holds it.
>
> OCR lists several types of operating system:
>
> | Type | Main feature |
> |---|---|
> | Multi-tasking | several programs appear to run at once |
> | Multi-user | many users share one computer at the same time |
> | Distributed | several computers act as a single system |
> | Embedded | built for one device, small and efficient |
> | Real-time | guarantees a response within a fixed time |
>
> When a computer is switched on, the **BIOS** (or its modern replacement, UEFI) tests the hardware, and then a bootstrap loader copies the operating system from storage into memory.
>
> A **utility program** does one maintenance job, such as backup, compression, encryption or defragmentation.


## 11.2 Memory management

> [!sec]- Read 11.2
> Several processes are in memory at once, so the operating system has to divide it up and stop one process from reading or changing another's data.
>
> **Paging** divides memory into fixed-size blocks: the program is split into **pages**, and main memory into frames of the same size. Any page can go into any free frame, and a **page table** records where each one is. **Segmentation** divides a program into blocks of different sizes that match its logical structure, such as one segment for each subroutine.
>
> > [!example] Finding a physical address
> > Pages are 4096 bytes and the logical address is 10,000.
> > Page number: $10\,000 \operatorname{DIV} 4096 = 2$. Offset: $10\,000 \operatorname{MOD} 4096 = 1808$.
> > The page table says that page 2 is in frame 5.
> > Physical address: $5 \times 4096 + 1808 = 22\,288$.
>
> ```python
> PAGE = 4096
> table = {0: 3, 1: 7, 2: 5}
>
> def physical(address):
>     page, offset = address // PAGE, address % PAGE
>     return table[page] * PAGE + offset
>
> print(physical(10000), physical(5000))   # 22288 29576
> ```
>
> **Virtual memory** is an area of secondary storage that is used as if it were main memory when RAM is full. Pages not in use are moved out to disk and brought back when needed. It allows larger programs, and more of them, to run than would fit in RAM.
>
> Disk is far slower than RAM. If there is too little RAM, the system may spend most of its time swapping pages and hardly any on useful work. This is called **disk thrashing**, and the cure is to close programs or add more RAM. Chapter 34 covers all of this in detail.


## 11.3 Interrupts

> [!sec]- Read 11.3
> An **interrupt** is a signal sent to the processor by hardware or software to ask for attention. Examples are a key being pressed, a printer running out of paper, a timer reaching zero, a disk finishing a transfer, and an error such as division by zero.
>
> The alternative is polling, in which the processor keeps asking each device whether it needs anything. That wastes time, as the answer is usually no.
>
> The processor checks for interrupts at the end of each fetch-decode-execute cycle. If there is one with a higher priority than the current task, then:
> 1. the contents of the registers, including the program counter, are pushed onto a stack
> 2. the source of the interrupt is identified
> 3. the address of the correct **interrupt service routine** (ISR) is loaded into the program counter
> 4. the ISR runs
> 5. the saved register contents are popped, and the original program carries on
>
> A stack is used because a second interrupt with a higher priority may arrive while the first is being handled. Its details go on top, are dealt with first, and are removed first.
>
> > [!example] Nested interrupts
> > A program P is running. A printer interrupt (priority 2) arrives, so P's registers are pushed and the printer ISR starts.
> > A power failure interrupt (priority 9) arrives. It has a higher priority, so the printer ISR's registers are pushed and the power ISR starts.
> > When the power ISR ends, the printer ISR is popped and finishes, and then P is popped and continues.
> > If the second interrupt had been a key press of priority 1, it would have waited in a queue.


## 11.4 Scheduling

> [!sec]- Read 11.4
> A processor core runs one process at a time, so the **scheduler** decides which process is given the processor next. It aims to keep the processor busy, finish as many jobs as possible, give users quick responses and be fair. AQA expects you to know that scheduling is a role of the operating system; the named algorithms below are on the OCR specification.
>
> | Algorithm | Rule | Drawback |
> |---|---|---|
> | First come first served | run jobs to the end in order of arrival | short jobs wait behind long ones |
> | Shortest job first | run the shortest waiting job to the end | long jobs may starve, and run times must be estimated |
> | Shortest remaining time | like the last, but a shorter new job takes over | starvation, more switching |
> | Round robin | each job in turn gets a fixed **time slice** | slower for long jobs if the slice is short |
> | Multi-level feedback queues | several queues of different priority; jobs move between them | complex |
>
> A scheduler is **pre-emptive** if it can stop a running process before it has finished. Round robin and shortest remaining time are pre-emptive.
>
> > [!example] Comparing three algorithms
> > Jobs A, B and C arrive together at time 0, in that order, and need 5, 3 and 1 units.
> > First come first served: they finish at 5, 8 and 9, so the mean is $22 \div 3 = 7.33$.
> > Shortest job first: the order is C, B, A, finishing at 1, 4 and 9, so the mean is $14 \div 3 = 4.67$.
> > Round robin with a slice of 2: A 0 to 2, B 2 to 4, C 4 to 5, A 5 to 7, B 7 to 8, A 8 to 9. They finish at 9, 8 and 5, so the mean is 7.33.
>
> ```python
> def round_robin(jobs, slice_):
>     queue, time, done = list(jobs), 0, {}
>     while queue:
>         name, left = queue.pop(0)
>         used = min(slice_, left)
>         time += used
>         if left > used:
>             queue.append((name, left - used))
>         else:
>             done[name] = time
>     return done
>
> print(round_robin([("A", 5), ("B", 3), ("C", 1)], 2))   # {'C': 5, 'B': 8, 'A': 9}
> ```
>
> Round robin did no better on the mean, but the short job C got a turn quickly. That matters to a person waiting at a screen.


## 11.5 Translators

> [!sec]- Read 11.5
> A processor can run only machine code. A **low-level language** is close to the hardware: machine code and assembly. A **high-level language** such as Python uses constructs that suit people, and one statement may become many machine instructions.
>
> There are three kinds of translator. An **assembler** translates assembly language into machine code, usually one instruction for each line. A **compiler** translates the whole of a high-level program into machine code before it is run. An **interpreter** translates and executes a program one statement at a time.
>
> | | Compiler | Interpreter |
> |---|---|---|
> | Output | an object code or executable file | none, as it runs the program directly |
> | Speed when running | fast | slower, as translation happens at run time |
> | Errors | reported together after compiling | stops at the first one it reaches |
> | Source code needed by the user | no | yes, along with the interpreter |
> | Portable | only to the same kind of processor and system | to any machine with the interpreter |
> | Best for | software being released | development and testing |
>
> Some languages take a middle route. The source is compiled to **bytecode**, an intermediate code for an imaginary processor, and a **virtual machine** then interprets it on the real one. Java does this, and so does standard Python. The same bytecode runs on any computer that has the virtual machine, and it is faster than interpreting the source directly. The cost is that it is slower than true machine code, though virtual machines often compile the busiest parts while the program runs.


## 11.6 The stages of compilation

> [!sec]- Read 11.6
> The stages below are on the OCR specification; AQA asks only for the roles of the translators.
>
> 1. **Lexical analysis**: whitespace and comments are removed, and the source is split into **tokens**, such as keywords, identifiers, operators and numbers. Identifiers are entered in the symbol table.
> 2. **Syntax analysis**: the tokens are checked against the grammar of the language, and an **abstract syntax tree** is built. Syntax errors are reported here. The symbol table is filled in with details such as data types, and semantic errors such as an undeclared variable or mismatched types are found.
> 3. **Code generation**: the tree is converted into machine code (object code).
> 4. **Optimisation**: the code is improved to run faster or use less memory, for example by removing instructions that have no effect.
>
> > [!example] Following one line through
> > Source: `total = price * 3  # cost`
> > Lexical analysis removes the comment and gives the tokens: identifier `total`, operator `=`, identifier `price`, operator `*`, number `3`.
> > Syntax analysis checks the order and builds a tree with `=` at the top, `total` on the left and `*` on the right, with `price` and `3` below it.
> > Code generation gives: load price, multiply by 3, store in total.
>
> ```python
> import re
> line = "total = price * 3  # cost"
> line = line.split("#")[0]
> print(re.findall(r"[A-Za-z_]\w*|\d+|[=+*/()-]", line))
> # ['total', '=', 'price', '*', '3']
> ```
>
> The **symbol table** is a data structure that holds every identifier with its type, scope and address. It is often a hash table, because it is searched so often. Optimisation can slow compilation down and may make the final code harder to match with the source when debugging.


## 11.7 Linkers, loaders and software licences

> [!sec]- Read 11.7
> Few programs are written entirely from nothing. A **library** is a collection of ready-made, tested subroutines that programs can use. It saves time and gives access to expert work, for example in cryptography or mathematics.
>
> A **linker** joins the compiled modules and library code into one executable program. In **static linking** the library code is copied into the executable, so the file is larger but needs nothing else. In **dynamic linking** the executable holds only references, and the library is found when the program is loaded or run. Files are then smaller and one update to the library helps every program, but a missing or changed library can stop programs from working.
>
> A **loader** is the part of the operating system that copies an executable from storage into main memory and prepares it to run.
>
> > [!example] Static or dynamic?
> > 50 programs each use the same 4 MB library.
> > Static linking: $50 \times 4 = 200$ MB of copies.
> > Dynamic linking: one shared copy of 4 MB.
> > The saving is 196 MB, and a security fix is needed in only one place.
>
> OCR also compares licences. **Open source** software is released with its source code, and the licence lets people study, change and share it. **Closed source** (proprietary) software is supplied only as compiled code under a licence that restricts its use. Open source is usually free of charge and can be adapted, with help coming from a community. Closed source normally comes with paid support and regular tested updates, but the user depends on one supplier.

## Key Terms

[[11 Definitions#Operating system|operating system]], [[11 Definitions#Device driver|device driver]], [[11 Definitions#Paging|paging]], [[11 Definitions#Segmentation|segmentation]], [[11 Definitions#Virtual memory|virtual memory]], [[11 Definitions#Disk thrashing|disk thrashing]], [[11 Definitions#Interrupt|interrupt]], [[11 Definitions#Interrupt service routine|interrupt service routine]], [[11 Definitions#Round robin|round robin]], [[11 Definitions#Compiler|compiler]], [[11 Definitions#Interpreter|interpreter]], [[11 Definitions#Assembler|assembler]], [[11 Definitions#Bytecode|bytecode]], [[11 Definitions#Lexical analysis|lexical analysis]], [[11 Definitions#Linker|linker]]

## Summary

The operating system shares out the hardware and hides its details, while translators turn the code people write into code a processor can run.

---
Worked problems are in [[11 Practice Questions]] and the chapter paper is [[11 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 11})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 11, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
