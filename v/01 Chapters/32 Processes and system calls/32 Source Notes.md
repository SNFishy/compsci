---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 32
page: "source"
tags: ["oc/ch32", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 32"]]})
```

> [!tabs]
> **Source** [[32 Simple Notes|Simple]] [[32 Derivations|Proofs]] [[32 Flashcards|Flashcards]] [[32 Practice Questions|Questions]] [[32 Exam Paper|Paper]] [[32 Definitions|Defs]] [[32 Equations|Eqns]] [[31 Source Notes|◀ 31]] [[33 Source Notes|33 ▶]]

# 32 · Processes and system calls

> [!lede]
> The full notes for chapter 32, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 32 · Source Notes
> Written for this site from read alongside *Operating Systems: Three Easy Pieces* (Arpaci-Dusseau) and *Dive Into Systems* (Matthews, Newhall, Webb), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 32, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 32})
```

## Contents
[[#32.1 What a process is|32.1]] · [[#32.2 User mode, kernel mode and system calls|32.2]] · [[#32.3 Creating processes with fork|32.3]] · [[#32.4 Exec, wait and the shell|32.4]] · [[#32.5 Process states and context switches|32.5]] · [[#32.6 Signals and communication between processes|32.6]]

## 32.1 What a process is

> [!sec]- Read 32.1
> A **process** is a program that is running. The program is a file on disk that does nothing by itself. The process is that program plus everything needed to run it: its memory, the values in the registers, its open files and its identity. Running the same program twice makes two separate processes.
>
> The memory of a process is its **address space**. It contains the code, the global data, the heap and the stack. Each process has its own, so the same address in two processes normally refers to different physical memory, and one process cannot read or damage another.
>
> The kernel keeps a record for each process, often called the **process control block** (PCB). It stores:
>
> - the process identifier (**PID**) and the PID of the parent;
> - the state of the process and information for the scheduler;
> - the saved registers, including the program counter, while it is not running;
> - its memory map, open files, user identity and pending signals.
>
> With one CPU core only one process runs at a time. The kernel switches between them many times per second, which gives the illusion that each has its own CPU. This is called time sharing. It is an example of two ideas that belong apart: the **mechanism** is how to switch, and the **policy** is which process should run next. This chapter covers the mechanism, and chapter 33 covers the policy.


## 32.2 User mode, kernel mode and system calls

> [!sec]- Read 32.2
> If programs could use the hardware directly, one faulty program could wipe the disk. The CPU therefore has at least two modes. In **user mode**, privileged instructions are forbidden: a program cannot talk to devices, change the memory map or turn off interrupts. In **kernel mode** everything is allowed. Only the kernel runs in this mode.
>
> A **system call** is a controlled request from a program to the kernel, for example to open a file or create a process. It works like this:
>
> 1. The program puts the call number and arguments in agreed registers.
> 2. It executes a special **trap instruction** (`ecall` on RISC-V, `syscall` on 64-bit x86).
> 3. The hardware switches to kernel mode, saves the program counter and jumps to an address that the kernel fixed at boot.
> 4. The kernel checks the number and the arguments, and does the work.
> 5. A return-from-trap instruction restores user mode and the program continues.
>
> The program cannot choose where to enter the kernel. It can only give a number, which the kernel looks up in a table. This is what keeps the entry safe.
>
> Python's `os` module offers thin wrappers around these calls. An error becomes an exception.
>
> ```python
> import os
> r, w = os.pipe()                 # system call: make a pipe
> print(os.write(w, b"hello"))     # system call: returns the bytes written
> print(os.read(r, 100))           # system call: returns the bytes read
> os.close(r); os.close(w)
> try:
>     os.read(r, 1)
> except OSError as e:
>     print(e.strerror)
> # 5
> # b'hello'
> # Bad file descriptor
> ```
>
> A small integer such as `r` is a **file descriptor**. It is an index into the process's table of open files. By custom 0 is standard input, 1 is standard output and 2 is standard error. A system call costs far more than a function call, so programs use buffers to make fewer of them.


## 32.3 Creating processes with fork

> [!sec]- Read 32.3
> On Unix-like systems a new process is made by the system call **fork**. It creates a copy of the calling process. The original is the parent and the copy is the child. Both continue from the point where `fork` returns, but with different return values: the parent receives the child's PID, and the child receives 0.
>
> ```python
> import os
> x = 10
> pid = os.fork()
> if pid == 0:                 # child
>     x += 5                   # changes the child's own copy
>     os._exit(x)              # end the child with exit code 15
> _, status = os.waitpid(pid, 0)
> print(x, os.waitstatus_to_exitcode(status))     # 10 15
> ```
>
> The parent's `x` is still 10, because the address space was copied. To avoid copying everything at once, real systems use **copy-on-write**: parent and child share the same physical pages, marked read-only, and a page is copied only when one of them writes to it. Open files are inherited, so both processes can use the same descriptors.
>
> After a fork there is no fixed order between the two processes. The scheduler decides who runs first, and it can differ from run to run, unless the parent waits.
>
> > [!example] How many processes?
> > A program runs `os.fork()` three times in a row, and nobody exits.
> > After the first call there are 2 processes, and both continue.
> > Both run the second call, so there are 4.
> > All 4 run the third call, so there are $2^3 = 8$ processes, of which 7 are new.
> > If the program then prints one line, 8 lines appear, in an order that cannot be predicted.
>
> (`os.fork` exists on Linux and macOS, but not on Windows, where a different call creates a process directly from a program file.)


## 32.4 Exec, wait and the shell

> [!sec]- Read 32.4
> Usually we want to run a different program. The **exec** family of calls replaces the program inside the current process: new code, new heap, new stack. The PID and the open files stay the same. If it succeeds, `exec` never returns, because the code that called it is gone.
>
> The **wait** call blocks the parent until a child ends and returns the child's PID and exit status. By custom an **exit code** of 0 means success. Together, fork, exec and wait are how a shell runs a command.
>
> Why use two calls and not one? The gap between `fork` and `exec` lets the child change its own environment first. To run `echo hi > file`, the shell's child opens the file, makes it descriptor 1, and then calls `exec`. The program `echo` just writes to descriptor 1 and does not know about the file. Pipes work in the same way.
>
> ```python
> import os
> r, w = os.pipe()
> pid = os.fork()
> if pid == 0:
>     os.dup2(w, 1)                       # standard output is now the pipe
>     os.close(r); os.close(w)
>     os.execvp("echo", ["echo", "hi"])   # does not return
> os.close(w)
> data = os.read(r, 100)
> os.close(r)
> os.waitpid(pid, 0)
> print(data)                             # b'hi\n'
> ```
>
> The parent closes its copy of the write end. A reader sees end-of-file only when every copy of the write end is closed, so forgetting this is a classic cause of programs that hang.
>
> A process that has ended but has not been waited for is a **zombie**. It keeps only its table entry, which holds the exit status. If the parent ends first, the child becomes an **orphan** and is adopted by another process, usually the init process with PID 1, which waits for it.


## 32.5 Process states and context switches

> [!sec]- Read 32.5
> A process moves between a few **process states**.
>
> | From | To | Reason |
> |---|---|---|
> | new | ready | the process has been created |
> | ready | running | the scheduler picks it (dispatch) |
> | running | ready | its time slice is over (pre-emption) |
> | running | blocked | it waits for something, such as input or a child |
> | blocked | ready | the event has happened |
> | running | terminated | it exits or is killed |
>
> A blocked process never goes straight to running. It becomes ready and must be chosen by the scheduler. A process that is ready lacks only the CPU, while a blocked process could not use the CPU even if it had it.
>
> How does the kernel get the CPU back from a program that never makes a system call? A hardware timer sends an interrupt many times per second. The interrupt switches to kernel mode, and the kernel may then decide to run something else. This is **pre-emptive multitasking**.
>
> A **context switch** saves the registers of the current process in its PCB, restores those of the next process and switches to its address space. This takes in the region of a microsecond. The hidden cost can be larger: the caches and the TLB (chapter 34) are full of the old process's data, so the new process runs slowly at first.
>
> > [!example] The cost of switching
> > A context switch costs 5 microseconds and the time slice is 1 millisecond, which is 1000 microseconds.
> > The fraction of time lost is $5/(1000+5)$, about 0.5%.
> > With a time slice of 20 microseconds the loss would be $5/25 = 20\%$.
> > Shorter slices feel more responsive but waste more time.


## 32.6 Signals and communication between processes

> [!sec]- Read 32.6
> A **signal** is a short message from the kernel or from another process. It carries only a number. When it arrives, the process stops what it is doing and takes one of three actions: the default (often to terminate), ignore it, or run a **signal handler** that the program has installed.
>
> | Signal | Typical cause | Default |
> |---|---|---|
> | SIGINT | Ctrl+C at the terminal | terminate |
> | SIGTERM | a polite request to stop | terminate |
> | SIGKILL | forced stop | terminate, cannot be caught or ignored |
> | SIGSEGV | access to an invalid memory address | terminate |
> | SIGCHLD | a child has stopped or ended | ignore |
>
> ```python
> import os, signal
> log = []
> signal.signal(signal.SIGUSR1, lambda number, frame: log.append("caught"))
> os.kill(os.getpid(), signal.SIGUSR1)      # send a signal to ourselves
> print(log)                                # ['caught']
> ```
>
> Despite its name, `kill` sends any signal. SIGTERM should be tried before SIGKILL, because a handler can then save data and clean up. A handler may run between almost any two steps of the main program, so it should do very little, such as setting a flag.
>
> Processes are isolated, so sharing data needs **inter-process communication** (IPC). A pipe is a one-way stream of bytes between related processes. A socket works between machines as well. **Shared memory** maps the same physical pages into two address spaces. It is the fastest method, because no kernel copying is needed, but the processes must then synchronise their access (chapter 35).

## Key Terms

[[32 Definitions#Process|process]], [[32 Definitions#Address space|address space]], [[32 Definitions#Process control block|process control block]], [[32 Definitions#User mode|user mode]], [[32 Definitions#Kernel mode|kernel mode]], [[32 Definitions#System call|system call]], [[32 Definitions#Trap|trap]], [[32 Definitions#File descriptor|file descriptor]], [[32 Definitions#Copy-on-write|copy-on-write]], [[32 Definitions#Context switch|context switch]], [[32 Definitions#Zombie|zombie]], [[32 Definitions#Orphan|orphan]], [[32 Definitions#Signal|signal]], [[32 Definitions#Pre-emption|pre-emption]]

## Summary

The kernel gives each running program its own protected world, and system calls are the only way out of it.

---
Worked problems are in [[32 Practice Questions]] and the chapter paper is [[32 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 32})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 32, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
