---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 44
page: "source"
tags: ["oc/ch44", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 44"]]})
```

> [!tabs]
> **Source** [[44 Simple Notes|Simple]] [[44 Derivations|Proofs]] [[44 Flashcards|Flashcards]] [[44 Practice Questions|Questions]] [[44 Exam Paper|Paper]] [[44 Definitions|Defs]] [[44 Equations|Eqns]] [[43 Source Notes|◀ 43]] [[45 Source Notes|45 ▶]]

# 44 · Kernels, protection and virtualisation

> [!lede]
> The full notes for chapter 44, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 44 · Source Notes
> Written for this site from read alongside *Operating Systems: Three Easy Pieces* (Arpaci-Dusseau) and *Security Engineering* (Anderson), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 44, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 44})
```

## Contents
[[#44.1 User mode, kernel mode and system calls|44.1]] · [[#44.2 Kernel structures|44.2]] · [[#44.3 Access control|44.3]] · [[#44.4 Security policies and principles|44.4]] · [[#44.5 Virtual machines|44.5]] · [[#44.6 Virtualising memory|44.6]] · [[#44.7 Containers compared with virtual machines|44.7]]

## 44.1 User mode, kernel mode and system calls

> [!sec]- Read 44.1
> An operating system must run untrusted programs at full speed and still stay in control. The answer is **limited direct execution**: programs run straight on the processor, but the hardware restricts what they can do.
>
> The processor has at least two privilege levels. In **kernel mode** every instruction is allowed. In **user mode**, privileged instructions, such as changing the page tables, turning off interrupts or talking to devices, cause a **trap** into the kernel. There are only three ways to enter the kernel:
>
> - a **system call**, which a program makes on purpose;
> - an **exception**, such as a page fault or division by zero;
> - an **interrupt** from a device or the timer.
>
> In each case the hardware switches mode and jumps to an address from a table that the kernel set up at boot. The program chooses which service it wants by number, but it can never choose the address at which kernel code starts. The **timer interrupt** is what keeps control with the kernel: even a program in an endless loop is interrupted some milliseconds later.
>
> ```python
> HANDLERS = {0: "read", 1: "write", 60: "exit"}     # set up by the kernel at boot
>
> def trap(number, pointer, user_limit=0x8000):
>     if number not in HANDLERS:
>         return "error: no such call"
>     if pointer >= user_limit:
>         return "error: bad address"
>     return HANDLERS[number]
>
> print(trap(1, 0x1000))   # write
> print(trap(1, 0x9000))   # error: bad address
> ```
>
> The kernel must check every argument, above all pointers. Otherwise a program could ask it to write into kernel memory on its behalf. The switch itself takes tens to hundreds of nanoseconds, plus the indirect cost of disturbed caches, so programs buffer small reads and writes.


## 44.2 Kernel structures

> [!sec]- Read 44.2
> How much code should run in kernel mode?
>
> A **monolithic kernel** puts nearly everything there: scheduling, memory, file systems, network protocols and device drivers, all in one address space. Parts call each other with ordinary function calls, so it is fast. The weakness is that a bug in any driver can crash or compromise the whole system. Linux is monolithic, although **loadable modules** let drivers be added while it is running. A module still has full kernel privilege.
>
> A **microkernel** keeps only what must be privileged: address spaces, threads, scheduling and **inter-process communication** (IPC). File systems, drivers and network code run as user processes that exchange messages. A driver that crashes can be restarted, and the trusted code is small enough to study closely. The seL4 microkernel, of roughly ten thousand lines of C, has a machine-checked proof that its code meets its specification.
>
> > [!example] Counting mode switches for one file read
> > Monolithic: enter the kernel, return. That is 2 switches.
> > Microkernel with a separate file server: program to kernel to server (2), then server to kernel to program (2). That is 4 switches and 2 changes of address space.
> > If the server must ask a separate disk driver, the count is 8.
>
> Early microkernels were slow for this reason. Later designs made IPC very fast by passing small messages in registers. Many systems are **hybrids**, keeping some services in the kernel for speed and moving others out for safety. The wider aim is to shrink the **trusted computing base**: all the hardware and software that must be correct for the system to be secure.


## 44.3 Access control

> [!sec]- Read 44.3
> Protection asks whether a **subject** (a process acting for a user) may perform an operation on an **object** (such as a file). The full answer is an **access matrix** with a row for each subject and a column for each object. It is mostly empty, so systems store it in one of two ways.
>
> - An **access control list** (ACL) stores a column: each object lists who may do what. It is easy to see who can use a file, and to remove a right. It is hard to list everything one user can reach.
> - A **capability** list stores a row: each subject holds unforgeable tokens, each naming an object and the rights to it. Passing on a right is easy, but withdrawing it later is harder. An open file descriptor behaves much like a capability.
>
> Unix uses a short ACL: read, write and execute bits for the owner, the group and others, often written in octal.
>
> ```python
> def allowed(mode, uid, groups, owner, group, want):
>     if uid == owner:
>         bits = mode >> 6
>     elif group in groups:
>         bits = mode >> 3
>     else:
>         bits = mode
>     return bits & {"r": 4, "w": 2, "x": 1}[want] != 0
>
> print(allowed(0o640, 7, {20}, owner=5, group=20, want="r"))   # True
> print(allowed(0o640, 7, {20}, owner=5, group=20, want="w"))   # False
> ```
>
> > [!example] Reading a mode
> > 640 is 110 100 000 in binary, shown as `rw-r-----`.
> > The owner may read and write, the group may read, and others may do nothing.
> > Only the first class that matches is used. An owner with mode 040 cannot read the file, even as a member of its group.
>
> The superuser (user 0) passes these checks. A **setuid** program runs with its owner's rights, not the caller's. That is how an ordinary user can change a password in a protected file, and why any bug in such a program is serious.


## 44.4 Security policies and principles

> [!sec]- Read 44.4
> Who decides the rights? Under **discretionary access control** the owner of an object does, as in Unix. Under **mandatory access control** a system-wide policy does, and owners cannot override it. SELinux adds this to Linux. **Role-based access control** gives rights to jobs such as "nurse" or "payroll clerk" and assigns people to roles, which suits large organisations.
>
> The **Bell-LaPadula** model is the classic mandatory policy for secrecy. Subjects and objects have levels, such as public < secret < top secret, and two rules apply:
>
> - no read up: a subject may not read an object above its own level;
> - no write down: a subject may not write to an object below its own level.
>
> > [!example] Why no write down?
> > A user cleared for top secret runs a program that contains hidden hostile code.
> > Without the rule, the program could read a top secret file and copy it to a public one.
> > With the rule, whatever it has read can only flow to the same level or higher.
>
> Some principles guide design whatever the policy:
>
> - **Least privilege**: give each program only the rights it needs, for only as long as it needs them.
> - **Complete mediation**: check every access, not only the first.
> - **Fail-safe defaults**: refuse unless access has been granted.
> - **Economy of mechanism**: keep the security code small and simple.
>
> A **confused deputy** is a privileged program that is tricked into using its own rights for someone who lacks them. Checking the rights of the original caller, or passing capabilities along with the request, prevents this.


## 44.5 Virtual machines

> [!sec]- Read 44.5
> A **virtual machine monitor**, or hypervisor, gives each guest operating system the illusion of its own computer. **Type 1** hypervisors run directly on the hardware. **Type 2** hypervisors run as a program on an ordinary host system.
>
> The classic method is **trap and emulate**. The guest kernel runs with reduced privilege. Ordinary instructions run directly at full speed. When the guest executes a privileged instruction, it traps to the hypervisor, which carries out the effect on the guest's virtual state, such as its own virtual interrupt flag, and then resumes it.
>
> Popek and Goldberg gave the condition for this to work: every **sensitive instruction** (one that reads or changes privileged state) must also be a privileged one, so that it always traps. The original x86 broke this rule, since some sensitive instructions quietly behaved differently in user mode. Three remedies followed:
>
> - **Binary translation**: rewrite the troublesome guest kernel instructions while running.
> - **Paravirtualisation**: change the guest kernel to call the hypervisor directly.
> - **Hardware support** (Intel VT-x and AMD-V): a separate guest mode, in which the guest kernel runs normally and chosen events cause an exit to the hypervisor.
>
> > [!example] The cost of exits
> > A guest causes 20000 exits per second, and each costs 2 microseconds in total.
> > $20000 \times 2 \times 10^{-6} = 0.04$ s per second, so 4% of the processor is lost.
> > Handling I/O requests in batches cuts the number of exits.
>
> Virtual machines make it possible to run many lightly used servers on one computer, to copy a whole machine as a **snapshot**, and to move a running one to another host.


## 44.6 Virtualising memory

> [!sec]- Read 44.6
> A guest kernel manages what it believes is physical memory. So there are three kinds of address: guest virtual, guest physical and host physical. The guest's page tables map the first to the second. The hypervisor maps the second to the third.
>
> With **shadow page tables**, the hypervisor builds a combined table from guest virtual straight to host physical addresses, and the hardware uses that. A TLB miss costs no more than usual. But the hypervisor must notice every change the guest makes to its own tables, so workloads that change mappings often cause many exits.
>
> With **nested paging** (hardware support called EPT by Intel and NPT by AMD), the hardware walks both tables itself. The guest can change its tables freely with no exits. The price is a longer walk on a TLB miss.
>
> > [!example] The length of a nested walk
> > Both the guest and the host use 4-level tables.
> > Each of the 4 guest table entries is at a guest physical address, which needs a host walk of 4 references before the entry can be read: $4 \times (4 + 1) = 20$.
> > The final guest physical address needs one more host walk: 4.
> > The total is $20 + 4 = 24$ memory references, compared with 4 without virtualisation.
>
> In general the count is $(g+1)(h+1) - 1$ for $g$ guest levels and $h$ host levels. Large pages, which remove a level, and caches of partial walks reduce the cost.
>
> Memory can also be shared out flexibly. In **ballooning**, a driver inside the guest asks its own kernel for memory and hands those pages back to the hypervisor. The guest itself decides what to page out, and it knows best which pages matter.


## 44.7 Containers compared with virtual machines

> [!sec]- Read 44.7
> A **container** is not a small virtual machine. It is a group of ordinary processes on one shared kernel, with a restricted view of the system. On Linux, two main features create it:
>
> - **Namespaces** limit what a process can see: its own process numbers, file system mounts, network interfaces, host name and user numbers.
> - **Control groups** (cgroups) limit what it can use: processor time, memory, input and output.
>
> A container image packs an application with its libraries in layers. Unchanged layers are shared between containers, and a running container writes to its own thin layer on top.
>
> | | Virtual machine | Container |
> |---|---|---|
> | Kernel | Its own | Shared with the host |
> | Start-up | Seconds or longer | Often well under a second |
> | Memory overhead | A whole guest system | Little more than the processes |
> | Can run a different operating system | Yes | No, only programs for the host's kernel |
> | Isolation boundary | Hypervisor interface | System call interface |
>
> The last row is the main trade-off. A container shares the host's kernel, so one exploitable kernel bug can break the isolation of every container. The hypervisor's interface is much narrower. For code from strangers, cloud providers therefore often use virtual machines, sometimes very small ones that start in a fraction of a second. Many people combine the two and run containers inside virtual machines.
>
> Containers can be hardened: remove unneeded privileges, filter the system calls that are allowed, use a read-only file system, and never run the main process as the host's superuser.

## Key Terms

[[44 Definitions#Kernel mode|kernel mode]], [[44 Definitions#System call|system call]], [[44 Definitions#Trap|trap]], [[44 Definitions#Monolithic kernel|monolithic kernel]], [[44 Definitions#Microkernel|microkernel]], [[44 Definitions#Trusted computing base|trusted computing base]], [[44 Definitions#Access control list|access control list]], [[44 Definitions#Capability|capability]], [[44 Definitions#Least privilege|least privilege]], [[44 Definitions#Mandatory access control|mandatory access control]], [[44 Definitions#Hypervisor|hypervisor]], [[44 Definitions#Paravirtualisation|paravirtualisation]], [[44 Definitions#Nested paging|nested paging]], [[44 Definitions#Container|container]]

## Summary

Hardware modes let one trusted program control the machine, and the same idea, applied twice, lets a whole operating system run as a guest.

---
Worked problems are in [[44 Practice Questions]] and the chapter paper is [[44 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 44})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 44, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
