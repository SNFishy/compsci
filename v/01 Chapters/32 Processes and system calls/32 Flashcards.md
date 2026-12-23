---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 32
page: "flashcards"
tags: ["oc/ch32", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 32"]]})
```

> [!tabs]
> [[32 Source Notes|Source]] [[32 Simple Notes|Simple]] [[32 Derivations|Proofs]] **Flashcards** [[32 Practice Questions|Questions]] [[32 Exam Paper|Paper]] [[32 Definitions|Defs]] [[32 Equations|Eqns]] [[31 Flashcards|◀ 31]] [[33 Flashcards|33 ▶]]

# 32 · Flashcards

> [!lede]
> 81 flashcards for chapter 32. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch32/definitions
Define: Process::A running program together with its memory, registers, open files and other state.
Define: Address space::The set of memory addresses that a process can use, holding its code, data, heap and stack.
Define: Process control block::The kernel's record of a process, including its PID, state, saved registers and open files.
Define: User mode::The CPU mode used by ordinary programs, in which privileged instructions are not allowed.
Define: Kernel mode::The CPU mode in which all instructions are allowed, used only by the operating system kernel.
Define: System call::A controlled request from a program to the kernel for a service.
Define: Trap::A switch from user mode to kernel mode at a fixed entry point, caused by a special instruction or an error.
Define: File descriptor::A small integer that identifies one of a process's open files.
Define: Copy-on-write::Sharing memory pages after a fork and copying a page only when one process writes to it.
Define: Context switch::Saving the state of one process and loading the state of another so that the CPU can run it.
Define: Zombie::A process that has ended but whose exit status has not yet been collected by its parent.
Define: Orphan::A process whose parent has ended before it.
Define: Signal::A numbered message sent to a process to tell it about an event.
Define: Pre-emption::Taking the CPU away from a running process without its agreement.

## Name the term
#flashcards/oc/ch32/terms
Which term means: A running program together with its memory, registers, open files and other state.::Process
Which term means: The set of memory addresses that a process can use, holding its code, data, heap and stack.::Address space
Which term means: The kernel's record of a process, including its PID, state, saved registers and open files.::Process control block
Which term means: The CPU mode used by ordinary programs, in which privileged instructions are not allowed.::User mode
Which term means: The CPU mode in which all instructions are allowed, used only by the operating system kernel.::Kernel mode
Which term means: A controlled request from a program to the kernel for a service.::System call
Which term means: A switch from user mode to kernel mode at a fixed entry point, caused by a special instruction or an error.::Trap
Which term means: A small integer that identifies one of a process's open files.::File descriptor
Which term means: Sharing memory pages after a fork and copying a page only when one process writes to it.::Copy-on-write
Which term means: Saving the state of one process and loading the state of another so that the CPU can run it.::Context switch
Which term means: A process that has ended but whose exit status has not yet been collected by its parent.::Zombie
Which term means: A process whose parent has ended before it.::Orphan
Which term means: A numbered message sent to a process to tell it about an event.::Signal
Which term means: Taking the CPU away from a running process without its agreement.::Pre-emption

## Equations
#flashcards/oc/ch32/equations
State the formula for: Processes after repeated forks::$P = 2^{n}$
In $P = 2^{n}$, what does each symbol mean?::$P$ = total number of processes, $n$ = number of fork calls that every process executes in a row
When do you use: Processes after repeated forks?::Use when no process exits or branches between the calls. The number of new processes is $2^n - 1$.
State the formula for: Context switch overhead::$L = \frac{s}{q+s}$
In $L = \frac{s}{q+s}$, what does each symbol mean?::$L$ = fraction of time lost, $s$ = time for one context switch, $q$ = length of the time slice
When do you use: Context switch overhead?::Use when every time slice is fully used and followed by one switch.
State the formula for: Cost of system calls in file reading::$N = \left\lceil \frac{B}{b} \right\rceil$
In $N = \left\lceil \frac{B}{b} \right\rceil$, what does each symbol mean?::$N$ = number of read calls, $B$ = number of bytes wanted, $b$ = buffer size in bytes
When do you use: Cost of system calls in file reading?::Use for showing why a larger buffer reduces overhead: the total cost of the calls is $N$ times the cost of one.

## Key facts
#flashcards/oc/ch32/facts
What does fork return in the child?::0.
What does fork return in the parent?::The PID of the new child.
What happens to the calling program when exec succeeds?::It is replaced by the new program, so the call never returns.
What does wait do?::It blocks the parent until a child ends and then returns the child's PID and exit status.
What is a zombie process?::One that has ended but whose exit status has not been collected.
Which file descriptors are standard input, output and error?::0, 1 and 2.
What makes a running process become blocked?::It asks for something that is not ready, such as input from a disk or a child's exit.
How does the kernel regain control from a program in an endless loop?::A timer interrupt forces a switch into the kernel.
Which signal cannot be caught or ignored?::SIGKILL (and also SIGSTOP).
What must be saved in a context switch?::The registers, including the program counter and stack pointer, of the process that stops.
Which method of communication between processes is the fastest for large data?::Shared memory.

## Explain why
#flashcards/oc/ch32/why
Why can a program not simply jump to any address in the kernel?::It could then skip the security checks. A trap always enters at an address fixed by the kernel, and the program supplies only a call number.
Why are fork and exec separate calls?::The child can change its environment between them, for example by redirecting its output, before the new program starts.
Why does copy-on-write make fork fast?::The pages are shared at first, so only the page tables are copied. A page is copied only if somebody writes to it, and exec often makes most copies unnecessary.
Why do zombies exist?::The kernel must keep the exit status until the parent asks for it with wait.
Why should SIGTERM be tried before SIGKILL?::A program can catch SIGTERM and save its data or remove temporary files. SIGKILL ends it at once with no clean-up.

## True or false
#flashcards/oc/ch32/truefalse
True or false: Two processes that run the same program share their global variables.::False. Each has its own address space, so the variables are separate.
True or false: A system call switches the CPU into kernel mode.::True. The trap instruction does this and jumps to the kernel's entry point.
True or false: After a fork the parent always runs before the child.::False. The scheduler decides, and the order can change between runs.
True or false: A zombie process uses a lot of memory.::False. Its memory is released when it ends. Only a small table entry remains.
True or false: exec creates a new process.::False. It replaces the program in the current process. Only fork makes a new process.
True or false: A process that is waiting for a key press is in the blocked state.::True. It cannot continue until the event happens, so it is not given the CPU.
True or false: Every system call causes a context switch to another process.::False. Many calls return straight to the same process. A mode switch is cheaper than a context switch.

## Quick questions
#flashcards/oc/ch32/mcq
A program calls fork() twice in a row. How many processes exist afterwards, counting the original?::4 (Every process executes the next call, so the number doubles each time.)
What does the child see as the return value of fork?::0 (The child can find its own PID with getpid and its parent's with getppid.)
Which event moves a process from blocked to ready?::The input it was waiting for arrives (The scheduler picks only ready processes, and the other two events happen to a running process.)
x is 5 before a fork. The child sets x to 9 and exits, and the parent waits and prints x. What is printed?::5 (The child changed its own copy of the variable.)
What happens to a process's PID when it calls exec successfully?::It stays the same (exec replaces the program, not the process.)
Which instruction would be privileged?::Turning off interrupts (A program that could turn off interrupts could keep the CPU for ever.)
What does a program receive when it calls read on a closed descriptor in Python?::An OSError exception (The kernel returns an error code, which Python turns into an exception.)
A shell runs a command without waiting for it. What is this used for?::Running a background job (In the foreground the shell waits. For a background job it returns to the prompt at once.)

## Cause and effect
#flashcards/oc/ch32/cause
What does this lead to: A running process asks for data that is not ready?::It becomes blocked and another process runs
What does this lead to: The timer interrupt arrives at the end of a time slice?::The running process is moved back to ready
What does this lead to: A child ends and its parent never waits?::The child stays as a zombie until the parent ends or waits
What does this lead to: A process writes to a page shared by copy-on-write?::The kernel makes a private copy of that page
What does this lead to: A program uses an invalid memory address?::The kernel sends it SIGSEGV, which normally ends it
What does this lead to: The time slice is made very short?::More of the CPU's time is lost to context switches

## Common mistakes
#flashcards/oc/ch32/mistakes
What is wrong with: "fork starts a new program."::It makes a copy of the current process. A new program is started with exec.
What is wrong with: "A blocked process starts running as soon as its data arrives."::It becomes ready and must wait to be chosen by the scheduler.
What is wrong with: "The parent and child share memory after a fork, so a change in one is seen in the other."::Copy-on-write shares pages only until one side writes. After that, each has its own copy.
What is wrong with: "The kernel is a process that runs all the time in the background."::The kernel is code that runs when it is entered by a system call, an interrupt or an error.
What is wrong with: "The command kill always ends a process."::It sends a signal. What happens depends on the signal and on the process's handlers.

## Sequences
#flashcards/oc/ch32/order
Put in order: Making a system call::The program puts the call number and arguments in registers → It executes the trap instruction → The hardware switches to kernel mode and enters the trap handler → The kernel checks the arguments and does the work → The kernel returns from the trap to user mode → The program continues with the result
Put in order: Life of a process that reads a file::The process is created and becomes ready → The scheduler gives it the CPU → It asks for data and becomes blocked → The data arrives and it becomes ready → It is given the CPU again → It exits and its parent collects the exit code

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
