---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 32
page: "questions"
tags: ["oc/ch32", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 32"]]})
```

> [!tabs]
> [[32 Source Notes|Source]] [[32 Simple Notes|Simple]] [[32 Derivations|Proofs]] [[32 Flashcards|Flashcards]] **Questions** [[32 Exam Paper|Paper]] [[32 Definitions|Defs]] [[32 Equations|Eqns]] [[31 Practice Questions|◀ 31]] [[33 Practice Questions|33 ▶]]

# 32 · Practice Questions

> [!lede]
> 30 questions for chapter 32

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 32})
```

> [!list]- Show all 30 questions as one long list (for searching or printing)
> ### Question 32-1
> Describe how a shell uses fork, exec and wait to run a command. [4]
>
> > [!mine]- Mark scheme
> > - The shell calls fork to create a child process ✓
> > - The child may redirect its input or output ✓
> > - The child calls exec to replace itself with the command's program ✓
> > - The shell calls wait until the child ends and collects its exit code ✓
>
>
> ### Question 32-2
> Explain the difference between a process and a program. [2]
>
> > [!mine]- Mark scheme
> > - A program is a passive file of instructions stored on disk ✓
> > - A process is a running instance of a program with its own memory, registers and open files ✓
>
>
> ### Question 32-3
> State what happens in a context switch and explain why it has a cost. [4]
>
> > [!mine]- Mark scheme
> > - The registers of the current process are saved in its process control block ✓
> > - The registers of the next process are restored and its address space is selected ✓
> > - No useful work is done during the switch ✓
> > - The new process starts with caches and a TLB that do not hold its data ✓
>
>
> ### Question 32-4
> Compare a pipe and shared memory as ways for two processes to communicate. [3]
>
> > [!mine]- Mark scheme
> > - A pipe is a one-way stream of bytes handled by the kernel ✓
> > - Shared memory maps the same physical memory into both processes, so it is faster ✓
> > - Shared memory needs explicit synchronisation, while a pipe makes the reader wait when it is empty ✓
>
>
> ### Question 32-5
> Why can a program not simply jump to any address in the kernel? [3]
>
> > [!mine]- Model answer
> > It could then skip the security checks. A trap always enters at an address fixed by the kernel, and the program supplies only a call number.
>
>
> ### Question 32-6
> Why are fork and exec separate calls? [2]
>
> > [!mine]- Model answer
> > The child can change its environment between them, for example by redirecting its output, before the new program starts.
>
>
> ### Question 32-7
> Why does copy-on-write make fork fast? [2]
>
> > [!mine]- Model answer
> > The pages are shared at first, so only the page tables are copied. A page is copied only if somebody writes to it, and exec often makes most copies unnecessary.
>
>
> ### Question 32-8
> Why do zombies exist? [2]
>
> > [!mine]- Model answer
> > The kernel must keep the exit status until the parent asks for it with wait.
>
>
> ### Question 32-9
> Why should SIGTERM be tried before SIGKILL? [2]
>
> > [!mine]- Model answer
> > A program can catch SIGTERM and save its data or remove temporary files. SIGKILL ends it at once with no clean-up.
>
>
> ### Question 32-10
> True or false? Two processes that run the same program share their global variables. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Each has its own address space, so the variables are separate.
>
>
> ### Question 32-11
> True or false? A system call switches the CPU into kernel mode. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The trap instruction does this and jumps to the kernel's entry point.
>
>
> ### Question 32-12
> True or false? After a fork the parent always runs before the child. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The scheduler decides, and the order can change between runs.
>
>
> ### Question 32-13
> True or false? A zombie process uses a lot of memory. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Its memory is released when it ends. Only a small table entry remains.
>
>
> ### Question 32-14
> True or false? exec creates a new process. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It replaces the program in the current process. Only fork makes a new process.
>
>
> ### Question 32-15
> True or false? A process that is waiting for a key press is in the blocked state. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It cannot continue until the event happens, so it is not given the CPU.
>
>
> ### Question 32-16
> True or false? Every system call causes a context switch to another process. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Many calls return straight to the same process. A mode switch is cheaper than a context switch.
>
>
> ### Question 32-17
>
> ```python
> import os
> for i in range(4):
>     if os.fork() != 0:
>         break
> print('x')
> ```
> All calls to fork succeed. How many times is x printed? [3]
>
> > [!mine]- Worked answer
> > Count the processes that reach the print.
> > Only the child goes on to the next fork, so each of the 4 forks adds one process: 4 + 1 = 5.
> > **Answer: $5$**
>
>
> ### Question 32-18
>
> ```python
> import os
> x = 19
> pid = os.fork()
> if pid == 0:
>     x = x + 3
> else:
>     os.wait()
>     x = x + 2
> x = x + 8
> print(x)
> ```
> The fork succeeds. Give the two numbers in the order in which they appear on the screen, separated by a comma. [3]
>
> > [!mine]- Worked answer
> > After the fork each process has its own copy of x.
> > The child calculates 19 + 3 + 8 = 30.
> > The parent waits for the child to end and then calculates 19 + 2 + 8 = 29.
> > The output is 30, then 29.
> > **Answer: $\texttt{30,\ 29}$**
>
>
> ### Question 32-19
> A system makes 500 context switches per second, and each takes 4 microseconds. How many milliseconds of each second are spent on switching? [2]
>
> > [!mine]- Worked answer
> > 500 x 4 = 2000 microseconds per second.
> > This is 2000 / 1000 = 2 ms.
> > **Answer: $2\text{ ms}$**
>
>
> ### Question 32-20
> A program copies 83148 bytes from a file with read system calls that each return up to 64 bytes, and each call fills the buffer except possibly the last. How many of these calls return data? [2]
>
> > [!mine]- Worked answer
> > Divide: 83148 / 64 = 1299.188.
> > Round up to a whole number of calls: 1300.
> > **Answer: $1{,}300$**
>
>
> ### Question 32-21
> A program writes 10000 records. Each write system call has an overhead of 150 ns. With buffering, one call writes 20 records. How many milliseconds of overhead does buffering save? [3]
>
> > [!mine]- Worked answer
> > Without buffering: 10000 x 150 ns = 1.5 ms.
> > With buffering there are 500 calls (counted as an average), which cost 0.075 ms.
> > The saving is 1.425 ms.
> > **Answer: $1.425\text{ ms}$**
>
>
> ### Question 32-22
>
> ```python
> import os
> total = 0
> for i in range(4):
>     if os.fork() == 0:
>         os._exit(i * 3 + 1)
> for i in range(4):
>     pid, status = os.wait()
>     total += os.waitstatus_to_exitcode(status)
> print(total)
> ```
> All the forks succeed. What does the program print? [3]
>
> > [!mine]- Worked answer
> > Each child leaves the loop at once by exiting, so only the parent goes on forking.
> > The exit codes are 1, 4, 7, 10.
> > The parent collects each code once, in any order.
> > The sum is 22.
> > **Answer: $22$**
>
>
> ### Question 32-23
>
> ```python
> import os
> for i in range(2):
>     if os.fork() == 0:
>         break
> print('x')
> ```
> All calls to fork succeed. How many times is x printed? [3]
>
> > [!mine]- Worked answer
> > Count the processes that reach the print.
> > Only the original process goes on to the next fork, so 2 children are made: 2 + 1 = 3.
> > **Answer: $3$**
>
>
> ### Question 32-24
>
> ```python
> import os
> x = 15
> pid = os.fork()
> if pid == 0:
>     x = x * 2
> else:
>     os.wait()
>     x = x + 4
> x = x + 9
> print(x)
> ```
> The fork succeeds. Give the two numbers in the order in which they appear on the screen, separated by a comma. [3]
>
> > [!mine]- Worked answer
> > After the fork each process has its own copy of x.
> > The child calculates 15 * 2 + 9 = 39.
> > The parent waits for the child to end and then calculates 15 + 4 + 9 = 28.
> > The output is 39, then 28.
> > **Answer: $\texttt{39,\ 28}$**
>
>
> ### Question 32-25
> A system makes 8000 context switches per second, and each takes 3 microseconds. How many milliseconds of each second are spent on switching? [2]
>
> > [!mine]- Worked answer
> > 8000 x 3 = 24000 microseconds per second.
> > This is 24000 / 1000 = 24 ms.
> > **Answer: $24\text{ ms}$**
>
>
> ### Question 32-26
> A program copies 786676 bytes from a file with read system calls that each return up to 8192 bytes, and each call fills the buffer except possibly the last. How many of these calls return data? [2]
>
> > [!mine]- Worked answer
> > Divide: 786676 / 8192 = 96.02979.
> > Round up to a whole number of calls: 97.
> > **Answer: $97$**
>
>
> ### Question 32-27
> A program writes 56000 records. Each write system call has an overhead of 300 ns. With buffering, one call writes 100 records. How many milliseconds of overhead does buffering save? [3]
>
> > [!mine]- Worked answer
> > Without buffering: 56000 x 300 ns = 16.8 ms.
> > With buffering there are 560 calls (counted as an average), which cost 0.168 ms.
> > The saving is 16.63 ms.
> > **Answer: $16.63\text{ ms}$**
>
>
> ### Question 32-28
>
> ```python
> import os
> total = 0
> for i in range(4):
>     if os.fork() == 0:
>         os._exit(i * 2 + 6)
> for i in range(4):
>     pid, status = os.wait()
>     total += os.waitstatus_to_exitcode(status)
> print(total)
> ```
> All the forks succeed. What does the program print? [3]
>
> > [!mine]- Worked answer
> > Each child leaves the loop at once by exiting, so only the parent goes on forking.
> > The exit codes are 6, 8, 10, 12.
> > The parent collects each code once, in any order.
> > The sum is 36.
> > **Answer: $36$**
>
>
> ### Question 32-29
>
> ```python
> import os
> for i in range(3):
>     if os.fork() == 0:
>         break
> print('x')
> ```
> All calls to fork succeed. How many times is x printed? [3]
>
> > [!mine]- Worked answer
> > Count the processes that reach the print.
> > Only the original process goes on to the next fork, so 3 children are made: 3 + 1 = 4.
> > **Answer: $4$**
>
>
> ### Question 32-30
>
> ```python
> import os
> x = 11
> pid = os.fork()
> if pid == 0:
>     x = x + 5
> else:
>     os.wait()
>     x = x + 4
> x = x + 3
> print(x)
> ```
> The fork succeeds. Give the two numbers in the order in which they appear on the screen, separated by a comma. [3]
>
> > [!mine]- Worked answer
> > After the fork each process has its own copy of x.
> > The child calculates 11 + 5 + 3 = 19.
> > The parent waits for the child to end and then calculates 11 + 4 + 3 = 18.
> > The output is 19, then 18.
> > **Answer: $\texttt{19,\ 18}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
