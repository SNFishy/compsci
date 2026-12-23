---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 44
page: "flashcards"
tags: ["oc/ch44", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 44"]]})
```

> [!tabs]
> [[44 Source Notes|Source]] [[44 Simple Notes|Simple]] [[44 Derivations|Proofs]] **Flashcards** [[44 Practice Questions|Questions]] [[44 Exam Paper|Paper]] [[44 Definitions|Defs]] [[44 Equations|Eqns]] [[43 Flashcards|◀ 43]] [[45 Flashcards|45 ▶]]

# 44 · Flashcards

> [!lede]
> 80 flashcards for chapter 44. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch44/definitions
Define: Kernel mode::The processor mode in which every instruction is allowed.
Define: System call::A controlled entry into the kernel, made by a program to request a service.
Define: Trap::A switch into the kernel caused by an instruction, such as a system call or a privileged operation in user mode.
Define: Monolithic kernel::A kernel in which most operating system services share one privileged address space.
Define: Microkernel::A kernel that keeps only a few basic mechanisms and runs other services as user processes.
Define: Trusted computing base::All the parts of a system that must work correctly for it to be secure.
Define: Access control list::A list, stored with an object, of which subjects may do what to it.
Define: Capability::An unforgeable token held by a subject that names an object and the rights to it.
Define: Least privilege::The principle of giving each program or user only the rights it needs.
Define: Mandatory access control::Access rules set by a system-wide policy that owners cannot change.
Define: Hypervisor::Software that shares one computer among several virtual machines.
Define: Paravirtualisation::Changing a guest kernel so that it calls the hypervisor directly.
Define: Nested paging::Hardware that translates guest virtual to guest physical to host physical addresses by itself.
Define: Container::A group of processes with a restricted view and limited resources, sharing the host's kernel.

## Name the term
#flashcards/oc/ch44/terms
Which term means: The processor mode in which every instruction is allowed.::Kernel mode
Which term means: A controlled entry into the kernel, made by a program to request a service.::System call
Which term means: A switch into the kernel caused by an instruction, such as a system call or a privileged operation in user mode.::Trap
Which term means: A kernel in which most operating system services share one privileged address space.::Monolithic kernel
Which term means: A kernel that keeps only a few basic mechanisms and runs other services as user processes.::Microkernel
Which term means: All the parts of a system that must work correctly for it to be secure.::Trusted computing base
Which term means: A list, stored with an object, of which subjects may do what to it.::Access control list
Which term means: An unforgeable token held by a subject that names an object and the rights to it.::Capability
Which term means: The principle of giving each program or user only the rights it needs.::Least privilege
Which term means: Access rules set by a system-wide policy that owners cannot change.::Mandatory access control
Which term means: Software that shares one computer among several virtual machines.::Hypervisor
Which term means: Changing a guest kernel so that it calls the hypervisor directly.::Paravirtualisation
Which term means: Hardware that translates guest virtual to guest physical to host physical addresses by itself.::Nested paging
Which term means: A group of processes with a restricted view and limited resources, sharing the host's kernel.::Container

## Equations
#flashcards/oc/ch44/equations
State the formula for: Nested page walk::$R = (g + 1)(h + 1) - 1$
In $R = (g + 1)(h + 1) - 1$, what does each symbol mean?::$R$ = memory references on a TLB miss, $g$ = levels in the guest page table, $h$ = levels in the host page table
When do you use: Nested page walk?::Use for the worst-case cost of address translation in a virtual machine.
State the formula for: Overhead of traps::$\text{overhead} = r \times t$
In $\text{overhead} = r \times t$, what does each symbol mean?::$r$ = traps or exits per second, $t$ = time for each one in seconds
When do you use: Overhead of traps?::Use for the fraction of one processor lost to system calls or virtual machine exits.
State the formula for: Unix mode digit::$d = 4r + 2w + x$
In $d = 4r + 2w + x$, what does each symbol mean?::$r$ = 1 if reading is allowed, $w$ = 1 if writing is allowed, $x$ = 1 if executing is allowed
When do you use: Unix mode digit?::Use once for each of the owner, the group and others, giving three octal digits.

## Key facts
#flashcards/oc/ch44/facts
Name the three ways to enter the kernel.::System calls, exceptions and interrupts.
What stops a program from keeping the processor for ever?::The timer interrupt, which returns control to the kernel.
What does a microkernel keep in kernel mode?::Address spaces, threads and scheduling, and inter-process communication.
Which part of the access matrix is an ACL?::A column: one object and all the subjects' rights to it.
What does Unix mode 750 allow?::The owner has all rights, the group can read and execute, and others have none.
What are the two Bell-LaPadula rules?::No read up and no write down.
What is a setuid program?::One that runs with the rights of the file's owner, not of the user who started it.
What condition did Popek and Goldberg give for trap and emulate?::Every sensitive instruction must be a privileged instruction.
How many memory references can a nested walk take with 4 levels in guest and host?::24.
Which two Linux features create containers?::Namespaces (what can be seen) and control groups (what can be used).

## Explain why
#flashcards/oc/ch44/why
Why does the kernel, and not the program, choose the address of a system call handler?::If a program could pick the address, it could jump into the middle of kernel code and skip the security checks.
Why must the kernel check pointers passed by a program?::The kernel can access all memory, so a bad pointer could make it read or overwrite memory that the program itself may not touch.
Why is a driver bug more dangerous in a monolithic kernel?::The driver shares the kernel's address space and privilege, so a fault can corrupt anything. In a microkernel the driver is a separate process that can be restarted.
Why was the original x86 hard to virtualise?::Some sensitive instructions did not trap in user mode, so the hypervisor had no chance to emulate them.
Why do containers start faster than virtual machines?::They are ordinary processes on a kernel that is already running, so there is no guest operating system to boot.

## True or false
#flashcards/oc/ch44/truefalse
True or false: A system call is as cheap as an ordinary function call.::False. It changes the processor mode, saves state and disturbs caches.
True or false: Loadable modules make Linux a microkernel.::False. Modules run in kernel mode with full privilege.
True or false: In Unix, an owner with no read bit can still read the file through the group bits.::False. Only the first matching class is checked, and the owner class matches first.
True or false: An open file descriptor behaves like a capability.::True. It names an object with certain rights, and holding it is enough to use it.
True or false: A container can run a program built for a different operating system's kernel.::False. It shares the host's kernel, so it needs a matching system call interface.
True or false: With shadow page tables, a TLB miss walks only one set of tables.::True. The shadow table maps guest virtual addresses straight to host physical ones.
True or false: No write down stops secret information from leaking to lower levels.::True. A subject cannot copy what it has read into a less secret object.

## Quick questions
#flashcards/oc/ch44/mcq
What happens when a user program executes a privileged instruction?::The processor traps to the kernel (The kernel then usually ends the program.)
Which part would run outside the kernel in a typical microkernel system?::A file system server (File systems, drivers and network code run as user processes.)
A file has mode 640, owner alice and group staff. Bob is in staff. What can Bob do?::Read only (The group digit is 4, which is read.)
Under Bell-LaPadula, a subject at level secret may...::read public files and write top secret files (Reading down and writing up are allowed.)
What does a type 1 hypervisor run on?::The hardware directly (Type 2 hypervisors run on a host operating system.)
Which problem does nested paging solve, compared with shadow page tables?::Exits every time the guest changes its page tables (The hardware walks both tables, so the hypervisor need not track the changes.)
Which feature limits the amount of memory a container can use?::Control groups (Namespaces limit what is visible, and control groups limit resources.)
What is the main security disadvantage of containers compared with virtual machines?::They share the host's kernel (One kernel vulnerability may affect them all.)

## Cause and effect
#flashcards/oc/ch44/cause
What does this lead to: A user program runs an endless loop?::The timer interrupt still returns control to the kernel, which can run something else.
What does this lead to: The kernel fails to check a pointer from a program?::The program may be able to read or change kernel memory.
What does this lead to: A driver process crashes in a microkernel system?::The driver can be restarted while the rest of the system continues.
What does this lead to: A guest kernel changes its page tables under shadow paging?::The hypervisor must be entered to update the shadow table.
What does this lead to: A serious bug is found in the host's kernel?::Every container on that host may be affected.
What does this lead to: A setuid root program has a bug?::An ordinary user may be able to gain full control of the machine.

## Common mistakes
#flashcards/oc/ch44/mistakes
What is wrong with: "A container is a virtual machine that uses less memory."::A container is a group of processes on the host's kernel. There is no virtual hardware and no guest kernel.
What is wrong with: "Kernel mode and the root user are the same thing."::Root is a user identity checked by the kernel. Root's programs still run in user mode.
What is wrong with: "The kernel is a process that runs in the background."::It is mostly code that runs on behalf of processes when they trap, and on interrupts.
What is wrong with: "Mode 077 gives the owner the most access."::The first digit is for the owner, so the owner has no rights while everyone else has all of them.
What is wrong with: "Virtual machines run every instruction through an emulator."::Most guest instructions run directly on the processor. Only certain events go to the hypervisor.

## Sequences
#flashcards/oc/ch44/order
Put in order: Handling a system call::The program loads the call number and arguments → The program executes the trap instruction → The hardware switches to kernel mode and jumps to the handler → The kernel checks the call number and arguments → The kernel carries out the service → The kernel returns to user mode
Put in order: Moving a running virtual machine to another host::Copy all memory pages while the machine keeps running → Copy the pages that were changed during the first copy → Repeat until few changed pages are left → Pause the machine → Copy the last pages and the processor state → Resume the machine on the new host

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
