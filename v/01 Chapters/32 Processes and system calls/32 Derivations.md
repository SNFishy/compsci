---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 32
page: "derivations"
tags: ["oc/ch32", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 32"]]})
```

> [!tabs]
> [[32 Source Notes|Source]] [[32 Simple Notes|Simple]] **Proofs** [[32 Flashcards|Flashcards]] [[32 Practice Questions|Questions]] [[32 Exam Paper|Paper]] [[32 Definitions|Defs]] [[32 Equations|Eqns]] [[31 Derivations|◀ 31]] [[33 Derivations|33 ▶]]

# 32 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 32, step by step. Practise putting the steps in order in [[Build the Proof]].

## Counting processes after a chain of forks

> [!given] Start
> a program in which every process executes `os.fork()` $n$ times and nobody exits

1. Before any call there is 1 process.
2. A call to fork turns each existing process into two.
3. Both the parent and the child continue with the next statement, so both execute the next call.
4. If there are $P_k$ processes after $k$ calls, then $P_{k+1}=2P_k$.
5. With $P_0=1$ this gives $P_n=2^n$.

> [!result] Result
> there are $2^n$ processes, of which $2^n-1$ are new

## Following a read system call

> [!given] Start
> a program in user mode calls `os.read(fd, 100)` and the data is still on the disk

1. The library puts the call number and arguments in registers and executes the trap instruction.
2. The hardware switches to kernel mode and jumps to the trap handler.
3. The kernel checks that the descriptor is valid and that the memory belongs to the process.
4. The data is not ready, so the kernel starts a disk request, marks the process as blocked and runs another process.
5. When the disk finishes, its interrupt makes the kernel mark the first process as ready.
6. The scheduler later picks the process, and the kernel copies the data and returns to user mode.

> [!result] Result
> the program continues with the bytes as the result of the call

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
