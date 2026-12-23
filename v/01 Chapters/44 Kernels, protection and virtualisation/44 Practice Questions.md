---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 44
page: "questions"
tags: ["oc/ch44", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 44"]]})
```

> [!tabs]
> [[44 Source Notes|Source]] [[44 Simple Notes|Simple]] [[44 Derivations|Proofs]] [[44 Flashcards|Flashcards]] **Questions** [[44 Exam Paper|Paper]] [[44 Definitions|Defs]] [[44 Equations|Eqns]] [[43 Practice Questions|◀ 43]] [[45 Practice Questions|45 ▶]]

# 44 · Practice Questions

> [!lede]
> 28 questions for chapter 44

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 12 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 44})
```

> [!list]- Show all 28 questions as one long list (for searching or printing)
> ### Question 44-1
> Describe the events when a program makes a system call. [4]
>
> > [!mine]- Mark scheme
> > - the program puts the call number and arguments in agreed registers and executes a trap instruction ✓
> > - the hardware switches to kernel mode, saves state and jumps to the kernel's handler ✓
> > - the kernel checks the arguments and does the work ✓
> > - the kernel returns to user mode and the program continues after the call ✓
>
>
> ### Question 44-2
> Compare monolithic kernels and microkernels. [4]
>
> > [!mine]- Mark scheme
> > - a monolithic kernel runs most services in kernel mode ✓
> > - a microkernel runs most services as user processes that pass messages ✓
> > - monolithic kernels have less overhead, because parts call each other directly ✓
> > - in a microkernel a failed service can be isolated and restarted ✓
>
>
> ### Question 44-3
> Compare access control lists with capabilities. [3]
>
> > [!mine]- Mark scheme
> > - an ACL is stored with the object, and a capability is held by the subject ✓
> > - an ACL makes it easy to see and remove access to one object ✓
> > - a capability makes it easy to pass on a right and to run with few rights ✓
>
>
> ### Question 44-4
> State two differences between a virtual machine and a container. [2]
>
> > [!mine]- Mark scheme
> > - a virtual machine has its own kernel, while a container shares the host's ✓
> > - a container starts faster or uses less memory, while a virtual machine has stronger isolation ✓
>
>
> ### Question 44-5
> Why does the kernel, and not the program, choose the address of a system call handler? [3]
>
> > [!mine]- Model answer
> > If a program could pick the address, it could jump into the middle of kernel code and skip the security checks.
>
>
> ### Question 44-6
> Why must the kernel check pointers passed by a program? [3]
>
> > [!mine]- Model answer
> > The kernel can access all memory, so a bad pointer could make it read or overwrite memory that the program itself may not touch.
>
>
> ### Question 44-7
> Why is a driver bug more dangerous in a monolithic kernel? [3]
>
> > [!mine]- Model answer
> > The driver shares the kernel's address space and privilege, so a fault can corrupt anything. In a microkernel the driver is a separate process that can be restarted.
>
>
> ### Question 44-8
> Why was the original x86 hard to virtualise? [2]
>
> > [!mine]- Model answer
> > Some sensitive instructions did not trap in user mode, so the hypervisor had no chance to emulate them.
>
>
> ### Question 44-9
> Why do containers start faster than virtual machines? [2]
>
> > [!mine]- Model answer
> > They are ordinary processes on a kernel that is already running, so there is no guest operating system to boot.
>
>
> ### Question 44-10
> True or false? A system call is as cheap as an ordinary function call. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It changes the processor mode, saves state and disturbs caches.
>
>
> ### Question 44-11
> True or false? Loadable modules make Linux a microkernel. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Modules run in kernel mode with full privilege.
>
>
> ### Question 44-12
> True or false? In Unix, an owner with no read bit can still read the file through the group bits. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Only the first matching class is checked, and the owner class matches first.
>
>
> ### Question 44-13
> True or false? An open file descriptor behaves like a capability. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It names an object with certain rights, and holding it is enough to use it.
>
>
> ### Question 44-14
> True or false? A container can run a program built for a different operating system's kernel. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It shares the host's kernel, so it needs a matching system call interface.
>
>
> ### Question 44-15
> True or false? With shadow page tables, a TLB miss walks only one set of tables. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The shadow table maps guest virtual addresses straight to host physical ones.
>
>
> ### Question 44-16
> True or false? No write down stops secret information from leaking to lower levels. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** A subject cannot copy what it has read into a less secret object.
>
>
> ### Question 44-17
> A file has the octal mode 765. Write the mode as nine binary digits (owner, group, others). [2]
>
> > [!mine]- Worked answer
> > 7 is 111.
> > 6 is 110.
> > 5 is 101.
> > Mode: 111110101.
> > **Answer: $\texttt{111110101}$**
>
>
> ### Question 44-18
> A file has mode 516, and its group is admin. Can ben, who owns the file and is in group admin, read it? Only the first matching class (owner, group, others) is checked, and nobody is the superuser. Answer yes or no. [2]
>
> > [!mine]- Worked answer
> > The first matching class is owner.
> > The digit is 5, which is r-x.
> > The read bit is set, so the answer is yes.
> > **Answer: $\text{yes}$**
>
>
> ### Question 44-19
> A program creates a directory asking for mode 777, and its umask is 023. Every bit set in the umask is cleared from the mode. What mode does the directory get, as three octal digits? [2]
>
> > [!mine]- Worked answer
> > Requested: 111111111.
> > Umask: 000010011. Clear these bits.
> > Result: 111101100, which is 754.
> > **Answer: $\texttt{754}$**
>
>
> ### Question 44-20
> A guest uses 3-level page tables and the host uses 2-level nested page tables. With no caching of any kind, how many memory references does one address translation need? [3]
>
> > [!mine]- Worked answer
> > Each guest level needs a host walk (2) and then a read of the entry (1): 3 × 3 = 9.
> > The final guest physical address needs another host walk: 2.
> > Total: 9 + 2 = 11.
> > **Answer: $11$**
>
>
> ### Question 44-21
> A server handles 50000 system calls per second, and each costs 1 microseconds of overhead. Batching cuts their number to one fifth. What percentage of one core is then lost? [2]
>
> > [!mine]- Worked answer
> > Before: 50000 × 1 = 50000 microseconds per second, or 5%.
> > After: 5 / 5 = 1%.
> > **Answer: $1$**
>
>
> ### Question 44-22
> A file's permissions are shown as `r-xrw---x` (owner, group, others). What is the mode as three octal digits? [2]
>
> > [!mine]- Worked answer
> > Use r = 4, w = 2 and x = 1.
> > Owner: r-x = 5.
> > Group: rw- = 6.
> > Others: --x = 1.
> > Mode: 561.
> > **Answer: $\texttt{561}$**
>
>
> ### Question 44-23
> A file has mode 764, and its group is admin. Can dee, who is not the owner but is in group admin, read it? Only the first matching class (owner, group, others) is checked, and nobody is the superuser. Answer yes or no. [2]
>
> > [!mine]- Worked answer
> > The first matching class is group.
> > The digit is 6, which is rw-.
> > The read bit is set, so the answer is yes.
> > **Answer: $\text{yes}$**
>
>
> ### Question 44-24
> A program creates a directory asking for mode 777, and its umask is 002. Every bit set in the umask is cleared from the mode. What mode does the directory get, as three octal digits? [2]
>
> > [!mine]- Worked answer
> > Requested: 111111111.
> > Umask: 000000010. Clear these bits.
> > Result: 111111101, which is 775.
> > **Answer: $\texttt{775}$**
>
>
> ### Question 44-25
> A guest uses 5-level page tables and the host uses 4-level nested page tables. With no caching of any kind, how many memory references does one address translation need? [3]
>
> > [!mine]- Worked answer
> > Each guest level needs a host walk (4) and then a read of the entry (1): 5 × 5 = 25.
> > The final guest physical address needs another host walk: 4.
> > Total: 25 + 4 = 29.
> > **Answer: $29$**
>
>
> ### Question 44-26
> A server handles 20000 system calls per second, and each costs 0.2 microseconds of overhead. What percentage of one core is lost? [2]
>
> > [!mine]- Worked answer
> > Time per second: 20000 × 0.2 = 4000 microseconds.
> > One second is 1000000 microseconds, so the share is 0.4%.
> > **Answer: $0.4$**
>
>
> ### Question 44-27
> A file has the octal mode 754. Write the mode as nine binary digits (owner, group, others). [2]
>
> > [!mine]- Worked answer
> > 7 is 111.
> > 5 is 101.
> > 4 is 100.
> > Mode: 111101100.
> > **Answer: $\texttt{111101100}$**
>
>
> ### Question 44-28
> A file has mode 500, and its group is dev. Can ben, who is not the owner and is only in group staff, write it? Only the first matching class (owner, group, others) is checked, and nobody is the superuser. Answer yes or no. [2]
>
> > [!mine]- Worked answer
> > The first matching class is others.
> > The digit is 0, which is ---.
> > The write bit is not set, so the answer is no.
> > **Answer: $\text{no}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
