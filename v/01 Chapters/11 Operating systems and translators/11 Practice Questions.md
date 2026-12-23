---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 11
page: "questions"
tags: ["oc/ch11", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 11"]]})
```

> [!tabs]
> [[11 Source Notes|Source]] [[11 Simple Notes|Simple]] [[11 Derivations|Proofs]] [[11 Flashcards|Flashcards]] **Questions** [[11 Exam Paper|Paper]] [[11 Definitions|Defs]] [[11 Equations|Eqns]] [[10 Practice Questions|◀ 10]] [[12 Practice Questions|12 ▶]]

# 11 · Practice Questions

> [!lede]
> 28 questions for chapter 11

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 12 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 11})
```

> [!list]- Show all 28 questions as one long list (for searching or printing)
> ### Question 11-1
> Compare a compiler and an interpreter. [4]
>
> > [!mine]- Mark scheme
> > - A compiler translates the whole program before it runs, while an interpreter translates one statement at a time ✓
> > - Compiled code runs faster ✓
> > - A compiler reports errors after translation, while an interpreter stops at the first error reached ✓
> > - A compiler gives an executable that needs no translator, while an interpreter is needed every time ✓
>
>
> ### Question 11-2
> Describe what happens when the processor receives an interrupt. [4]
>
> > [!mine]- Mark scheme
> > - The current fetch-decode-execute cycle is completed and the priority is checked ✓
> > - The contents of the registers are pushed onto a stack ✓
> > - The interrupt service routine is loaded and run ✓
> > - The registers are restored and the program continues ✓
>
>
> ### Question 11-3
> Describe the difference between paging and segmentation. [2]
>
> > [!mine]- Mark scheme
> > - Pages are fixed-size blocks that ignore the structure of the program ✓
> > - Segments vary in size and match logical parts such as subroutines ✓
>
>
> ### Question 11-4
> State the four stages of compilation in order. [4]
>
> > [!mine]- Mark scheme
> > - Lexical analysis ✓
> > - Syntax analysis ✓
> > - Code generation ✓
> > - Optimisation ✓
>
>
> ### Question 11-5
> Why does an interpreter suit program development? [2]
>
> > [!mine]- Model answer
> > It runs the code straight away and stops at the line with the error, so faults are quick to find and correct.
>
>
> ### Question 11-6
> Why do software companies usually release compiled programs? [2]
>
> > [!mine]- Model answer
> > The code runs faster, and users do not see the source code or need a translator.
>
>
> ### Question 11-7
> Why can shortest job first cause starvation? [2]
>
> > [!mine]- Model answer
> > If short jobs keep arriving, a long job is always passed over and may never run.
>
>
> ### Question 11-8
> Why does a computer slow down when it relies on virtual memory? [2]
>
> > [!mine]- Model answer
> > Pages have to be moved between RAM and secondary storage, which is far slower than RAM.
>
>
> ### Question 11-9
> Why is a stack used when handling interrupts? [2]
>
> > [!mine]- Model answer
> > A higher-priority interrupt can break into a service routine, and the latest one must be finished first, which is last in, first out.
>
>
> ### Question 11-10
> True or false? Pages in a paging system are all the same size. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Segments are the ones that vary in size.
>
>
> ### Question 11-11
> True or false? Virtual memory makes programs run faster than if they were in RAM. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Secondary storage is much slower. Its benefit is that more can fit.
>
>
> ### Question 11-12
> True or false? An interrupt is always caused by hardware. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Software can cause one too, for example through an error such as division by zero.
>
>
> ### Question 11-13
> True or false? A compiled program can be run without the compiler being present. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The output is machine code that the processor can run directly.
>
>
> ### Question 11-14
> True or false? Round robin with a very long time slice behaves like first come first served. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Every job finishes in its first slice, so they run in order of arrival.
>
>
> ### Question 11-15
> True or false? Syntax errors are found during lexical analysis. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The order of the tokens is checked in the next stage, syntax analysis.
>
>
> ### Question 11-16
> True or false? Bytecode is run directly by any processor. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It needs a virtual machine for that type of computer.
>
>
> ### Question 11-17
> The page size is 256 bytes. The page table maps page 0 to frame 7, page 1 to frame 17, page 2 to frame 13, page 3 to frame 4, page 4 to frame 2, page 5 to frame 12. Find the physical address for the logical address 454. [4]
>
> > [!mine]- Worked answer
> > Page: $454 \operatorname{DIV} 256 = 1$.
> > Offset: $454 \operatorname{MOD} 256 = 198$.
> > Page 1 is in frame 17.
> > $17 \times 256 + 198 = 4550$.
> > **Answer: $4{,}550$**
>
>
> ### Question 11-18
> A program of 250 KB is loaded using 16 KB pages. How many KB are wasted in the last page? [2]
>
> > [!mine]- Worked answer
> > $250 \div 16 = 15.625$, so 16 pages are needed.
> > They hold $16 \times 16 = 256$ KB.
> > $256 - 250 = 6$ KB are wasted.
> > **Answer: $6$**
>
>
> ### Question 11-19
> Processes arrive together at time 0 and join the queue in this order, with the time each needs in brackets: A (1), B (6), C (8), D (4). They are scheduled by round robin with a time slice of 3. A process that finishes early gives up the rest of its slice, and switching takes no time. List the completion times of A, B, C, D, in that order, separated by commas. [4]
>
> > [!mine]- Worked answer
> > The order of running is A 0 to 1; B 1 to 4; C 4 to 7; D 7 to 10; B 10 to 13; C 13 to 16; D 16 to 17; C 17 to 19.
> > A finishes at 1.
> > B finishes at 13.
> > D finishes at 17.
> > C finishes at 19.
> > The answer is 1, 13, 19, 17.
> > **Answer: $\texttt{1,\ 13,\ 19,\ 17}$**
>
>
> ### Question 11-20
> Jobs arrive together at time 0 and join the queue in this order, with the time each needs in brackets: A (2), B (12), C (5), D (10). They are run by shortest job first, each to completion. Find the mean completion time. [3]
>
> > [!mine]- Worked answer
> > The order is A, C, D, B.
> > They finish at 2, 7, 17, 29.
> > The mean is $55 \div 4 = 13.75$.
> > **Answer: $13.75$**
>
>
> ### Question 11-21
> A program of priority 1 is running. At time 20 an interrupt from a timer (priority 4) arrives, and its service routine needs 7 ms. At time 23 an interrupt from a network card (priority 8) arrives, and its routine needs 3 ms. A higher number is a higher priority, times are in ms, and saving registers takes no time. Give the times at which the first and the second routine finish, in that order, separated by a comma. [3]
>
> > [!mine]- Worked answer
> > Priority 8 is higher than 4, so the first routine is paused and its registers are pushed onto the stack.
> > The second runs from 23 to 26, and the first then has 4 ms left.
> > The first finishes at 30 and the second at 26.
> > **Answer: $\texttt{30,\ 26}$**
>
>
> ### Question 11-22
> Lexical analysis splits this line of Python into tokens. Each keyword, identifier, number, operator, bracket and colon is one token. How many tokens are passed on to syntax analysis?
> ```python
> while x < tax + 73:  # update
> ```
>  [2]
>
> > [!mine]- Worked answer
> > Whitespace and the comment are removed.
> > The tokens are `while`, `x`, `<`, `tax`, `+`, `73`, `:`.
> > That is 7 tokens.
> > **Answer: $7$**
>
>
> ### Question 11-23
> The page size is 2048 bytes. Give the page number and the offset for the logical address 1946, in that order, separated by a comma. Pages are numbered from 0. [2]
>
> > [!mine]- Worked answer
> > $1946 \operatorname{DIV} 2048 = 0$.
> > $1946 \operatorname{MOD} 2048 = 1946$.
> > The answer is 0, 1946.
> > **Answer: $\texttt{0,\ 1946}$**
>
>
> ### Question 11-24
> A program of 163 KB is loaded using 8 KB pages. How many KB are wasted in the last page? [2]
>
> > [!mine]- Worked answer
> > $163 \div 8 = 20.375$, so 21 pages are needed.
> > They hold $21 \times 8 = 168$ KB.
> > $168 - 163 = 5$ KB are wasted.
> > **Answer: $5$**
>
>
> ### Question 11-25
> Processes arrive together at time 0 and join the queue in this order, with the time each needs in brackets: A (6), B (1), C (2). They are scheduled by round robin with a time slice of 3. A process that finishes early gives up the rest of its slice, and switching takes no time. List the processes in the order in which they finish, separated by commas. [3]
>
> > [!mine]- Worked answer
> > The order of running is A 0 to 3; B 3 to 4; C 4 to 6; A 6 to 9.
> > They finish at B 4, C 6, A 9.
> > The order is B, C, A.
> > **Answer: $\texttt{B,\ C,\ A}$**
>
>
> ### Question 11-26
> Jobs arrive together at time 0 and join the queue in this order, with the time each needs in brackets: A (3), B (11), C (10), D (4). They are run by shortest job first, each to completion. Find the mean completion time. [3]
>
> > [!mine]- Worked answer
> > The order is A, D, C, B.
> > They finish at 3, 7, 17, 28.
> > The mean is $55 \div 4 = 13.75$.
> > **Answer: $13.75$**
>
>
> ### Question 11-27
> A program of priority 1 is running. At time 10 an interrupt from a disk (priority 4) arrives, and its service routine needs 5 ms. At time 14 an interrupt from a keyboard (priority 8) arrives, and its routine needs 6 ms. A higher number is a higher priority, times are in ms, and saving registers takes no time. Give the times at which the first and the second routine finish, in that order, separated by a comma. [3]
>
> > [!mine]- Worked answer
> > Priority 8 is higher than 4, so the first routine is paused and its registers are pushed onto the stack.
> > The second runs from 14 to 20, and the first then has 1 ms left.
> > The first finishes at 21 and the second at 20.
> > **Answer: $\texttt{21,\ 20}$**
>
>
> ### Question 11-28
> Lexical analysis splits this line of Python into tokens. Each keyword, identifier, number, operator, bracket and colon is one token. How many tokens are passed on to syntax analysis?
> ```python
> x = (score + total) * 25  # update
> ```
>  [2]
>
> > [!mine]- Worked answer
> > Whitespace and the comment are removed.
> > The tokens are `x`, `=`, `(`, `score`, `+`, `total`, `)`, `*`, `25`.
> > That is 9 tokens.
> > **Answer: $9$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
