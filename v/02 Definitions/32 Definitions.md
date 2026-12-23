---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 32
page: "defs"
tags: ["oc/ch32", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 32"]]})
```

> [!tabs]
> [[32 Source Notes|Source]] [[32 Simple Notes|Simple]] [[32 Derivations|Proofs]] [[32 Flashcards|Flashcards]] [[32 Practice Questions|Questions]] [[32 Exam Paper|Paper]] **Defs** [[32 Equations|Eqns]] [[31 Definitions|◀ 31]] [[33 Definitions|33 ▶]]

# 32 · Definitions

> [!hero] Chapter 32: Processes and system calls

> [!lede]
> Chapter 32: Processes and system calls

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Process
A running program together with its memory, registers, open files and other state.

### Address space
The set of memory addresses that a process can use, holding its code, data, heap and stack.

### Process control block
The kernel's record of a process, including its PID, state, saved registers and open files.

### User mode
The CPU mode used by ordinary programs, in which privileged instructions are not allowed.

### Kernel mode
The CPU mode in which all instructions are allowed, used only by the operating system kernel.

### System call
A controlled request from a program to the kernel for a service.

### Trap
A switch from user mode to kernel mode at a fixed entry point, caused by a special instruction or an error.

### File descriptor
A small integer that identifies one of a process's open files.

### Copy-on-write
Sharing memory pages after a fork and copying a page only when one process writes to it.

### Context switch
Saving the state of one process and loading the state of another so that the CPU can run it.

### Zombie
A process that has ended but whose exit status has not yet been collected by its parent.

### Orphan
A process whose parent has ended before it.

### Signal
A numbered message sent to a process to tell it about an event.

### Pre-emption
Taking the CPU away from a running process without its agreement.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
