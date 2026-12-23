---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 44
page: "defs"
tags: ["oc/ch44", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 44"]]})
```

> [!tabs]
> [[44 Source Notes|Source]] [[44 Simple Notes|Simple]] [[44 Derivations|Proofs]] [[44 Flashcards|Flashcards]] [[44 Practice Questions|Questions]] [[44 Exam Paper|Paper]] **Defs** [[44 Equations|Eqns]] [[43 Definitions|◀ 43]] [[45 Definitions|45 ▶]]

# 44 · Definitions

> [!hero] Chapter 44: Kernels, protection and virtualisation

> [!lede]
> Chapter 44: Kernels, protection and virtualisation

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Kernel mode
The processor mode in which every instruction is allowed.

### System call
A controlled entry into the kernel, made by a program to request a service.

### Trap
A switch into the kernel caused by an instruction, such as a system call or a privileged operation in user mode.

### Monolithic kernel
A kernel in which most operating system services share one privileged address space.

### Microkernel
A kernel that keeps only a few basic mechanisms and runs other services as user processes.

### Trusted computing base
All the parts of a system that must work correctly for it to be secure.

### Access control list
A list, stored with an object, of which subjects may do what to it.

### Capability
An unforgeable token held by a subject that names an object and the rights to it.

### Least privilege
The principle of giving each program or user only the rights it needs.

### Mandatory access control
Access rules set by a system-wide policy that owners cannot change.

### Hypervisor
Software that shares one computer among several virtual machines.

### Paravirtualisation
Changing a guest kernel so that it calls the hypervisor directly.

### Nested paging
Hardware that translates guest virtual to guest physical to host physical addresses by itself.

### Container
A group of processes with a restricted view and limited resources, sharing the host's kernel.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
